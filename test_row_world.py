"""Checks on the row world, including the gate: the ideal observer passes every count test, and no
shortcut does. Run `python test_row_world.py` for the full table, or use pytest."""
import random
import numpy as np
import pytest
import row_world as w

SOLVERS = ['ideal', 'guess', 'neighbours', 'numerals', 'next-only', 'no-direction', 'copy', 'ignore-change']
TESTS = ['position', 'distance', 'reversal', 'removed', 'removed-crossed', 'removed-first', 'removed-before', 'spread', 'seen', 'stranger']
KEY = ['distance', 'reversal', 'removed']


def score(test, who, signal, n=1500, seed=0, **kw):
    R, G, hit = random.Random(seed), random.Random(seed + 1), 0
    for _ in range(n):
        eps = w.probe(R, test, signal, **kw)
        hit += all(w.solve(who, e, G) in e.q[-1]['ok'] for e in eps)   # reversal, distance: both ends right
    return hit / n


@pytest.mark.parametrize('lengths', w.LENGTHS)
@pytest.mark.parametrize('signal', ['stated', 'shown'])
@pytest.mark.parametrize('early', [False, True])
def test_gate_ideal(signal, early, lengths):
    for t in TESTS:
        if early and t == 'reversal': continue
        assert score(t, 'ideal', signal, 400, early=early, length=w.LENGTHS[lengths]) > .99, t


@pytest.mark.parametrize('signal', ['stated', 'shown'])
@pytest.mark.parametrize('test', KEY)
@pytest.mark.parametrize('lengths', w.LENGTHS)
def test_gate_shortcuts(test, signal, lengths):
    for s in SOLVERS[1:-1]:
        # without direction there are two candidates: 1 in 4 to get both ends, 1 in 2 when only one is asked
        assert score(test, s, signal, length=w.LENGTHS[lengths]) < (.6 if (test, s) == ('removed', 'no-direction') else .35), s
    if test == 'removed': assert score(test, 'ignore-change', signal, length=w.LENGTHS[lengths]) < .01


def test_ideal_on_events():
    for t in ('events-position', 'events-distance', 'loose-position', 'loose-removed', 'loose-removed-first', 'loose-moved', 'loose-seen'):
        for signal in ('stated', 'shown'):
            assert score(t, 'ideal', signal, 300) > .99


def test_probe_answer_never_given():
    """Before the question, no numeral that answers a position probe has been spoken."""
    R = random.Random(3)
    for signal in ('stated', 'shown'):
        for t in ('position', 'reversal', 'removed'):
            for _ in range(500):
                for e in w.probe(R, t, signal):
                    q = e.q[-1]
                    assert not (q['ok'] & set(e.word[:q['pos']]) and t != 'removed'), t
                    assert len(e.q) == 1


def test_conditions():
    """What each condition must and must not contain."""
    R = random.Random(4)
    for cond in w.CONDITIONS:
        for stage in (1, 2, 'mix'):
            for _ in range(400):
                e = w.training_episode(R, cond, stage)
                assert len(e.word) <= w.MAXLEN
                nums = any(w.is_num(x) for x in e.word)
                row = any(w.MOVES[m] in w.WALK for m in e.move)
                if stage == 1: assert not nums
                if cond in ('events', 'events-split'): assert not (nums and row)
                if cond == 'events-split' and nums:
                    assert not {w.W[x] for x in ('next', 'previous', 'after', 'before')} & set(e.word)
                if nums and row: assert len({x for x in e.word if w.is_name(x)}) in w.COUNTED


def test_removals():
    """No learner sees anything taken from a counted row. Only 'rows-still' never sees a counted thing
    taken away. A third of the single rows of the language stage (levels 2 and 3) have a removal."""
    R = random.Random(9)
    for cond in w.CONDITIONS:
        both = 0
        for _ in range(3000):
            e = w.training_episode(R, cond, 2)
            nums = any(w.is_num(x) for x in e.word); gone = w.M['remove'] in e.move
            row = any(w.MOVES[m] in w.WALK for m in e.move)
            assert not (nums and row and (gone or w.M['moved'] in e.move)), cond
            both += nums and gone
        assert (both == 0) == (cond == 'rows-still'), cond
    for level, lo, hi in ((1, 0, 0), (2, .29, .38), (3, .22, .32)):        # a fifth of level 3 has two rows
        share = sum(w.M['remove'] in w.ep_explore(R, level=level).move for _ in range(3000)) / 3000
        assert lo <= share <= hi, (level, share)


def test_spacing():
    """Spreading or squeezing changes some step and no neighbour or number; a removal leaves a long step."""
    R = random.Random(12); steps = {'near': 0, 'far': 0}
    for _ in range(500):
        e = w.Episode(R); n = R.randrange(5, w.LONGEST + 1); row = [('r', i) for i in range(n)]
        name = dict(zip(row, w.names_for(R, n))); w.explore_row(e, row, name)
        before = [w.follow(e, a, b) for a, b in zip(row, row[1:])]
        for s in before: steps['far' if 'far' in s else 'near'] += 1
        g = R.randrange(1, n - 1); left = [o for o in row if o != row[g]]
        assert w.follow(e, left[g - 1], left[g]) == 'far-right'
        w.respace(e, row); after = [w.follow(e, a, b) for a, b in zip(row, row[1:])]
        assert after != before and len(set(after)) == 1
        k = len(e.move); w.walk(e, left, name, over=g)
        assert name[left[g - 1]] in e.word[k:] and name[left[g]] in e.word[k:]
    assert .28 < steps['far'] / sum(steps.values()) < .38


def test_across_gap():
    """The question about the gap has the answer a perfect observer gives, and nothing showed it."""
    R = random.Random(10)
    for _ in range(500):
        e, = w.probe(R, 'neighbour-across'); q = e.q[-1]; r = w.Reading(e); o = r.name[q['asked'][1]]
        walk = lambda m, o: m.get(m.get(o)) if m.get(o) == r.gone else None
        assert next(iter(q['ok'])) in {r.byobj.get(walk(m, o)) for m in (r.right, r.left)}


def test_held_out():
    """Counted practice uses only the practised lengths and never a number above HEARD of a row; the
    tests use the lengths they say, and never need an unheard number. Sounds use every number."""
    R = random.Random(8); sounds = set()
    for _ in range(3000):
        e = w.ep_counted(R)
        assert sum(q['kind'] == 'position' and q['k'] > w.HEARD for q in e.q) == 0
        assert len(w.Reading(e).byobj) in w.COUNTED
        assert 'remove' not in {w.MOVES[m] for m in e.move}
        sounds |= {x for x in w.ep_events(R).word if w.is_num(x)}
    assert sounds == set(range(1, w.NNUM + 1))
    for g, ns in w.LENGTHS.items():
        assert g == 'practised' or not set(ns) & set(w.COUNTED)
        for t in TESTS:
            for _ in range(300):
                for e in w.probe(R, t, 'stated', length=ns):
                    r = w.Reading(e); assert len(r.byobj) in ns, (g, t)
                    if t != 'distance': assert max(e.q[-1]['ok']) <= w.HEARD


def test_scrambled_keeps_next():
    """In counted rows, "next" and "previous" follow the row as seen, even when numbers are scrambled;
    numbers follow the row only when they are not."""
    for cond in ('rows', 'scrambled'):
        R, asked, inorder, numbered = random.Random(6), 0, 0, 0
        for _ in range(1500):
            e = w.ep_counted(R, scramble=cond == 'scrambled')
            qs = e.q
            for q in qs:
                e.q = [q]; r = w.Reading(e); seq = r.order(); word = q['asked'][0]
                if q['kind'] == 'neighbour':
                    i = seq.index(r.name[q['asked'][1]]) + (1 if word in (w.W['next'], w.W['after']) else -1)
                    assert q['ok'] == {r.byobj[seq[i]]}; asked += 1
                elif q['kind'] == 'position' and q['k'] > 1:
                    numbered += 1; inorder += q['ok'] == {w.num(seq.index(r.name[word]) + 1)}
        assert asked > 500
        assert inorder == numbered if cond == 'rows' else inorder / numbered < .35


def test_reproducible():
    a, b = (w.collate([w.training_episode(random.Random(5), 'rows', 2)]) for _ in range(2))
    assert all(np.array_equal(a[k], b[k]) for k in a)


if __name__ == '__main__':
    for signal in ('stated', 'shown'):
        print(f'\n{signal:16s}' + ''.join(f'{s:>14s}' for s in SOLVERS))
        for t in TESTS:
            print(f'{t:16s}' + ''.join(f'{score(t, s, signal):14.2f}' for s in SOLVERS))


def test_coherence_kinds():
    """row_coherence.py: what counts as one count, and what does not."""
    from row_coherence import kind
    assert kind([1, 2, 3, 4], 5, 3) == 'right' and kind([1, 2, 4, 5], 5, 3) == 'old count'
    assert kind([2, 3, 4, 5, 6], 5, None) == 'shifted' and kind([5, 4, 3, 2, 1], 5, None) == 'shifted'
    assert kind([1, 2, 3, 4, 5, 6, 6], 7, None) == 'mixed'                    # counts up but ends on the same number
    assert kind([1, 2, 4, 4], 5, 3) == 'mixed' and kind([1, 2, None], 3, None) == 'mixed'
