"""Why does starting over get in the way of learning when to stop? python rich_why.py GROUP REPLICATE
The first 800 steps with the richer toy over again (same learners, same toys), with the two halves of 'stop' apart: after two
counted runs, how strongly is attention expected to rest, when the toy was told two (it should stop) and when it was told more
(it should go on)? If starting over leads attention to be expected back at the first card every time, those who have it
should go wrong in the first case and not in the second."""
import json, os, random, sys, torch, torch.nn as nn
import numseq_many as y, two_views as v, rich_toy as t

@torch.no_grad()
def look(m, N=150):
    m.eval(); r = {}
    for told in (1, 2):
        S = [t.toy(random.Random(f'stop{i}'), 2, 2, y.SONGS[i % 50], told if told == 1 else 2 + i % 2) for i in range(N)]; c = m(v.collate([e for e, *_ in S]))['care'].softmax(-1)
        p = [float(c[i, q[1], 0]) for i, (_, _, q) in enumerate(S)]; n = 'should stop' if told == 1 else 'should go on'
        r[n] = sum(p) / N; r[n + ', right'] = sum((x > .5) == (told == 1) for x in p) / N
    m.train(); return r

if __name__ == '__main__':
    g, rep = sys.argv[1], int(sys.argv[2]); torch.set_num_threads(1); torch.manual_seed(rep); m = v.TwoLearner(); m.load_state_dict(torch.load(f'runs/rich_raise/{g}_r{rep}.pt')['model']); R = random.Random(f'{rep}-rich'); hist = []
    opt = torch.optim.AdamW(m.parameters(), lr=1e-3, weight_decay=.01); v.WIDE = ''
    for s in range(801):
        if s % 100 == 0: hist.append(dict(step=s, **look(m))); print('ping', g, rep, hist[-1], flush=True)
        for o in opt.param_groups: o['lr'] = 1e-3 * min(1, (s + 1) / 50)
        x = v.collate([t.played(R) for _ in range(64)]); l = v.loss_two(m(x), x); opt.zero_grad(); l.backward(); nn.utils.clip_grad_norm_(m.parameters(), 1.); opt.step()
    os.makedirs('runs/rich_why', exist_ok=True); json.dump(dict(group=g, rep=rep, hist=hist), open(f'runs/rich_why/{g}_r{rep}.json', 'w'), indent=1)
