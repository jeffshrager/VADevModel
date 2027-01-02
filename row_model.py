"""The learner: a small causal transformer that predicts the next moment in every stream.
Nothing in it refers to rows, counts or views. Adapted from PMM in pmm.py."""
import torch, torch.nn as nn, torch.nn.functional as F
from row_world import D, NW, NM, NC, MAXLEN


class Block(nn.Module):
    """A standard pre-norm transformer layer, written out because torch's own is slower on CPU."""
    def __init__(s, d, heads):
        super().__init__()
        s.heads, s.n1, s.n2 = heads, nn.LayerNorm(d), nn.LayerNorm(d)
        s.qkv, s.out = nn.Linear(d, 3 * d), nn.Linear(d, d)
        s.mlp = nn.Sequential(nn.Linear(d, 4 * d), nn.ReLU(), nn.Linear(4 * d, d))
    def forward(s, h):
        B, L, d = h.shape
        q, k, v = s.qkv(s.n1(h)).view(B, L, 3, s.heads, d // s.heads).permute(2, 0, 3, 1, 4)
        a = F.scaled_dot_product_attention(q, k, v, is_causal=True)
        h = h + s.out(a.transpose(1, 2).reshape(B, L, d))
        return h + s.mlp(s.n2(h))


class RowLearner(nn.Module):
    def __init__(s, d=128, layers=4, heads=4):
        super().__init__()
        s.pos = nn.Parameter(0.02 * torch.randn(MAXLEN, d))
        s.look = nn.Linear(D, d)
        s.emb = nn.ModuleDict(dict(word=nn.Embedding(NW, d), move=nn.Embedding(NM, d), care=nn.Embedding(NC, d)))
        s.tr = nn.Sequential(*[Block(d, heads) for _ in range(layers)])
        s.norm = nn.LayerNorm(d)
        s.head = nn.ModuleDict(dict(word=nn.Linear(d, NW), move=nn.Linear(d, NM), care=nn.Linear(d, NC), look=nn.Linear(d, D)))

    def forward(s, x):
        L = x['word'].shape[1]
        h = s.pos[:L] + s.look(x['look']) + sum(e(x[k]) for k, e in s.emb.items())
        h = s.norm(s.tr(h))
        return {k: f(h) for k, f in s.head.items()}


class RecurrentLearner(nn.Module):
    """The same streams, with an LSTM in place of the transformer and no code for a moment's place."""
    def __init__(s, d=112):
        super().__init__()
        s.look = nn.Linear(D, d)
        s.emb = nn.ModuleDict(dict(word=nn.Embedding(NW, d), move=nn.Embedding(NM, d), care=nn.Embedding(NC, d)))
        s.rnn = nn.LSTM(d, d, batch_first=True)
        s.head = nn.ModuleDict(dict(word=nn.Linear(d, NW), move=nn.Linear(d, NM), care=nn.Linear(d, NC), look=nn.Linear(d, D)))

    def forward(s, x):
        h, _ = s.rnn(s.look(x['look']) + sum(e(x[k]) for k, e in s.emb.items()))
        return {k: f(h) for k, f in s.head.items()}


def load_small(path):
    """A saved small learner of either sort."""
    d = torch.load(path)['model']; m = RecurrentLearner() if 'rnn.weight_ih_l0' in d else RowLearner(d=64, layers=2, heads=4)
    m.load_state_dict(d); return m.eval()


SIDE = 0.1      # weight of each non-word stream

def loss_fn(out, x):
    on = x['on'][:, 1:]
    ce = lambda k: F.cross_entropy(out[k][:, :-1][on], x[k][:, 1:][on])
    look = F.mse_loss(out['look'][:, :-1][on], x['look'][:, 1:][on])
    return ce('word') + SIDE * (ce('move') + ce('care') + look)
