"""Does a learner lower a row's numbers when something irrelevant happens? python row_irrelevant.py LEARNER.pt [N]

A row is explored and counted, and then something happens. The question is about an object of the row.
Only the removal of an earlier object of the row should lower it. The stranger is an object that was never
in the row; it is seen only at that moment. (Showing it before the row makes a kind of scene the learners
do not know, and then even with nothing happening they number only about half the objects correctly.)"""
import random, sys, torch
import row_world as w
from row_model import RowLearner
from row_run import answers

torch.set_num_threads(1)
KINDS = ('nothing', 'a silent moment', 'a sound', 'a stranger seen', 'a stranger removed', 'a row object seen again', 'row object after it removed', 'row object before it removed')

def item(R, kind, n):
    e = w.Episode(R); row = [('r', i) for i in range(n)]; extra = ('b', 0)
    name = dict(zip(row, w.names_for(R, n)))
    w.explore_row(e, row, name); order = row if R.random() < .5 else row[::-1]
    w.give_view(e, order, R.choice(['stated', 'shown']))
    k = R.randrange(4, min(n, w.HEARD)) if n > 5 else 4                      # room for a removal on either side
    if kind == 'a sound': e.step(('s', 0), 'event')
    if kind == 'a silent moment': e.step()
    if kind == 'a stranger seen': e.step(extra, 'follow')
    if kind == 'a row object seen again': e.step(order[R.randrange(1, k - 1)], 'follow')
    if kind == 'a stranger removed': w.remove(e, [extra], extra)
    if kind.startswith('row object after'): w.remove(e, order, order[R.randrange(k, n)])
    if kind.startswith('row object before'): w.remove(e, order, order[R.randrange(1, k - 1)])
    e.ask([name[order[k - 1]], w.W['is']], [w.num(k)], 'position')
    return e, k

def main(path, N=600):
    m = RowLearner(); m.load_state_dict(torch.load(path)['model']); m.eval()
    print(path); print(f'  {"what happens after the count":<32}{"stays":>7}{"one less":>10}{"other":>7}   (percent)')
    for kind in KINDS:
        R = random.Random('irrelevant'); its = [item(R, kind, R.choice((6, 9, 10))) for _ in range(N)]
        a = [x for x, _ in answers(m, [e for e, _ in its])]
        s, d = (100 * sum(x == k - j for x, (_, k) in zip(a, its)) / N for j in (0, 1))
        print(f'  {kind:<32}{s:7.0f}{d:10.0f}{100 - s - d:7.0f}')

if __name__ == '__main__': main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 600)
