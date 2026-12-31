"""Does a learner bring number to a row with no view given? python row_unannounced.py LEARNER.pt [N]

A row is explored, and then "three after dax" is asked. In training every such question followed a view,
stated ("this is count") or shown (the caregiver starts to count). Here the learner may get no view, only
one showing of which way "next" runs, as in rows that are never counted. 'direction, then view' has both,
so that it differs from 'direction only' in the view alone. Stepping along "next" would also give the
right answer, so success does not by itself show that the row was viewed as a count."""
import random, sys, torch
import row_world as w
from row_model import RowLearner
from row_run import answers

torch.set_num_threads(1)
KINDS = ('view only', 'direction, then view', 'direction only', 'neither')

def item(R, kind, n, d):
    """The starting object is never the first, so no question can be answered by a number just heard."""
    e = w.Episode(R); row = [('r', i) for i in range(n)]; name = dict(zip(row, w.names_for(R, n)))
    w.explore_row(e, row, name); order = row if R.random() < .5 else row[::-1]
    if 'direction' in kind: w.show_direction(e, order)
    if 'view' in kind: w.give_view(e, order, R.choice(['stated', 'shown']))
    a = R.randrange(1, n - d); b = a + d
    if R.random() < .5: word, a, b = 'before', b, a
    else: word = 'after'
    e.ask([w.num(d), w.W[word], name[order[a]]], [name[order[b]]], 'distance')
    s = 1 if b > a else -1                                                    # which way the question runs
    at = lambda k: name[order[k]] if 0 <= k < n else None
    return e, dict(right=at(b), one_off=(at(b - 1), at(b + 1)), wrong_way=at(a - s * d), row=set(name.values()))

def main(path, N=400):
    m = RowLearner(); m.load_state_dict(torch.load(path)['model']); m.eval(); print(path)
    print(f'  {"before the question":<24}{"asked":<8}{"right":>7}{"one off":>9}{"wrong way":>11}{"other in row":>14}{"not in row":>12}   (percent)')
    for kind in KINDS:
        for d in (2, 3, 4):
            R = random.Random(f'unannounced-{d}'); its = [item(R, kind, R.choice((6, 8, 9, 10)), d) for _ in range(N)]
            c = [0] * 5
            for (x, _), (_, k) in zip(answers(m, [e for e, _ in its]), its):
                c[0 if x == k['right'] else 1 if x in k['one_off'] else 2 if x == k['wrong_way'] else 3 if x in k['row'] else 4] += 1
            p = [100 * x / N for x in c]
            print(f'  {kind:<24}{d:<8}{p[0]:7.0f}{p[1]:9.0f}{p[2]:11.0f}{p[3]:14.0f}{p[4]:12.0f}', flush=True)

if __name__ == '__main__': main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 400)
