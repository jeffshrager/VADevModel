"""Train one learner in one condition and test it at regular snapshots.

  python row_run.py language REPLICATE MOST_STEPS      the language stage, until its skills are learned
  python row_run.py language REPLICATE MOST --more     go on with a learner that ran out of steps
  python row_run.py CONDITION REPLICATE STEPS          everything after, branching from that learner

Conditions of one replicate share a language stage, so they start as the same learner. 'no-motor' and
'no-joint' need their own (language ... --cond no-motor --match), run for the same number of steps.

A replicate has its own experience and its own starting network, both set by REPLICATE.
Test items are fixed per replicate and shared by all conditions, so conditions are compared
on identical items."""
import argparse, json, os, platform, random, shutil, subprocess, time
import torch, torch.nn as nn
import row_world as w
from row_model import RowLearner, loss_fn

BATCH, LR = 64, 1e-3
LANGUAGE = ('naming', 'naming-delayed', 'beside', 'neighbour-inside', 'neighbour-across')     # skills that end the language stage
MASTERY = .85
OWN_LANGUAGE = ('no-motor', 'no-joint')
# name: (test, options). 'stated'/'shown' versions are made of everything in COUNT.
SKILLS = {k: (k, {}) for k in ('neighbour', 'neighbour-inside', 'neighbour-across', 'beside', 'naming', 'naming-delayed', 'recite', 'more',
                               'events-position', 'events-distance', 'loose-position', 'loose-removed', 'loose-removed-first', 'loose-moved', 'loose-seen', 'neighbour-moved')}
# every count test separately for rows of practised lengths, of a length in between, and longer
COUNT = {f'{t}-{g}': (t, dict(length=ns)) for t in ('position', 'distance', 'reversal', 'removed', 'removed-crossed', 'removed-first', 'removed-before',
                                                                   'spread', 'seen', 'stranger')
         for g, ns in (w.REMOVAL_LENGTHS if t.startswith('removed') else w.LENGTHS).items()}
COUNT.update({'position-early': ('position', dict(early=True)), 'distance-early': ('distance', dict(early=True)),
              'beside-counted': ('beside-counted', {}), 'scope': ('scope', {})})
WORDING = {'bare': ('bare', {})}


class Ping:
    """A keep-alive line at most once every `gap` seconds. Called from the working loops, not from
    a timer, so if the run hangs the pings stop."""
    def __init__(s, label, gap=60):
        s.label, s.gap, s.t0 = label, gap, time.time(); s.last = s.t0
    def __call__(s, *what):
        now = time.time()
        if now - s.last >= s.gap:
            s.last = now; print('  ping', time.strftime('%H:%M:%S'), s.label, f'{now - s.t0:.0f}s', *what, flush=True)


def make_tests(rep, split, n, only=None):
    out = {}
    def add(name, test, kw):
        R = random.Random(f'{rep}-{name}')
        out[name] = [w.probe(R, test, **kw) for _ in range(n)]
    for k, (t, kw) in SKILLS.items():
        if only is None or k in only: add(k, t, dict(kw, split=split))
    if only is not None: return out
    for sig in ('stated', 'shown'):
        for k, (t, kw) in COUNT.items(): add(f'{k}/{sig}', t, dict(kw, signal=sig))
        if split: add(f'distance-listwords/{sig}', 'distance', dict(signal=sig, split=True))
    for k, (t, kw) in WORDING.items(): add(k, t, kw)
    return out


@torch.no_grad()
def answers(model, eps):
    """Predicted word and total weight on numerals, at the answer to each episode's last question."""
    words, mass = [], []
    order = sorted(range(len(eps)), key=lambda i: len(eps[i].word))
    res = [None] * len(eps)
    for i in range(0, len(eps), 256):
        ix = order[i:i + 256]
        x = {k: torch.from_numpy(v) for k, v in w.collate([eps[j] for j in ix]).items()}
        at = torch.tensor([eps[j].q[-1]['pos'] - 1 for j in ix])
        p = model(x)['word'][torch.arange(len(ix)), at].softmax(-1)
        for j, a, m in zip(ix, p.argmax(-1).tolist(), p[:, 1:w.NNUM + 1].sum(-1).tolist()): res[j] = (a, m)
    return res


def evaluate(model, tests, ping=lambda *a: None):
    model.eval(); out = {}
    for name, items in tests.items():
        ping('testing', name)
        flat = [e for it in items for e in it]
        res = iter(answers(model, flat)); right, mass, stale = 0, 0., 0
        for it in items:
            rs = [next(res) for _ in it]
            right += all(a in e.q[-1]['ok'] for (a, _), e in zip(rs, it))   # reversal needs both ends
            mass += rs[0][1]; stale += rs[0][0] == it[0].q[-1].get('was')
        out[name] = right / len(items)
        if name == 'bare' or name.startswith(('scope', 'position-')): out[name + ':numeral'] = mass / len(items)
        if 'removed' in name: out[name + ':old-number'] = stale / len(items)
        if any(x in name for x in ('spread', 'seen', 'stranger', 'loose-moved')): out[name + ':one-less'] = stale / len(items)
    model.train(); return out


def rate(s, lang, steps):
    """Learning rate at step s: full through the language stage, then falling to a twentieth."""
    return LR * min(1, (s + 1) / 200) * (1 if s < lang else max(.05, 1 - (s - lang) / max(1, steps)))


def train(m, opt, R, cond, stage, s, lang, steps):
    for g in opt.param_groups: g['lr'] = rate(s, lang, steps)
    x = {k: torch.from_numpy(v) for k, v in w.collate([w.training_episode(R, cond, stage) for _ in range(BATCH)]).items()}
    loss = loss_fn(m(x), x)
    opt.zero_grad(); loss.backward(); nn.utils.clip_grad_norm_(m.parameters(), 1.); opt.step()
    return loss.item()


def version():
    """The code's git commit, marked if any of the code has been changed since."""
    git = lambda *x: subprocess.run(['git', *x], capture_output=True, text=True, cwd=os.path.dirname(os.path.abspath(__file__))).stdout.strip()
    return git('rev-parse', '--short', 'HEAD') + ('+changes' if git('status', '--porcelain', '--', 'row_world.py', 'row_model.py', 'row_run.py') else '')


EXPERIENCE = {
    'language': 'the language stage only: naming, exploring rows, "next" and "previous"; no numbers',
    'events': 'reciting, counting sounds, and counting loose objects, with some then taken away; never counted a row',
    'events-split': 'as events, but with different words for "next", "previous", "before" and "after" in the count list',
    'rows': 'reciting, counting sounds, counting loose objects, with some then taken away, and counting rows of ' + ', '.join(map(str, w.COUNTED)),
    'rows-still': 'as rows, but loose objects are only moved or looked at again, never taken away',
    'rows-few': 'as rows, with sounds in place of seven in nine of the counted rows',
    'scrambled': 'as rows, but objects after the first in a counted row have random numbers',
    'mixed-language': 'as rows, with language spread throughout instead of coming first',
    'no-motor': 'as rows, with left, right and jump scrambled from the start',
    'no-joint': "as rows, with the caregiver's attention scrambled from the start",
    'no-recitation': 'as rows, with the recited numbers scrambled'}

def describe(what, res, m, code, f, parent):
    """What a saved learner is, for the .json beside it."""
    h = res['hist'][-1]; cond = res['cond']
    text = EXPERIENCE[what] + (f' (scrambled as for {cond})' if what == 'language' and cond in OWN_LANGUAGE else '')
    return dict(
        description=f'Learner {res["rep"]} after {h["step"]} steps. Experience: {text}.', file=os.path.basename(f) + '.pt',
        condition=what, replicate=res['rep'], step=h['step'], language_steps=res['lang'],
        branched_from=os.path.basename(parent) + '.pt' if parent else None,
        contains='model: weights; opt: optimizer state; lang: steps of language; about: this description',
        network=dict(parameters=sum(p.numel() for p in m.parameters()), layers=len(m.tr), units=m.pos.shape[1], heads=m.tr[0].heads),
        code=code, torch=torch.__version__, python=platform.python_version(), machine=platform.machine(),
        saved=time.strftime('%Y-%m-%d %H:%M'), scores='hist: every test, proportion correct; the last entry is this learner')


def fresh(rep):
    torch.manual_seed(rep); m = RowLearner()
    return m, torch.optim.AdamW(m.parameters(), lr=LR, weight_decay=0.01)


def language(rep, most, cond='rows', level=MASTERY, fixed=False, n_test=300, every=250, log=print, gap=60, start=None):
    """The language stage. Ends when every skill in LANGUAGE reaches `level` on two tests running, or
    at `most` steps. With fixed=True it always runs `most` steps (for learners matched to another).
    start: a saved language stage and its tests so far, to go on from; new scenes, not a repeat of the old."""
    m, opt = fresh(rep); s0 = start['lang'] if start else 0; R = random.Random(f'{rep}-experience' + (f'-from-{s0}' if start else '')); ping = Ping(f'language {rep}', gap)
    tests = {k: v for k, v in make_tests(rep, False, n_test, LANGUAGE + ('neighbour',)).items()}
    hist, good, t0 = [], 0, time.time()
    if start: m.load_state_dict(start['model']); opt.load_state_dict(start['opt']); hist = start['hist'][:-1]; t0 -= start['hist'][-1]['secs']
    for s in range(s0, most + 1):
        if s % every == 0 or s == most:
            h = dict(step=s, secs=time.time() - t0, rate=rate(s, most, 0), **evaluate(m, tests, ping)); hist.append(h)
            log('language', cond, rep, s, f"{h['secs']:.0f}s", f"rate={h['rate']:.5f}", *(f'{k}={h[k]:.2f}' for k in tests), flush=True)
            good = good + 1 if all(h[k] >= level for k in LANGUAGE) else 0
            if s == most or (good == 2 and not fixed): break
        loss = train(m, opt, R, cond, 1, s, most, 0); ping(f'step {s + 1} loss {loss:.3f}')
    return dict(rep=rep, cond=cond, lang=s, mastered=good >= 2, level=level, hist=hist), m, opt


def run(cond, rep, steps, start=None, lang=None, n_test=300, snaps=12, final=1000, log=print, gap=60):
    """Everything after language. start: a saved language stage to branch from. 'mixed-language' has
    none: it gets the same total experience, `lang` + `steps`, with language spread throughout."""
    split = cond == 'events-split'; m, opt = fresh(rep); s0 = 0
    if cond == 'mixed-language': w.STAGE1_SHARE = lang / (lang + steps)
    else:
        lang = s0 = start['lang']; m.load_state_dict(start['model']); opt.load_state_dict(start['opt'])
    R = random.Random(f'{rep}-experience-2'); tests = make_tests(rep, split, n_test); hist = []
    ping = Ping(f'{cond} {rep}', gap); t0 = time.time(); end = lang + steps; every = max(1, (end - s0) // snaps)
    for s in range(s0, end + 1):
        if s == end: tests = make_tests(f'{rep}-final', split, final)
        if (s - s0) % every == 0 or s == end:
            h = dict(step=s, secs=time.time() - t0, rate=rate(s, lang, steps), **evaluate(m, tests, ping)); hist.append(h)
            log(cond, rep, s, f"{h['secs']:.0f}s", f"rate={h['rate']:.5f}", *(f'{k}={h[k]:.2f}' for k in
                ('neighbour-inside', 'neighbour-across', 'recite', 'events-position', 'loose-position', 'loose-removed', 'loose-moved',
                 *(f'{t}-{g}/stated' for g in w.LENGTHS for t in ('position', 'distance', 'reversal', 'removed', 'spread', 'seen', 'stranger')))), flush=True)
        if s == end: break
        loss = train(m, opt, R, cond, 'mix' if cond == 'mixed-language' else 2, s, lang, steps)
        ping(f'step {s + 1}/{end} loss {loss:.3f}')
    return dict(rep=rep, cond=cond, lang=lang, steps=steps, hist=hist), m, opt


if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('what', choices=['language'] + w.CONDITIONS); a.add_argument('rep', type=int)
    a.add_argument('steps', type=int, help='for language, the most steps allowed')
    a.add_argument('--out', default='runs/pilot5'); a.add_argument('--n', type=int, default=300)
    a.add_argument('--final', type=int, default=1000)
    a.add_argument('--level', type=float, default=MASTERY, help='skill level that ends the language stage')
    a.add_argument('--cond', default='rows', choices=['rows', 'no-motor', 'no-joint'],
                   help='language only: these two conditions need their own language stage')
    a.add_argument('--match', action='store_true', help='language only: run as long as the ordinary learner of this replicate')
    a.add_argument('--more', action='store_true', help='language only: go on from the saved learner, up to `steps` in all; the old files are kept')
    a.add_argument('--ping', type=float, default=60, help='seconds between keep-alive lines')
    a = a.parse_args(); code = version(); torch.set_num_threads(1); os.makedirs(a.out, exist_ok=True)
    stage = lambda c: f'{a.out}/language{"_" + c if c in OWN_LANGUAGE else ""}_r{a.rep}'
    load = lambda c: torch.load(stage(c) + '.pt')
    if a.what == 'language':
        f = stage(a.cond); start = None
        if a.more:
            start = dict(load(a.cond), hist=json.load(open(f + '.json'))['hist'])
            for x in ('.pt', '.json'): shutil.copy2(f + x, f"{f}_at{start['lang']}{x}")
        res, m, opt = language(a.rep, load('rows')['lang'] if a.match else a.steps, a.cond, a.level, a.match, a.n, gap=a.ping, start=start)
    else:
        mixed = a.what == 'mixed-language'
        res, m, opt = run(a.what, a.rep, a.steps, None if mixed else load(a.what), load('rows')['lang'] if mixed else None, a.n, final=a.final, gap=a.ping)
        f = f'{a.out}/{a.what}_r{a.rep}_s{a.steps}'
    about = describe(a.what, res, m, code, f, None if a.what in ('language', 'mixed-language') else stage(a.what))
    json.dump(dict(about=about, **res), open(f + '.json', 'w'), indent=1)
    # everything needed to branch from this learner later (say, several versions of phase 4)
    torch.save(dict(lang=res['lang'], about=about, model=m.state_dict(), opt=opt.state_dict()), f + '.pt')
