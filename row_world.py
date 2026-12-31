"""Row world: can a learner rebuild a spatial row AS A COUNT?

Every time step carries four streams at once:
  look : what is under the learner's gaze (a random vector per object; zeros = nothing seen)
  move : the learner's own last movement
  word : one word heard, or silence
  care : where the caregiver attends, relative to the learner's gaze

A word names what the CAREGIVER is attending to, which is often not what the learner sees,
so names can only be bound to objects through joint attention.

Episode types
  explore : a row, seen as overlapping fragments, with names, "next", "previous" (no numerals)
  recite  : the count list alone
  events  : a series of sounds in time, counted
  loose   : objects not in a row, counted; in most conditions one may then be taken away, so that
            the numbers after it change
  counted : a row, counted (only in some conditions); nothing is ever taken from a counted row
"""
import random
import numpy as np

D = 16                      # size of a look
NOISE = 0.05                # looks vary slightly from glance to glance
MAXLEN = 48
NNUM, NNAME = 12, 16
LONGEST = 12                # rows seen and sounds counted have 5 to 12 members
COUNTED = (5, 6, 8, 9, 10)  # rows practised in counting: never 7, 11 or 12
HEARD = max(COUNTED)        # the largest number ever said of an object in a row
LENGTHS = dict(practised=COUNTED, between=(7,), longer=(11, 12))    # for the tests
REMOVAL_LENGTHS = dict(LENGTHS, practised=(6, 9, 10))   # the row left is also of a practised length

WORDS = (['<silence>'] + [str(i) for i in range(1, NNUM + 1)] + [f'name{i}' for i in range(NNAME)] +
         ['this', 'is', 'row', 'count', 'start', 'next', 'previous', 'next-to', 'after',
          'before', 'more', 'next2', 'previous2', 'after2', 'before2'])
W = {w: i for i, w in enumerate(WORDS)}
NW = len(WORDS)
SIL = 0
def num(k): return k                       # numeral k has word id k
def is_num(w): return 1 <= w <= NNUM
def is_name(w): return NNUM < w <= NNUM + NNAME

MOVES = ['none', 'left', 'right', 'jump', 'event', 'remove', 'follow', 'other-row',
         'far-left', 'far-right', 'moved']
WALK = ('left', 'right', 'jump', 'far-left', 'far-right')      # how the gaze goes along a row
M = {m: i for i, m in enumerate(MOVES)}
NM = len(MOVES)
CARE_NONE, CARE_SWEEP, CARE_ZERO = 0, 1, 5  # CARE_ZERO + offset, offset in -3..3
NC = 9

CONDITIONS = ['events', 'events-split', 'rows', 'rows-still', 'rows-few', 'scrambled', 'mixed-language',
              'no-motor', 'no-joint', 'no-recitation']


class Episode:
    """Steps, plus a record of each question: position of the answer, and the accepted answers."""
    def __init__(s, R):
        s.R, s.look, s.move, s.word, s.care, s.q = R, [], [], [], [], []
        s.vec, s.at = {}, {}                           # look of each object; its place, if in a row

    def step(s, obj=None, move='none', word=SIL, care=CARE_NONE):
        if obj is None:
            v = np.zeros(D, np.float32)
        else:
            if obj not in s.vec:
                s.vec[obj] = np.array([s.R.gauss(0, 1) for _ in range(D)], np.float32)
            v = s.vec[obj] + NOISE * np.array([s.R.gauss(0, 1) for _ in range(D)], np.float32)
        s.look.append(v); s.move.append(M[move]); s.word.append(word); s.care.append(care)

    def ask(s, words, answers, kind, seen=None, **info):
        """Words of the question, then the answer. Nothing is seen, so no stepping along the row,
        except in naming, where the object named may stay in view (seen)."""
        for w in words:
            s.step(seen, word=w, care=CARE_NONE if seen is None else CARE_ZERO)
        s.q.append(dict(pos=len(s.word), ok=set(answers), kind=kind, asked=list(words), **info))
        s.step(word=s.R.choice(sorted(answers)))


# ---------------------------------------------------------------- pieces of a scene

def names_for(R, n):
    return [NNUM + 1 + i for i in R.sample(range(NNAME), n)]

def explore_row(e, row, name, level=3):
    """See the row as two overlapping fragments, each walked in its own direction. Easier levels:
    1 = one walk from end to end; 1 and 2 = every object named while it is in view."""
    R, n = e.R, len(row)
    if row[0] not in e.at: lay(e, row, even=level == 1)
    if level == 1:
        way = R.choice(['left', 'right'])
        seq = row if way == 'right' else row[::-1]
        for i, o in enumerate(seq): e.step(o, follow(e, seq[i - 1], o) if i else 'jump', name[o], CARE_ZERO)
        return
    c = R.randrange(1, n - 1)
    d = min(n - 1, c + R.randrange(0, 2))            # fragments share one or two objects
    frags = [list(range(0, d + 1)), list(range(c, n))]
    R.shuffle(frags)
    visits = []
    for f in frags:
        way = R.choice(['left', 'right'])
        if way == 'left': f = f[::-1]
        visits += [(p, 'jump' if i == 0 else way) for i, p in enumerate(f)]
    said = []
    for p, _ in visits:
        u, off = R.random(), 0
        if u < .4 and level == 3:                     # caregiver names a neighbour, not this one
            off = R.choice([o for o in (-1, 1) if 0 <= p + o < n])
        said.append(off)
    for p in range(n):                                # everything gets named at least once
        if not any(v[0] + o == p for v, o in zip(visits, said)):
            said[R.choice([i for i, v in enumerate(visits) if v[0] == p])] = 0
    # a repair can un-name something; if so name everything in place
    if {v[0] + o for v, o in zip(visits, said)} != set(range(n)):
        said = [0] * len(visits)
    for j, ((p, mv), off) in enumerate(zip(visits, said)):
        if mv != 'jump': mv = follow(e, row[visits[j - 1][0]], row[p])
        e.step(row[p], mv, name[row[p + off]], CARE_ZERO + off)

def play_series(e, series, name):
    for o in series:
        e.step(o, 'event', name[o], CARE_ZERO)

def remove(e, seq, o):
    e.step(o, 'remove')
    return [x for x in seq if x != o]

def lay(e, row, even=False):
    """Give each object a place. Neighbours are one place apart, or (a third of the time) further."""
    at = 0
    for o in row: e.at[o] = at; at += 1 if even or e.R.random() < .67 else 2

def respace(e, row):
    """Spread the row, so that every gap is long, or squeeze it, so that every gap is short: whichever
    changes something. The learner is told only that things moved. Order and numbers stay."""
    gaps = [e.at[b] - e.at[a] for a, b in zip(row, row[1:])]
    size = e.R.choice([g for g in (1, 2) if any(x != g for x in gaps)])
    for i, o in enumerate(row): e.at[o] = size * i
    e.step(move='moved', care=CARE_SWEEP)

def walk(e, order, name, length=3, over=None):
    """See part of the row again, in either direction. over: a place in the order that must be crossed into."""
    R, n = e.R, len(order); length = min(length, n)
    lo, hi = (0, n - length) if over is None else (max(0, over - length + 1), min(n - length, over - 1))
    i = R.randrange(lo, hi + 1); part = order[i:i + length]
    if R.random() < .5: part = part[::-1]
    for j, o in enumerate(part): e.step(o, follow(e, part[j - 1], o) if j else 'jump', name[o], CARE_ZERO)

def follow(e, a, b):
    """What the learner feels in moving from a to b. Along a row it is a short or a long step, left or
    right; long means any distance beyond one place. Sounds and loose objects have no direction."""
    if a[0] != b[0] or a[0] in ('s', 'b'): return 'follow'
    d = e.at[b] - e.at[a]
    return ('far-' if abs(d) > 1 else '') + ('right' if d > 0 else 'left')

def give_view(e, order, signal, wording='is'):
    """order: the things to be counted, first to last."""
    if signal == 'stated':
        ws = {'is': ['this', 'is', 'count'], 'bare': ['count']}[wording]
        for w in ws:
            e.step(word=W[w], care=CARE_SWEEP if w in ('this', 'count') and w == ws[0] else CARE_NONE)
        e.step(order[0], 'follow', W['start'], CARE_ZERO)
    else:
        for k in (0, 1):
            e.step(order[k], follow(e, order[0], order[1]) if k else 'follow', num(k + 1), CARE_ZERO)

SHOWN = {1: 1, 2: 1, 3: 1}       # how many times "next" is shown before the questions, by level

def show_direction(e, order, times=1):
    times = min(times, len(order) - 1)
    i = e.R.randrange(len(order) - times)
    e.step(order[i], 'follow', W['this'], CARE_ZERO)
    for j in range(i, i + times):
        e.step(order[j + 1], follow(e, order[j], order[j + 1]), W['next'], CARE_ZERO)

def ask_neighbour(e, order, name, split=False, kind='neighbour'):
    R, n = e.R, len(order)
    i = R.randrange(n); opts = []
    if i + 1 < n: opts += [('next', 1), ('after', 1)]
    if i > 0: opts += [('previous', -1), ('before', -1)]
    w, d = R.choice(opts)
    e.ask([W[w + '2' if split else w], name[order[i]]], [name[order[i + d]]], kind, inside=0 < i < n - 1)

def ask_across(e, order, g, name, **info):
    """"Next" or "previous" from one side of a gap to the other. g: place of the first object beyond it."""
    w, a, b = e.R.choice([('next', g - 1, g), ('after', g - 1, g), ('previous', g, g - 1), ('before', g, g - 1)])
    e.ask([W[w], name[order[a]]], [name[order[b]]], 'across', **info)

def ask_name(e, things, name):
    """Three equally common forms: named at once ("this: dax"); "this is dax" with the object in
    view; and "this is dax" with the object gone, so the name must be recalled a moment later, as
    it must be when a count starts. Without the first form, the last is not learned."""
    R = e.R; o = R.choice(things); form = R.randrange(3); seen = o if form == 1 else None
    e.step(o, 'follow', W['this'], CARE_ZERO)
    if form == 0: return e.ask([], [name[o]], 'naming-at-once')
    e.ask([W['is']], [name[o]], 'naming', seen, kept=seen is not None)

def ask_beside(e, order, name, **info):
    i = e.R.randrange(len(order))
    ok = [name[order[j]] for j in (i - 1, i + 1) if 0 <= j < len(order)]
    e.ask([W['next-to'], name[order[i]]], ok, 'beside', **info)

def ask_position(e, order, name, lo=1, at=None, **info):
    k = at if at is not None else e.R.randrange(lo, len(order) + 1)
    e.ask([name[order[k - 1]], W['is']], [num(k)], 'position', k=k, n=len(order), **info)

def ask_distance(e, order, name, lo=1, split=False, **info):
    R, n = e.R, len(order)
    d = R.randrange(lo, n)
    i = R.randrange(0, n - d)
    w, a, b = R.choice([('after', i, i + d), ('before', i + d, i)])
    e.ask([num(d), W[w + '2' if split else w], name[order[a]]], [name[order[b]]], 'distance',
          d=d, n=n, target=b + 1, **info)


# ---------------------------------------------------------------- training episodes

def ep_name(R, nq=6):
    """A few objects, not in a row, shown and named."""
    e = Episode(R); things = [('b', i) for i in range(R.randrange(3, 7))]
    name = dict(zip(things, names_for(R, len(things))))
    for o in things: e.step(o, 'follow', name[o], CARE_ZERO)
    for _ in range(nq): ask_name(e, things, name)
    return e

def ep_explore(R, nq=5, level=3):
    """Levels 1 and 2 ask only about neighbours; level 3 adds second rows and naming. At levels 2 and 3
    a third of the single rows lose an object and a third are spread or squeezed. Half the time part of
    the row is then seen again: three objects, including those on either side of an inner gap. After an
    inner removal the first question is about the gap half the time."""
    e = Episode(R)
    two = level == 3 and R.random() < .2
    rows, pool = [], names_for(R, 16)
    for r in range(2 if two else 1):
        n = R.randrange(4, 6) if two else R.randrange(5, LONGEST + 1)
        row = [(r, i) for i in range(n)]
        rows.append((row, {o: pool.pop() for o in row}))
    if R.random() < .5:
        for w in ('this', 'is', 'row'):
            e.step(word=W[w], care=CARE_SWEEP if w == 'this' else CARE_NONE)
    for r, (row, name) in enumerate(rows):
        if r: e.step(move='other-row')
        explore_row(e, row, name, level)
    row, name = R.choice(rows)
    gap, closed = None, False
    u = 1 if level == 1 or two else R.random()
    e.happened = 'removed' if u < 1 / 3 else 'moved' if u < 2 / 3 else None
    if e.happened == 'moved':
        respace(e, row)
        if R.random() < .5: walk(e, row, name)
    if e.happened == 'removed':
        g = R.randrange(len(row)); row = remove(e, row, row[g])
        if 0 < g < len(row):
            gap, closed = g, R.random() < .5
            if closed: walk(e, row, name, over=g)
    way = R.random() < .5
    order = row if way else row[::-1]
    if gap is not None and not way: gap = len(row) - gap
    show_direction(e, order, SHOWN[level])
    for j in range(nq):
        if j == 0 and gap is not None and R.random() < .5:
            ask_across(e, order, gap, name, closed=closed); continue
        u = R.random() if level == 3 else 0
        if u < .65: ask_neighbour(e, order, name)
        elif u < .8: ask_beside(e, order, name)
        else:
            ask_name(e, order, name)
    return e

def ep_recite(R, split=False, scramble=False):
    e = Episode(R)
    s = '2' if split else ''
    a = R.randrange(1, 8)
    run = list(range(a, min(NNUM, a + R.randrange(4, 9)) + 1))
    if scramble: run = [R.randrange(1, NNUM + 1) for _ in run]
    for k in run: e.step(word=num(k))
    f = (lambda x: R.randrange(1, NNUM + 1)) if scramble else (lambda x: x)
    for _ in range(7):
        t = R.randrange(4); d = R.randrange(1, 8); k = R.randrange(1, NNUM + 1 - d)
        if t == 0: e.ask([W['next' + s], num(min(k, 11))], [num(f(min(k, 11) + 1))], 'recite')
        elif t == 1: e.ask([W['previous' + s], num(k + 1)], [num(f(k))], 'recite')
        elif t == 2: e.ask([num(k), num(d), W['more']], [num(f(k + d))], 'more')
        else:
            w, x, y = R.choice([('after', k, k + d), ('before', k + d, k)])
            e.ask([num(d), W[w + s], num(x)], [num(f(y))], 'more')
    return e

def ep_events(R, split=False, nq=5):
    """Sounds in time. The count may start partway through, so 'start' carries meaning."""
    e = Episode(R)
    n = R.randrange(5, LONGEST + 1)
    series = [('s', i) for i in range(n)]
    name = dict(zip(series, names_for(R, n)))
    order = series[R.randrange(0, 3) if n > 5 else 0:]
    signal, early = R.choice(['stated', 'shown']), R.random() < .4
    if early: give_view(e, order, signal)
    play_series(e, series, name)
    if not early: give_view(e, order, signal)
    ask_count_questions(e, order, name, nq, split)
    return e

def ep_loose(R, nq=5, change=True, split=False):
    """Loose objects, laid out one by one and counted in that order. In three scenes of
    four something happens, before the count is given or after up to two of the questions. One object is
    taken away, so that later numbers change; or things are moved; or one is looked at again. Without
    change, it is always one of the last two, so numbers never change."""
    e = Episode(R); n = R.randrange(5, LONGEST + 1)
    order = [('b', i) for i in range(n)]; name = dict(zip(order, names_for(R, n)))
    for o in order: e.step(o, 'follow', name[o], CARE_ZERO)
    when = R.choice([-1, 0, 1, 2]) if R.random() < .75 else None
    what = R.choice(['removed', 'moved', 'seen'] if change else ['moved', 'seen'])
    def happen(can_go):
        if what == 'removed': return remove(e, order, R.choice(can_go))
        if what == 'moved': e.step(move='moved', care=CARE_SWEEP)
        else: e.step(R.choice(order), 'follow')
        return order
    if when == -1: order = happen(order)
    give_view(e, order, R.choice(['stated', 'shown']))
    for j in range(nq):
        if j == when: order = happen(order[1:])        # the start of the count is never removed
        ask_count_questions(e, order, name, 1, split)
    return e

def ask_count_questions(e, order, name, nq, split=False, row_order=None):
    """row_order: order used for "next" and "previous", when it differs from the count's."""
    for _ in range(nq):
        u = e.R.random()
        if u < .45: ask_position(e, order, name)
        elif u < .85: ask_distance(e, order, name, split=split)
        else: ask_neighbour(e, row_order or order, name, split=split)

def ep_counted(R, scramble=False, nq=5):
    """Counted rows: only the lengths in COUNTED, view always given after exploring, nothing ever removed."""
    e = Episode(R)
    n = R.choice(COUNTED)
    row = [('r', i) for i in range(n)]
    name = dict(zip(row, names_for(R, n)))
    explore_row(e, row, name)
    order = row if R.random() < .5 else row[::-1]
    row_order = order
    # Numbers are scrambled but "next" is not. The count still starts at an end, as in 'rows', since
    # otherwise nothing would tell the learner which way "next" runs.
    if scramble: order = order[:1] + R.sample(order[1:], n - 1)
    give_view(e, order, R.choice(['stated', 'shown']))
    ask_count_questions(e, order, name, nq, row_order=row_order)
    return e

def training_episode(R, cond, stage, level=None):
    """stage: 1 = prior language only, 2 = everything, 'mix' = both at overall proportions.
    level: difficulty of row scenes; None = an even mixture of easy, medium and full."""
    split = cond == 'events-split'
    if stage == 'mix':                                # same totals as stage 1 then stage 2
        stage = 1 if R.random() < STAGE1_SHARE else 2
    if stage == 1 or R.random() < .3:
        e = ep_name(R) if R.random() < .3 else ep_explore(R, level=level or R.randrange(1, 4))
    else:
        u = R.random()
        has_rows = cond not in ('events', 'events-split')
        if not has_rows and u > .55: u = R.uniform(.15, .55)
        if cond == 'rows-few' and .55 < u < .9: u = .2       # sounds in place of most counted rows
        if u < .15: e = ep_recite(R, split, scramble=cond == 'no-recitation')
        elif u < .3: e = ep_events(R, split)
        elif u < .55: e = ep_loose(R, change=cond != 'rows-still', split=split)
        else: e = ep_counted(R, scramble=cond == 'scrambled')
    if cond == 'no-motor':
        e.move = [R.choice([M[x] for x in WALK]) if MOVES[m] in WALK else m for m in e.move]
    if cond == 'no-joint':
        e.care = [CARE_ZERO + R.randrange(-1, 2) if c >= CARE_ZERO - 3 and c > 1 else c for c in e.care]
    return e

STAGE1_SHARE = 0.4


# ---------------------------------------------------------------- tests

LO = 3      # position 1 is shown by "start"; 1 and 2 are both spoken in the shown signal

def probe(R, test, signal='stated', length=None, split=False, early=False):
    """One episode per item, except reversal and distance: the same row counted from each end.
    Only the LAST question of an episode is scored, and it is the only one about the count. length: one length, or several to
    draw from. No answer about a row is a number above HEARD, so an unheard number never explains failure."""
    if test in ('neighbour', 'neighbour-inside', 'beside', 'naming', 'naming-delayed'):
        # neighbour-inside: only objects with a neighbour on each side, so guessing the side gets half
        while True:
            e = ep_explore(R, nq=1); q = e.q[-1]
            if test == 'neighbour-inside' and not q.get('inside'): continue
            if q['kind'] == test.split('-')[0] and q.get('kept', True) == (test != 'naming-delayed'): return [e]
    if test == 'neighbour-across':                    # across a gap that was never crossed in view
        while True:
            e = ep_explore(R, nq=1)
            if e.q[-1]['kind'] == 'across' and not e.q[-1]['closed']: return [e]
    if test.startswith('loose-'):
        # loose-position: nothing removed. loose-removed(-first): removed after (before) the count is
        # given; the question is about an object beyond it
        n = R.randrange(5, LONGEST + 1); order = [('b', i) for i in range(n)]
        e = Episode(R); name = dict(zip(order, names_for(R, n)))
        for o in order: e.step(o, 'follow', name[o], CARE_ZERO)
        if test == 'loose-position': give_view(e, order, signal); ask_position(e, order, name, LO); return [e]
        r = R.randrange(2, n - 1); k = R.randrange(max(r + 1, LO + 1), n + 1); target = order[k - 1]
        if test != 'loose-removed-first': give_view(e, order, signal)
        if test in ('loose-moved', 'loose-seen'):
            if test == 'loose-moved': e.step(move='moved', care=CARE_SWEEP)
            else: e.step(R.choice(order), 'follow')
            ask_position(e, order, name, at=k, was=k - 1); return [e]
        left = remove(e, order, order[r - 1])
        if test == 'loose-removed-first': give_view(e, left, signal)
        ask_position(e, left, name, at=k - 1, was=k)
        return [e]
    if test == 'neighbour-moved':                     # after the row was spread or squeezed
        while True:
            e = ep_explore(R, nq=1)
            if e.happened == 'moved' and e.q[-1]['kind'] == 'neighbour': return [e]
    if test in ('recite', 'more'):
        while True:
            e = ep_recite(R, split)
            if e.q[-1]['kind'] == test: return [e]
    ns = (length,) if isinstance(length, int) else length or range(5, LONGEST + 1)
    n = R.choice([x for x in ns if x > 5 or test != 'reversal'])   # reversal needs an off-centre object
    if test.startswith('events-'):
        e = Episode(R)
        s = [('s', i) for i in range(n)]; name = dict(zip(s, names_for(R, n)))
        play_series(e, s, name); give_view(e, s, signal)
        if test == 'events-position': ask_position(e, s, name, LO)
        else: ask_distance(e, s, name, 2, split)
        return [e]
    row = [('r', i) for i in range(n)]
    name = dict(zip(row, names_for(R, n)))
    order = row if R.random() < .5 else row[::-1]
    if test == 'reversal':
        # an object numbered at least 3 from both ends, and not the middle one
        ks = [k for k in range(LO, n - LO + 2) if k != n + 1 - k]
        k, state = R.choice(ks), R.getrandbits(32)
        out = []
        for o, kk in ((order, k), (order[::-1], n + 1 - k)):
            R2 = random.Random(state); e = Episode(R2)
            explore_row(e, row, name); give_view(e, o, signal); ask_position(e, o, name, at=kk)
            out.append(e)
        return out
    if test == 'distance':
        # Same row counted from each end, about an object with room on BOTH sides. Otherwise the
        # question can be answered without knowing which way the count runs.
        d = R.randrange(2, (n - 1) // 2 + 1); i = R.randrange(d, n - d)
        way, state, out = R.choice(['after', 'before']), R.getrandbits(32), []
        for o in (order, order[::-1]):
            R2 = random.Random(state); e = Episode(R2)
            if early: lay(e, row); give_view(e, o, signal)
            explore_row(e, row, name)
            if not early: give_view(e, o, signal)
            j = o.index(row[i]); t = j + d if way == 'after' else j - d
            e.ask([num(d), W[way + '2' if split else way], name[row[i]]], [name[o[t]]], 'distance', d=d, n=n, target=t + 1)
            out.append(e)
        return out
    e = Episode(R)
    if test == 'scope':                               # two rows, one counted, ask about the other
        n2 = 4; row = row[:4]; other = [('o', i) for i in range(n2)]
        nm = dict(zip(row + other, names_for(R, 8)))
        a, b = (row, other) if R.random() < .5 else (other, row)
        explore_row(e, a, nm); e.step(move='other-row'); explore_row(e, b, nm)
        order = row if R.random() < .5 else row[::-1]
        give_view(e, order, signal)
        ask_position(e, other, nm, LO)
        return [e]
    if test == 'removed-first':                       # removed before the view is given
        explore_row(e, row, name)
        r = R.randrange(2, n - 1); k = R.randrange(max(r + 1, LO + 1), min(n, HEARD + 1) + 1); target = order[k - 1]
        left = remove(e, order, order[r - 1]); give_view(e, left, signal)
        ask_position(e, left, name, at=k - 1, was=k)
        return [e]
    wording = 'bare' if test == 'bare' else 'is'
    if early: lay(e, row); give_view(e, order, signal, wording)
    explore_row(e, row, name)
    if not early: give_view(e, order, signal, wording)
    if test in ('position', 'bare'): ask_position(e, order, name, at=R.randrange(LO, min(n, HEARD) + 1))
    elif test == 'beside-counted': ask_beside(e, order, name)
    elif test in ('spread', 'seen', 'stranger'):
        # changes that leave every number as it was; "was" is the answer of one who takes one off anyway
        k = R.randrange(LO + 1, min(n, HEARD) + 1)
        if test == 'spread': respace(e, row); walk(e, row, name)
        if test == 'seen': e.step(R.choice(row), 'follow')
        if test == 'stranger': remove(e, [], ('b', 0))          # something never seen before is taken away
        ask_position(e, order, name, at=k, was=k - 1)
    elif test in ('removed', 'removed-crossed', 'removed-before'):
        # remove something the count passes (removed) or has not reached (removed-before);
        # removed-crossed: part of the row is then seen again, across the gap
        if test != 'removed-before':
            r = R.randrange(2, n - 1); k = R.randrange(max(r + 1, LO + 1), min(n, HEARD + 1) + 1)
        else:
            r = R.randrange(LO + 1, n + 1); k = R.randrange(LO, min(r, HEARD + 1))
        target = order[k - 1]
        left = remove(e, order, order[r - 1])
        if test == 'removed-crossed': walk(e, left, name, over=r - 1)
        ask_position(e, left, name, at=left.index(target) + 1, was=k)
    else: raise ValueError(test)
    return [e]


# ---------------------------------------------------------------- arrays

def collate(eps):
    L = max(len(e.word) for e in eps); B = len(eps)
    assert L <= MAXLEN, L
    x = dict(look=np.zeros((B, L, D), np.float32), move=np.zeros((B, L), np.int64),
             word=np.zeros((B, L), np.int64), care=np.zeros((B, L), np.int64), on=np.zeros((B, L), bool))
    for b, e in enumerate(eps):
        l = len(e.word)
        x['look'][b, :l] = np.stack(e.look); x['on'][b, :l] = True
        for k in ('move', 'word', 'care'): x[k][b, :l] = getattr(e, k)
    return x


# ---------------------------------------------------------------- scripted solvers
# These read ONLY the streams, up to the question, never the generator's own bookkeeping.

class Reading:
    """What a perfect observer can recover from the streams."""
    def __init__(s, e):
        p = s.p = e.q[-1]['pos']; s.asked = e.word[p - len(e.q[-1]['asked']):p]
        s.vecs, s.name, s.links, s.gone = [], {}, set(), None
        s.first = s.second = None; s.series = []; s.named_view = False; pend = []; prev = None
        for t in range(p - len(s.asked)):
            mv, w, c = MOVES[e.move[t]], e.word[t], e.care[t]
            o = s.ident(e.look[t]) if np.abs(e.look[t]).sum() > 0 else None
            led = w in (W['this'], W['next'], W['start'], num(1), num(2)) and o is not None
            side = mv.replace('far-', '')
            if side in ('left', 'right') and prev is not None and not led and s.gone is None:
                s.links.add((prev, o) if side == 'right' else (o, prev))
            if mv == 'event' or mv == 'follow' and is_name(w): s.series.append(o)      # sounds, loose objects
            if mv in WALK + ('event', 'follow') and is_name(w): pend.append((o, c - CARE_ZERO, w))
            if mv == 'remove': s.gone = o
            if led:
                if w in (W['start'], num(1)): s.first = o
                if w in (num(2), W['next']): s.second = o
                if w == W['this']: s.first = o
            prev = o if mv in WALK and not led else None
        s.right = dict(s.links); s.left = {b: a for a, b in s.links}
        for _ in range(2):
            for o, off, w in pend:
                x = o
                for _ in range(abs(off)): x = (s.right if off > 0 else s.left).get(x)
                if x is not None: s.name[w] = x
        s.byobj = {o: w for w, o in s.name.items()}

    def ident(s, v):
        for i, u in enumerate(s.vecs):
            if ((u - v) ** 2).mean() < .1: return i
        s.vecs.append(v); return len(s.vecs) - 1

    def order(s):
        """The things in counting order from the start, after any removal."""
        if s.series: seq = s.series[s.series.index(s.first):]
        else:
            step = s.right if s.first in s.right else s.left
            seq, o = [], s.first
            while o is not None: seq.append(o); o = step.get(o)
        return [o for o in seq if o != s.gone]

def solve(who, e, R):
    """Return a word. who: ideal, guess, neighbours, numerals, next-only, no-direction, copy, ignore-change."""
    r = Reading(e); a = r.asked
    numeric = a[-1] == W['is']                        # "dax is ?" wants a numeral
    seen_names = sorted(r.name)
    refer = next((w for w in a if is_name(w)), None)
    others = [w for w in seen_names if w != refer] or [SIL]
    n_seen = len(r.byobj)
    def guess(): return R.randrange(LO, n_seen + 1) if numeric else R.choice(others)
    if who == 'guess': return guess()
    if who == 'copy':                                 # last numeral or name heard before the question
        for t in range(r.p - len(a) - 1, -1, -1):
            if (is_num if numeric else is_name)(e.word[t]): return e.word[t]
        return guess()
    if who == 'numerals':                             # knows the count list, not the objects
        ns = [w for w in a if is_num(w)]
        return guess() if not ns else R.choice(others)
    if who == 'neighbours':                           # knows who is beside whom, no direction or number
        if numeric: return guess()
        o = r.name[refer]
        nb = [r.byobj[x] for x in (r.right.get(o), r.left.get(o)) if x in r.byobj]
        return R.choice(nb or others)
    if who == 'no-direction':                         # knows the row and number, not which way the count runs
        r.first = R.choice([o for o in r.byobj if (o in r.right) != (o in r.left)])
    seq = r.order(); o = r.name[refer]
    if who == 'next-only':                            # knows direction along the row, not number
        if numeric: return guess()
        i = seq.index(o) + (1 if a[1] == W['after'] else -1)
        return r.byobj[seq[i]] if 0 <= i < len(seq) else guess()
    if who == 'ignore-change':                        # counted once, does not update
        r.gone = None; seq = r.order()
    if numeric: return num(seq.index(o) + 1)
    d = a[0]
    return r.byobj[seq[seq.index(o) + (d if a[1] in (W['after'], W['after2']) else -d)]]
