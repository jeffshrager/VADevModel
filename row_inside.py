"""Inside a saved learner, after a removal: python row_inside.py LEARNER.pt [N]

1 Behaviour: how often a number drops by one, by where the object is relative to the removed one.
2 Is the removal itself used? The same questions with the moment of removal hidden from the question.
3 Which attention heads matter? Each of the 16 is silenced in turn during the question only.
Loose objects (where renumbering was taught) and rows (where it never was) are treated alike."""
import random, sys, torch, torch.nn.functional as F
import row_world as w
from row_model import RowLearner

torch.set_num_threads(1)

def item(R, row, n, gone=True, side='beyond'):
    """View, then a removal, then a number question. Returns episode, old number, place removed, start of
    the question, moment of removal."""
    e = w.Episode(R); k0 = 'r' if row else 'b'; things = [(k0, i) for i in range(n)]
    name = dict(zip(things, w.names_for(R, n)))
    order = things if not row or R.random() < .5 else things[::-1]
    if row: w.explore_row(e, things, name)
    else:
        for o in order: e.step(o, 'follow', name[o], w.CARE_ZERO)
    w.give_view(e, order, R.choice(['stated', 'shown']))
    top = min(n, w.HEARD)
    if side == 'beyond': r = R.randrange(2, top); k = R.randrange(max(r + 1, w.LO + 1), top + 1)
    else: r = R.randrange(w.LO + 1, top + 1); k = R.randrange(w.LO, r)
    t = len(e.word)
    if gone: w.remove(e, order, order[r - 1])
    q = len(e.word); e.ask([name[order[k - 1]], w.W['is']], [w.num(k)], 'position')
    return e, k, r, q, t if gone else None

@torch.no_grad()
def run(m, items, hide=False, silence=None):
    """The word answered. hide: the question cannot attend to the removal. silence: (layer, head)
    contributes nothing during the question."""
    out = []
    for i in range(0, len(items), 256):
        its = items[i:i + 256]; x = {k: torch.from_numpy(v) for k, v in w.collate([e for e, *_ in its]).items()}
        B, L = x['word'].shape; Q = torch.tensor([q for *_, q, _ in its])
        asking = torch.arange(L)[None] >= Q[:, None]                       # moments that belong to the question
        ok = torch.ones(L, L, dtype=torch.bool).tril()[None].repeat(B, 1, 1)
        if hide:
            for b, it in enumerate(its): ok[b, it[3]:, it[4]] = False
        h = m.pos[:L] + m.look(x['look']) + sum(f(x[k]) for k, f in m.emb.items())
        for l, s in enumerate(m.tr):
            d = h.shape[-1]; q, k, v = s.qkv(s.n1(h)).view(B, L, 3, s.heads, d // s.heads).permute(2, 0, 3, 1, 4)
            a = F.scaled_dot_product_attention(q, k, v, attn_mask=ok[:, None])
            if silence and silence[0] == l: a = a.clone(); a[:, silence[1]] *= (~asking)[..., None]
            h = h + s.out(a.transpose(1, 2).reshape(B, L, d)); h = h + s.mlp(s.n2(h))
        p = m.head['word'](m.norm(h))[torch.arange(B), Q + 1]
        out += p.argmax(-1).tolist()
    return out

def share(ans, items, drop): return 100 * sum(a == it[1] - drop for a, it in zip(ans, items)) / len(items)

def main(path, N=400):
    m = RowLearner(); m.load_state_dict(torch.load(path)['model']); m.eval(); print(path)
    make = lambda label, *a, **k: (lambda R: [item(R, *((a[0], R.choice(a[1])) + a[2:]), **k) for _ in range(N)])(random.Random(label))
    P, X = (6, 9, 10), (7,)
    sets = {'loose': (False, P), 'row': (True, P), 'row of 7': (True, X)}
    print('\n1. number drops by one / stays, percent')
    for s, (row, ns) in sets.items():
        for side in ('beyond', 'before'):
            its = make(f'{s}{side}', row, ns, side=side, gone=True); a = run(m, its)
            print(f'  {s:<9} asked about an object {side:<7} the removed one: {share(a, its, 1):4.0f} / {share(a, its, 0):3.0f}', end='')
            by = {}
            for x, it in zip(a, its): by.setdefault(abs(it[1] - it[2]), []).append(x == it[1] - 1)
            print('   drops, by places apart:', '  '.join(f'{d}: {100 * sum(v) / len(v):.0f}' for d, v in sorted(by.items()) if len(v) >= 20))
    print('\n2. the same, with the removal hidden from the question: drops / stays')
    for s, (row, ns) in sets.items():
        its = make(f'{s}beyond', row, ns); a = run(m, its, hide=True); print(f'  {s:<9}{share(a, its, 1):4.0f} / {share(a, its, 0):3.0f}')
    print('\n3. percent right with each head silenced (layer.head); "removed" = right new number')
    T = {'loose': (make('a', False, P, gone=False), 0), 'loose, removed': (make('loosebeyond', False, P), 1),
         'row': (make('b', True, P, gone=False), 0), 'row, removed': (make('rowbeyond', True, P), 1)}
    print(' ' * 18 + '  whole' + ''.join(f'{l + 1}.{h + 1:<2}'.rjust(5) for l in range(4) for h in range(4)))
    for k, (its, d) in T.items():
        print(f'  {k:<16}{share(run(m, its), its, d):7.0f}' + ''.join(f'{share(run(m, its, silence=(l, h)), its, d):5.0f}' for l in range(4) for h in range(4)), flush=True)

if __name__ == '__main__': main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 400)
