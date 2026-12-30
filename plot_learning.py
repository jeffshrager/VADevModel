"""Learning curves for the language stage, from the logs in results/naming.

  python plot_learning.py      writes paper/learning_curves.pdf"""
import ast, re
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

INK, SOFT, GRID = '#191919', '#666666', '#e3e3e3'
SKILLS = [('naming', 'Naming', '#257de0'), ('beside', '“Next to”', '#f47230'), ('neighbour', '“Next” and “previous”', '#00b894')]
SIDE_GUESSED = 1 / 3 + 2 / 3 / 2      # a third of questions are about end objects, with one neighbour

def curve(path, start=0):
    out = []
    for line in open(path):
        m = re.match(r'\w+ \d+ (\d+) \d+s (\{.*\})', line)
        if m: out.append((start + int(m[1]), ast.literal_eval(m[2])))
    return out

plt.rcParams.update({'font.family': 'sans-serif', 'font.size': 9, 'text.color': INK, 'axes.labelcolor': SOFT,
                     'xtick.color': SOFT, 'ytick.color': SOFT, 'pdf.fonttype': 42})
fig, axes = plt.subplots(1, 2, figsize=(6.5, 3.1), sharey=True)
for ax, rep in zip(axes, (100, 101)):
    # the second log starts by retesting the learner that ended the first
    pts = curve(f'results/naming/levels_mixed_{rep}.log') + curve(f'results/naming/direction_longer_{rep}.log', 10000)[1:]
    ax.axhline(100 * SIDE_GUESSED, color=SOFT, lw=1.2, ls=(0, (5, 3)), zorder=1)
    for a, b in ((8500, 10000), (18500, 20000)): ax.axvspan(a, b, color='#f1f1f1', lw=0, zorder=0)
    for key, label, color in SKILLS:
        xs, ys = [s for s, _ in pts], [100 * d[key] for _, d in pts]
        ax.plot(xs, ys, color=color, lw=1.8, solid_joinstyle='round', solid_capstyle='round', label=label, zorder=2)
        ax.plot(xs[-1], ys[-1], 'o', color=color, ms=6, mec='white', mew=1.3, zorder=3, clip_on=False)
    ax.set_title(f'Learner {rep}', loc='left', fontsize=9.5, color=INK)
    ax.set(xlim=(0, 20000), ylim=(0, 100), xlabel='Training step')
    ax.set_xticks(range(0, 20001, 5000), ['0', '5,000', '10,000', '15,000', '20,000'])
    ax.set_yticks(range(0, 101, 25), [f'{y}%' for y in range(0, 101, 25)])
    ax.grid(axis='y', color=GRID, lw=.6); ax.set_axisbelow(True)
    for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
    ax.spines['bottom'].set_color(GRID); ax.tick_params(length=0)
axes[0].set_ylabel('Correct')
axes[1].text(19800, 100 * SIDE_GUESSED - 4, 'Guessing the side, 67%', fontsize=8, color=SOFT, va='top', ha='right')
fig.legend(*axes[0].get_legend_handles_labels(), loc='upper left', ncol=3, frameon=False, bbox_to_anchor=(.07, 1.02), handlelength=1.4)
fig.tight_layout(rect=(0, 0, 1, .94), w_pad=2)
fig.savefig('paper/learning_curves.pdf', metadata={'CreationDate': None})
