"""Can either sequence come first and the other join? python numseq_entry.py LEARNER.pt

Attention first: the parent leads in silence, never having spoken; at thing k, is the likeliest word, silence apart, the kth?
Sound first: the parent sings the first k-1 words with nothing attended to, then leads on silently from there; at the thing
where attention is taken up, is the word the kth? 'says': the word beats silence too. Entry at 2, 4 and 6 was met by some
learners, each in its own way; 3, 5 and 7 by none. Never taken up: a control, for the song's own timing may bring the word. Song only: how strongly attention is expected to be taken up, averaged
over the moments of a song with nothing attended to, for the count and for songs that were never led."""
import random, sys, torch
import row_world as w, hand_world as h, numseq as q, numseq_many as y, numseq_silent as z
from row_model import load_small
torch.set_num_threads(1); m = load_small(sys.argv[1]); N = 300
@torch.no_grad()
def probs(E): x = {a: torch.from_numpy(v) for a, v in w.collate(E).items()}; o = m(x); return o['word'].softmax(-1), o['care'].softmax(-1), x['on']
def score(p, At, k): v = torch.stack([p[i, At[i][k]] for i in range(N)]); return (100 * (v.argmax(-1) == k + 1).float().mean(), 100 * (v[:, 1:].argmax(-1) == k).float().mean())
R = random.Random('entry'); S = [z.joined(R, 7, 0, 0) for _ in range(N)]; p, _, _ = probs([e for e, _ in S]); A = [score(p, [a for _, a in S], k) for k in range(7)]; B, D = [], []
for k in range(1, 7): S = [z.joined(R, 7, k, k) for _ in range(N)]; p, _, _ = probs([e for e, _ in S]); B.append(score(p, [a for _, a in S], k)); S = [z.joined(R, 7, 7, k) for _ in range(N)]; p, _, _ = probs([e for e, _ in S]); D.append(score(p, [a for _, a in S], k))
def call(s): p, c, on = probs([y.sung(R, s()) for _ in range(N)]); return 100 * float((1 - c[:, 5:][on[:, 5:]][:, 0]).mean())
f = lambda V: ' '.join(f'{a:.0f}/{b:.0f}' for a, b in V)
print(f"{sys.argv[1].split('/')[-1][:-3]:10} says/likeliest | attention first, things 1-7: {f(A)} | sound first, joining at 2-7: {f(B)} | same moments, attention never taken up: {f(D)} | song only, attention expected: count {call(lambda: list(range(1, 8))):.0f} other songs {call(lambda: R.choice(y.SONGS[:90])):.0f}")
