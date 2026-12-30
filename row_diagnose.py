"""Where a saved learner goes wrong in counting rows: python row_diagnose.py LEARNER.pt [N]

Scores one question at a time (row_run.py scores distance and reversal in pairs, both must be right),
by row length and by distance, and says what kind of wrong answer was given. The 'practised'
questions are drawn from exactly the counted rows the learner is trained on."""
import collections, random, sys, torch
import row_world as w
from row_model import RowLearner
from row_run import answers

torch.set_num_threads(1)

def scene(R, n, ask, signal):
    e = w.Episode(R); row = [('r', i) for i in range(n)]; name = dict(zip(row, w.names_for(R, n)))
    w.explore_row(e, row, name); order = row if R.random() < .5 else row[::-1]
    w.give_view(e, order, signal)
    if ask == 'position': w.ask_position(e, order, name, w.LO)
    elif ask == 'neighbour': w.ask_neighbour(e, order, name)
    else: w.ask_distance(e, order, name)
    e.place = {name[o]: i + 1 for i, o in enumerate(order)}
    return e

def show(label, groups):
    print(f'{label:<34}', '  '.join(f'{k}: {sum(v) / len(v):.2f} ({len(v)})' for k, v in sorted(groups.items())))

def main(path, N=400):
    m = RowLearner(); s = torch.load(path); m.load_state_dict(s['model']); m.eval()
    print(path)
    R = random.Random('diagnose'); T = lambda eps: zip(eps, answers(m, eps))
    by = collections.defaultdict(lambda: collections.defaultdict(list))
    for e, (a, _) in T([w.ep_counted(R) for _ in range(5 * N)]): by['practised, last question'][e.q[-1]['kind']].append(a in e.q[-1]['ok'])
    for e, (a, _) in T([w.ep_counted(R, nq=1) for _ in range(5 * N)]): by['practised, first question'][e.q[-1]['kind']].append(a in e.q[-1]['ok'])
    for n in range(5, w.LONGEST + 1):
        kinds = collections.Counter()
        for e, (a, _) in T([scene(R, n, 'position', R.choice(['stated', 'shown'])) for _ in range(N)]):
            q = e.q[-1]; k = q['k']; ok = a == k
            by['position, by length'][n].append(ok); by[f'position, {n} in row, by place'][k].append(ok)
            kinds['right' if ok else 'counted from other end' if a == n + 1 - k else 'one off' if abs(a - k) == 1 else 'past end of row' if w.is_num(a) and a > n else 'other number' if w.is_num(a) else 'not a number'] += 1
        print(f'position answers, {n} in row:', dict(kinds.most_common()))
        kinds = collections.Counter()
        for e, (a, _) in T([scene(R, n, 'distance', R.choice(['stated', 'shown'])) for _ in range(N)]):
            q = e.q[-1]; ok = a in q['ok']; t = q['target']; sign = 1 if q['asked'][1] == w.W['after'] else -1
            start = t - sign * q['d']; got = e.place.get(a)
            by['distance, by length'][n].append(ok); by[f'distance, {n} in row, by steps'][q['d']].append(ok)
            kinds['right' if ok else 'not in row' if got is None else 'same object' if got == start else 'right way, wrong number of steps' if (got - start) * sign > 0 else 'wrong way, right steps' if abs(got - start) == q['d'] else 'wrong way'] += 1
        print(f'distance answers, {n} in row:', dict(kinds.most_common()))
    for k, g in by.items(): show(k, g)

if __name__ == '__main__': main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 400)
