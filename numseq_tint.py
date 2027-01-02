"""Under the silence: is the next word of a song expected, faintly, as attention arrives at the next thing?

python numseq_tint.py LEARNER.pt LED SONGS. The parent says three words of a song in step along blocks, then only
leads. Without letting the learner speak: the weight on any word, and how often the strongest word apart from silence
is the song's next, while attention rests at the third thing and when it arrives at the fourth."""
import random, sys, torch
import row_world as w, numseq as q, numseq_many as y
from row_model import RowLearner

torch.set_num_threads(1)
def main(path, led, known, N=30):
    m = RowLearner(d=64, layers=2, heads=4); m.load_state_dict(torch.load(path)['model']); m.eval(); print(path.split('/')[-1])
    for name, songs in (('led', y.SONGS[:led][:10]), ('never led', y.SONGS[led:known][:10])):
        r = dict(rest=[0, 0, 0], arrive=[0, 0, 0])
        for s in songs:
            R = random.Random(str(s)); S = [q.meet(R, 'blocks', 3, 7, s) for _ in range(N)]
            with torch.no_grad(): p = m({k: torch.from_numpy(v) for k, v in w.collate([e for e, _, _ in S]).items()})['word'].softmax(-1)
            for i, (_, at, wait) in enumerate(S):
                for k, ts in (('rest', wait), ('arrive', [at[3]])):
                    for t in ts: r[k][0] += 1; r[k][1] += float(1 - p[i, t, 0]); r[k][2] += int(p[i, t, 1:].argmax()) + 1 == s[3]
        print(f'  {name:9}', ' | '.join(f'{k}: any word {100 * b / n:3.0f}, strongest is the right one {100 * c / n:3.0f}' for k, (n, b, c) in r.items()))

if __name__ == '__main__': main(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))
