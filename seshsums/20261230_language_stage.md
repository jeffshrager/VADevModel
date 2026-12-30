# Session summary, 2026-12-29 evening to 2026-12-30: the language stage

Continues `20261229_row_as_count.md`.

## Where things stand

**Two learners have now acquired all the language-stage skills we test,** at about 90% or better. **There is still no evidence for or against View Application (VA).** These learners have never heard a number, and the pilot has not been rerun.

## What we learned

- **"Next" was failing on direction.** Learners knew which objects were neighbours but guessed the side. The overall score hid this, because end objects have only one neighbour.
- **More training fixed it.** On objects with two neighbours, where guessing the side gives about 50%:

| Learners | Total steps | Correct |
|---|---|---|
| Mixed 100, 101 | 10,000 | 47%, 61% |
| The same two, continued | 20,000 | 92%, 90% |
| New, shown "next" more often | 10,000 | 51%, 77% |

- **Caution:** continuing also restarted the learning rate at full value, so an uninterrupted run must confirm the length needed.
- **Order of difficulty made no clear difference:** easy-to-hard ended about the same as mixed.
- **Weakest point:** scenes with two rows (83% and 78%).

## Changes

- Row scenes now come in easy, medium and full versions, mixed evenly. Skill tests still use full scenes only.
- The scrambled control no longer teaches a wrong "next". Its count starts at an end, so the first object is always numbered correctly; no count test asks about position one.
- `no-list` is now `no-recitation`, which is what it always did.
- All 15 checks pass, including a new one for the scrambled control.
- The paper has a fuller methods section. `paper/design_log.md` records every change, why, and whether learners' scores prompted it.

## For Jeff to decide, before the main runs

1. **Pass mark for VA.** Suggestion: at least 75% on distance, reversal and unasked change together, on at least 4 of 5 replicates. The best partial solver gets 23%, 26% and 55%.
2. **Skill level needed to end the language stage.** Suggestion: 85% on naming, delayed naming, "next to", and "next"/"previous" for objects with two neighbours.

## Next steps

1. Score "next" on objects with two neighbours in `row_run.py`, and end the language stage on mastery.
2. Confirm the length with uninterrupted runs, and estimate the time for the main runs. The stage may need 15,000-20,000 steps, so they will take longer than planned.
3. Rerun the pilot (`events`, `rows`).
4. Commit `PREDICTIONS.md`, then start the main runs on new replicates.
5. Still open for the paper: the claims marked in blue, 28 unchecked bibliography summaries, and the title of Shrager (1989).

## Added later the same night

- **Traces:** `traces/scenes.md` shows everything the learner receives, moment by moment, in each kind of scene. `row_trace.py` makes it from the same code that feeds the learner. The paper includes one complete scene and points to the rest.
- **Learning curves:** `plot_learning.py` draws the paper's figure. "Next" is learned in two stages: first which objects are neighbours, then which side.
- **To add to `row_run.py`:** log the two-neighbour score and the learning rate at every test. The current logs can't show direction on its own over time.
