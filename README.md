# VADevModel

Can a small learner with no built-in mechanism for View Application (VA) come to do VA through perceptual, motor, language and joint-attention experience?

## Current work: row-as-count

A learner knows a row of objects by who is next to whom, and knows counting from elsewhere. Told "this is count", or shown someone starting to count it, can it rebuild the row *as a count*?

| File | What it is |
|---|---|
| `row_world.py` | The world, the training experience, the tests, and scripted solvers |
| `row_model.py` | The learner, a small causal transformer |
| `row_run.py` | Training and testing |
| `row_diagnose.py`, `row_removal.py` | Where a saved learner goes wrong: by row length, and after a removal |
| `test_row_world.py` | Checks, including that no scripted shortcut passes the key tests |
| `PLAN.md` | The approved design |
| `PREDICTIONS.md` | Not written yet. To be committed before the main runs |
| `traces/scenes.md` | Everything the learner sees, does, attends to and hears, moment by moment, for each kind of scene. Made by `row_trace.py` |
| `plot_learning.py` | Draws the paper's learning-curve figure from the logs in `results/naming/` |
| `paper/` | The paper, in progress. Red marks are to do; blue marks are claims not yet checked against their source |
| `related.bib` | Annotated bibliography. Check each entry's `summarybasis` before relying on its summary |
| `results/` | Scores and logs (trained models are not in the repository) |
| `seshsums/` | Session summaries. Start with the latest |

```
python3.12 -m venv .venv
.venv/bin/pip install "torch==2.2.2" "numpy<2" pytest "matplotlib<3.10"
.venv/bin/python -m pytest test_row_world.py
.venv/bin/python row_run.py language 0 50000   # language, until its skills are learned (50000 at most)
.venv/bin/python row_run.py rows 0 24000       # then a condition, branching from that learner
```

## Background

- `PMM.md`, `pmm.py`: the first version, with its brief and early results. The definition of VA and the rationale still apply. The world has been replaced.
- `20260425_VA_Experiments_Proposal.md`, `VAandLLMs.tex`: earlier work looking for VA inside existing LLMs.
