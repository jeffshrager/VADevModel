"""Print exactly what the learner receives, moment by moment, in readable form.

  python row_trace.py      writes traces/scenes.md, paper/trace_example.tex, paper/looks.pdf

Scenes come from the same functions that make the training and test scenes. Only the labels are
added here: letters for objects, and made-up words for the 16 arbitrary names."""
import os, random
import numpy as np
import row_world as w

NAMES = 'dax wug blick fep toma zav lorp mib keet gorp niz sull vash pim rudd tolk'.split()
NUMS = 'one two three four five six seven eight nine ten eleven twelve'.split()
MOVE = {'none': '', 'left': 'moves left', 'right': 'moves right', 'jump': 'jumps', 'far-left': 'long step left', 'far-right': 'long step right', 'moved': '(things are moved)', 'follow': 'follows caregiver',
        'event': '(a sound happens)', 'remove': '(it is removed)', 'other-row': 'goes to other row'}

def word(k):
    if k == w.SIL: return ''
    if w.is_num(k): return NUMS[k - 1]
    if w.is_name(k): return NAMES[k - w.NNUM - 1]
    return w.WORDS[k].replace('next-to', 'next to')

def care(c):
    if c == w.CARE_NONE: return ''
    if c == w.CARE_SWEEP: return 'whole scene'
    o = c - w.CARE_ZERO
    return 'same thing' if o == 0 else f'{abs(o)} to the {"right" if o > 0 else "left"}'

def seen(e, v):
    """Which object this look is; None if nothing is in view."""
    if not np.abs(v).sum(): return None
    return min(e.vec, key=lambda o: ((e.vec[o] - v) ** 2).sum())

def labels(e):
    return {o: chr(65 + i) for i, o in enumerate(sorted(e.vec))}

def rows(e):
    """(moment, sees, does, caregiver attends to, hears, note) for every moment."""
    L, note = labels(e), {}
    for q in e.q:
        for t in range(q['pos'] - len(q['asked']), q['pos']): note[t] = 'question'
        ok = sorted(word(a) for a in q['ok'])
        note[q['pos']] = '**answer**' + (f' (also right: {", ".join(x for x in ok if x != word(e.word[q["pos"]]))})' if len(ok) > 1 else '')
    for t in range(len(e.word)):
        o = seen(e, e.look[t])
        yield t + 1, L[o] if o else '', MOVE[w.MOVES[e.move[t]]], care(e.care[t]), word(e.word[t]), note.get(t, '')

def layout(e):
    """The scene as it really is, which the learner is never told."""
    L, name = labels(e), {}
    for t in range(len(e.word)):
        o = seen(e, e.look[t]); c = e.care[t] - w.CARE_ZERO
        first = w.MOVES[e.move[t]] in w.WALK + ('event', 'follow')
        if o and first and w.is_name(e.word[t]): name.setdefault((o[0], o[1] + c), word(e.word[t]))
    out = {}
    for o in sorted(e.vec): out.setdefault(o[0], []).append(f'{L[o]} = {name[o]}')
    return ' / '.join(', '.join(x) for x in out.values())

def table(e):
    s = '| Moment | Sees | Own movement | Caregiver attends to | Hears | |\n|---|---|---|---|---|---|\n'
    return s + ''.join('| ' + ' | '.join(map(str, r)) + ' |\n' for r in rows(e))

def find(make, want=lambda e: True):
    """The first scene, over seeds 0, 1, 2..., that shows the features wanted."""
    for seed in range(100000):
        e = make(random.Random(seed)); first = e[0] if isinstance(e, list) else e
        if want(first): return e
    raise ValueError('no such scene')

has = lambda e, m: w.M[m] in e.move
says = lambda e, x: w.W[x] in e.word
aside = lambda e: any(c >= 2 and c != w.CARE_ZERO for c in e.care)
stated = lambda e: says(e, 'start')
def shifted(e):
    """A number is asked for after something before that object was taken from a count already given."""
    if not has(e, 'remove') or not stated(e): return False
    t = e.move.index(w.M['remove']); r = w.Reading(e); gone = r.series.index(r.ident(e.look[t]))
    return e.word.index(w.W['start']) < t and any(
        q['kind'] == 'position' and q['pos'] > t and r.series.index(r.name[q['asked'][0]]) > gone for q in e.q)

SCENES = [
 ('Naming', 'Loose objects are named, then named again on request.', lambda R: w.ep_name(R), None),
 ('A row, easy', 'One walk from end to end, each object named while in view.', lambda R: w.ep_explore(R, level=1), None),
 ('A row, medium', 'Two overlapping pieces, each object named while in view.', lambda R: w.ep_explore(R, level=2), None),
 ('A row, spread or squeezed', 'The spacing changes, and part of the row is seen again. Order stays.', lambda R: w.ep_explore(R, level=2), lambda e: e.happened == 'moved' and sum(w.MOVES[m] == 'jump' for m in e.move) == 3),
 ('A row, full', 'The caregiver sometimes names a neighbour of the object the learner sees. Here one object is also removed.',
  lambda R: w.ep_explore(R, level=3), lambda e: has(e, 'remove') and aside(e)),
 ('Two rows', 'Two rows, with questions about one of them.', lambda R: w.ep_explore(R, level=3), lambda e: has(e, 'other-row')),
 ('Reciting', 'The count list alone.', lambda R: w.ep_recite(R), None),
 ('Counting sounds, view stated', '"This is count", then "start".', lambda R: w.ep_events(R), stated),
 ('Counting sounds, view shown', 'The caregiver just begins to count.', lambda R: w.ep_events(R), lambda e: not stated(e)),
 ('Counting loose objects', 'One is taken away partway through the questions, and later numbers change.', lambda R: w.ep_loose(R), shifted),
 ('Counting a row, view stated', 'Only in conditions with counted rows.', lambda R: w.ep_counted(R), stated),
 ('Counting a row, view shown', 'Only in conditions with counted rows.', lambda R: w.ep_counted(R), lambda e: not stated(e)),
 ('Counting a row, scrambled control', 'Numbers after the first object are random. "Next" still follows the row.', lambda R: w.ep_counted(R, scramble=True), stated),
]
TESTS = [
 ('Position', 'What number is this object?', 'position', 'stated'),
 ('Distance', 'The same row, counted from each end. Both answers must be right.', 'distance', 'stated'),
 ('Reversal', 'The same row, counted from each end. Both answers must be right.', 'reversal', 'shown'),
 ('Row spread or squeezed', 'The spacing changes after the count is given. No number should change.', 'spread', 'stated'),
 ('Unasked change', 'An object is removed after the count is given. Nobody says that any number has changed.', 'removed', 'stated'),
]

def markdown():
    ex = find(SCENES[1][2]); v = lambda x: '[' + ', '.join(f'{a:.2f}' for a in x) + ']'
    s = f'''# What the learner sees, does, attends to and hears

Made by `row_trace.py` from the same code that makes the learner's experience. Do not edit by hand.

## How to read this

Each line is one moment. The learner receives the four middle columns together and must predict the next line.

- **Sees:** the one object in view. The letters are only for us. The learner gets 16 numbers, slightly different at each glance, and never a letter. Blank means nothing is in view (16 zeros).
- **Own movement:** what the learner feels itself do. Happenings, in parentheses, share this stream.
- **Caregiver attends to:** relative to what the learner is looking at. A word refers to what the *caregiver* is attending to. Blank means nothing in particular.
- **Hears:** one word, or silence. To the learner every word is an arbitrary symbol, including the numerals. The names are invented here for readability and are dealt out afresh in each scene.
- **Last column:** our own marks. The learner is not told what is a question or an answer. In tests, only the final answer is scored, and it is hidden from the learner.
- **Really there:** the true layout, left to right. The learner is never told this.

Each scene is the first one the generator produces that shows the feature described, so none was picked for how a learner did on it. For example, object A of the easy row below looks like this at one glance:

`{v(ex.look[next(t for t in range(len(ex.word)) if seen(ex, ex.look[t]) == (0, 0))])}`

# Training scenes
'''
    for title, about, make, want in SCENES:
        e = find(make, want or (lambda e: True))
        s += f'\n## {title}\n\n{about}\n\n' + (f'Really there: {layout(e)}\n\n' if e.vec else '') + table(e)
    s += '\n# Test scenes\n\nOnly the last answer is scored. All of these use rows of six; the real tests use five to twelve.\n'
    for title, about, t, sig in TESTS:
        eps = find(lambda R: w.probe(R, t, sig, length=6))
        s += f'\n## {title}, view {sig}\n\n{about}\n'
        for i, e in enumerate(eps):
            s += (f'\n**Counted from {"one end" if i == 0 else "the other end"}.**\n' if len(eps) > 1 else '') + f'\nReally there: {layout(e)}\n\n' + table(e)
    return s

def example():
    """The one test scene shown whole in the paper."""
    return find(lambda R: w.probe(R, 'distance', 'stated', length=5), aside)[0]

def looks_figure(path):
    """The 16 numbers behind each letter, for the moments of the example when an object is seen on the walk."""
    import matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.colors import LinearSegmentedColormap
    e = example(); L = labels(e)
    ts = [t for t in range(len(e.word)) if w.MOVES[e.move[t]] in w.WALK]
    X = np.stack([e.look[t] for t in ts]); top = 2.5
    cmap = LinearSegmentedColormap.from_list('d', ['#1757ac', '#84b9f3', '#efefef', '#f2a3a3', '#b92f30'])
    plt.rcParams.update({'font.family': 'sans-serif', 'font.size': 8, 'pdf.fonttype': 42})
    fig, ax = plt.subplots(figsize=(6.5, 2.1))
    ax.pcolormesh(X, cmap=cmap, vmin=-top, vmax=top, edgecolors='white', linewidth=1.5)
    for i, row in enumerate(X):
        for j, v in enumerate(row):
            r, g, b, _ = cmap((v + top) / (2 * top))
            ax.text(j + .5, i + .5, f'{v:.2f}'.replace('-', '\u2212'), ha='center', va='center', fontsize=6.3,
                    color='white' if .299 * r + .587 * g + .114 * b < .5 else '#191919')
    ax.invert_yaxis(); ax.xaxis.tick_top(); ax.tick_params(length=0, colors='#666666')
    ax.set_xticks(np.arange(16) + .5, range(1, 17)); ax.set_yticks(np.arange(len(ts)) + .5, [f'Moment {t + 1}: {L[seen(e, e.look[t])]}' for t in ts])
    for s in ax.spines.values(): s.set_visible(False)
    fig.tight_layout(pad=.3); fig.savefig(path, metadata={'CreationDate': None}); plt.close(fig)

def latex():
    e = example()
    body = ''.join(' & '.join(str(x).replace('**', '').replace('(', '').replace(')', '') for x in r) + r' \\' + '\n' for r in rows(e))
    return ('% Made by row_trace.py. Do not edit by hand.\n\\begin{table}[ht]\n\\centering\\small\n\\begin{tabular}{@{}rlllll@{}}\n\\toprule\n'
            'Moment & Sees & Own movement & Caregiver attends to & Hears & \\\\ \\midrule\n' + body + '\\bottomrule\n\\end{tabular}\n'
            f'\\caption{{One complete test scene (distance, view stated). The row, left to right, is {layout(e).replace("=", "$=$")}; the learner is never told this. '
            'It receives the four middle columns, one line at a time. Letters stand for appearances, each given to the learner as 16 numbers, and the names are invented for readability. '
            'The last column is ours. The final answer is hidden from the learner and scored.}\n\\label{tab:trace}\n\\end{table}\n')

if __name__ == '__main__':
    os.makedirs('traces', exist_ok=True)
    open('traces/scenes.md', 'w').write(markdown())
    open('paper/trace_example.tex', 'w').write(latex())
    looks_figure('paper/looks.pdf')
