"""Figure: songs never met with things, by how the learner was raised. python paper_figure.py"""
import glob, re
import matplotlib; matplotlib.use('pdf'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.family': 'serif', 'font.size': 9, 'pdf.fonttype': 42})
right = lambda f: int(re.search(r'right, in step (\d+)', open(f).read()).group(1))
ROWS = [('50 songs, 2 to 7 things', [46, 55, 67, 29]), ('50 songs, 2 to 5 things', [25, 26, 39, 20]), ('50 songs, always 5 things', None), ('10 songs, 2 to 7 things', [7, 8, 2, 2]),
        ('50 songs, 2 to 7, names out of step', None), ('50 songs, always 5, names out of step', None), ('50 songs, 2 to 7, parent falls silent', [10, 4, 23, 0]), ('50 songs, 2 to 5, parent falls silent', [2, 8, 12, 7]), ('50 songs, 2 to 7, recurrent network', [42, 58, 47, 85]), ('10 songs, 2 to 7, recurrent network', [2, 2, 6, 9])]
DIR = {2: 'many6/fifty5', 4: 'many7/upto7', 5: 'many7/five'}
fig, ax = plt.subplots(figsize=(6.2, 3.5)); Y = [0, 1, 2, 3, 4.6, 5.6, 7.2, 8.2, 9.8, 10.8]
for i, (name, v) in enumerate(ROWS):
    v = v or [right(f) for f in sorted(glob.glob(f'results/{DIR[i]}/speaks_r?.txt'))]; print(name, v); m = sum(v) / len(v)
    ax.plot([m, m], [Y[i] - .32, Y[i] + .32], color='#333333', lw=1.6, zorder=2); ax.scatter(v, [Y[i]] * len(v), s=30, color='#2a78d6', edgecolor='white', linewidth=.8, zorder=3)
ax.axvline(4.2, color='#888888', lw=.9, ls=(0, (4, 3)), zorder=1); ax.text(5, -.85, 'guessing', color='#555555', fontsize=8, va='center')
ax.set_yticks(Y, [r[0] for r in ROWS]); ax.set_ylim(11.4, -1.3); ax.set_xlim(-2, 92); ax.set_xlabel('Right next word of an unmet song (% of rows)')
ax.tick_params(length=0); ax.grid(axis='x', color='#e6e6e6', lw=.7); ax.set_axisbelow(True)
for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig('paper/unmet_songs.pdf')
