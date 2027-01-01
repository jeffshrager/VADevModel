"""Are a learner's numbers for one row coherent, even when wrong? python row_coherence.py LEARNER.pt [SCENES]

One row is explored and counted, and the number of every object is asked, each time as if it were the only
question, so no answer can lean on another. The answers for a row are coherent if they make up one count:
  right      every number is right
  old count  after a removal: every number is as it was before it
  shifted    one count, but started too early or too late, or run from the wrong end
  mixed      no single count would give these numbers
'repeats' is the share of all rows in which two objects are given the same number, the plainest incoherence.
A learner can be coherent merely by being nearly always right. So the last columns give the share of mixed
rows expected if errors on different objects of a row had nothing to do with each other: answers are
exchanged between rows alike in length and place of removal, which keeps every object's error rate.

Incoherence is to be expected while a view is still being learned. Loose objects, counted in training at every
length and with removals ('rows') or without ('rows-still'), show whether counting is coherent where it was
learned. Only then does incoherence in rows say anything about applying it."""
import copy, random, sys, torch
import row_world as w
from row_model import RowLearner
from row_run import answers

torch.set_num_threads(1)

def scene(R, n, removal, loose=False):
    """The same scene once per object, differing only in the final question."""
    e = w.Episode(R); row = [('b' if loose else 'r', i) for i in range(n)]; name = dict(zip(row, w.names_for(R, n))); order = row
    if loose:
        for o in row: e.step(o, 'follow', name[o], w.CARE_ZERO)
    else:
        w.explore_row(e, row, name); order = row if R.random() < .5 else row[::-1]
    w.give_view(e, order, R.choice(['stated', 'shown'])); r = None
    if removal: r = R.randrange(2, n); left = w.remove(e, order, order[r - 1])
    else: left = order
    out = []
    for o in left: c = copy.deepcopy(e); c.ask([name[o], w.W['is']], [w.num(1)], 'position'); out.append(c)
    return out, r

def kind(a, n, r):
    """a: the numbers given, in the order of the count; None where the answer was not a number."""
    new = list(range(1, len(a) + 1)); old = [k for k in range(1, n + 1) if k != r]
    if a == new: return 'right'
    if a == old: return 'old count'
    if None not in a:
        for p in (new, old):
            if len({x - y for x, y in zip(a, p)}) == 1 or len({x + y for x, y in zip(a, p)}) == 1: return 'shifted'
    return 'mixed'

def main(path, N=300):
    m = RowLearner(); m.load_state_dict(torch.load(path)['model']); m.eval(); print(path)
    number = {w.num(k): k for k in range(1, w.NNUM + 1)}; K = ('right', 'old count', 'shifted', 'mixed')
    print(f'  {"":<36}' + ''.join(f'{k:>11}' for k in K) + f'{"repeats":>10}{"objects right":>15} |{"mixed if errors unrelated":>27}   (percent of rows)')
    for loose, removal in ((True, False), (True, True), (False, False), (False, True)):
        for label, ns in (('practised lengths', (6, 8, 9, 10)), ('length 7', (7,))):
            R = random.Random(f'coherence-{removal}-{label}'); S = [(n, *scene(R, n, removal, loose)) for n in (R.choice(ns) for _ in range(N))]
            flat = iter(answers(m, [e for _, es, _ in S for e in es]))
            A = [(n, r, [number.get(next(flat)[0]) for _ in es]) for n, es, r in S]
            c = {k: 100 * sum(kind(a, n, r) == k for n, r, a in A) / N for k in K}
            right = [x == i + 1 for _, _, a in A for i, x in enumerate(a)]
            twice = 100 * sum(len(set(a)) < len(a) for _, _, a in A) / N; groups = {}
            for n, r, a in A: groups.setdefault((n, r), []).append(a)
            mixed = tot = 0
            for (n, r), g in groups.items():
                if len(g) < 4: continue                                       # too few rows alike to exchange answers
                for _ in range(20):
                    cols = [R.sample(col, len(col)) for col in zip(*g)]
                    for a in zip(*cols): mixed += kind(list(a), n, r) == 'mixed'; tot += 1
            what = f'{"loose" if loose else "row"}, {"removal" if removal else "nothing"}, {label}'
            print(f'  {what:<36}' + ''.join(f'{c[k]:11.0f}' for k in K) + f'{twice:10.0f}{100 * sum(right) / len(right):15.0f} |{100 * mixed / max(1, tot):27.0f}', flush=True)

if __name__ == '__main__': main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 300)
