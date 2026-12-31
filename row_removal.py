"""What a saved learner makes of a removal: python row_removal.py LEARNER.pt [N]

A row is explored and one object is taken away. The question is about an object beyond it, so its number
drops by one if the row that is left is counted. No learner was trained on any of these with a count.
  removed           view, remove, ask (the original test)
  closed-up         view, remove, then the gaze goes from one side of the gap to the other in one step
  remove-then-view  remove, then the view is given for the first time
  view-again        view, remove, the same view given again
Controls: the same steps with nothing removed (the number stays), and a fresh row of the size left.
  next-across       "next"/"previous" across the gap, uncounted (as in the language stage) and counted"""
import random, sys, torch
import row_world as w
from row_model import RowLearner
from row_run import answers

torch.set_num_threads(1)
KINDS = ('removed', 'closed-up', 'remove-then-view', 'view-again')

def item(R, kind, n, gone=True):
    """gone=False: the same steps, but nothing is removed. Returns the episode, right answer, old number."""
    e = w.Episode(R); row = [('r', i) for i in range(n)]; name = dict(zip(row, w.names_for(R, n)))
    order = row if R.random() < .5 else row[::-1]; sig = R.choice(['stated', 'shown'])
    r = R.randrange(2, n - 1); k = R.randrange(max(r + 1, w.LO + 1), min(n, w.HEARD + 1) + 1)
    target = order[k - 1]; left = order
    w.explore_row(e, row, name)
    if kind != 'remove-then-view': w.give_view(e, order, sig)
    if gone: left = w.remove(e, order, order[r - 1])
    if kind == 'closed-up':
        a, b = left[r - 2], left[r - 1]
        e.step(a, 'jump', name[a], w.CARE_ZERO); e.step(b, w.follow(e, a, b), name[b], w.CARE_ZERO)
    if kind in ('remove-then-view', 'view-again'): w.give_view(e, left, sig)
    w.ask_position(e, left, name, at=left.index(target) + 1)
    return e, left.index(target) + 1, k

def fresh(R, n):
    """An ordinary counted row of n, asked about the places the removal tests ask about."""
    e = w.Episode(R); row = [('r', i) for i in range(n)]; name = dict(zip(row, w.names_for(R, n)))
    order = row if R.random() < .5 else row[::-1]
    w.explore_row(e, row, name); w.give_view(e, order, R.choice(['stated', 'shown']))
    k = R.randrange(w.LO, min(n, w.HEARD) + 1); w.ask_position(e, order, name, at=k)
    return e, k, None

def across(R, n, counted):
    """Right: the object beyond the gap. Old: the removed one."""
    e = w.Episode(R); row = [('r', i) for i in range(n)]; name = dict(zip(row, w.names_for(R, n)))
    order = row if R.random() < .5 else row[::-1]; r = R.randrange(1, n - 1)
    w.explore_row(e, row, name)
    if counted: w.give_view(e, order, R.choice(['stated', 'shown']))
    left = w.remove(e, order, order[r])
    if not counted:                                   # direction shown on a pair that does not span the gap
        i = R.choice([i for i in range(n - 1) if r not in (i, i + 1)])
        e.step(order[i], 'follow', w.W['this'], w.CARE_ZERO)
        e.step(order[i + 1], w.follow(e, order[i], order[i + 1]), w.W['next'], w.CARE_ZERO)
    a, b, word = R.choice([(r - 1, r + 1, 'next'), (r + 1, r - 1, 'previous')])
    e.ask([w.W[word], name[order[a]]], [name[order[b]]], 'neighbour')
    return e, name[order[b]], name[order[r]]

def main(path, N=300):
    m = RowLearner(); s = torch.load(path); m.load_state_dict(s['model']); m.eval(); print(path)
    print(f'{"right / old answer, by first length":<36}' + ''.join(f'{n:>12}' for n in range(5, w.LONGEST + 1)))
    def show(label, make):
        cells = []
        for n in range(5, w.LONGEST + 1):
            R = random.Random(f'{label}-{n}'); its = [make(R, n) for _ in range(N)]
            got = [a for a, _ in answers(m, [e for e, _, _ in its])]
            cells.append(f'{sum(g == i[1] for g, i in zip(got, its)) / N:.2f} / {sum(g == i[2] for g, i in zip(got, its)) / N:.2f}')
        print(f'{label:<36}' + ''.join(f'{c:>12}' for c in cells), flush=True)
    for k in KINDS:
        show(k, lambda R, n: item(R, k, n))
        if k != 'remove-then-view': show(f'  {k}, nothing removed', lambda R, n: item(R, k, n, False))
    show('  fresh row of the size left', lambda R, n: fresh(R, n - 1))
    show('next-across, uncounted', lambda R, n: across(R, n, False))
    show('next-across, counted', lambda R, n: across(R, n, True))

if __name__ == '__main__': main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 300)
