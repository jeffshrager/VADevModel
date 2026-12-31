# Session summary, 2026-12-30: the first learners that count rows

Continues `20261230_language_stage.md`. Details and numbers are in `paper/design_log.md`.

## Where things stand

**There is still no evidence for or against View Application (VA).** All learners so far were pilots, and the design changed because of what they did. The main runs have not started and the predictions are not written.

## What we learned

- **The language stage can be learned without interruption,** but the time varies: 12,500 to 25,000 steps on rows of 5-8, 20,750 to 25,750 on rows of 5-12. One of eight learners never learned which side "next" means, even after 50,000 steps.
- **Learners that never counted a row** did not carry counting over from sounds to rows (four of four).
- **Practice on rows of 5 and 6 was too narrow.** Learners failed on 7 and 8. With practice on 5, 6, 8, 9 and 10, three learners number objects in rows of 7 correctly 83-90% of the time. Longer rows are worse: 70-77% on 11, 39-45% on 12.
- **Distance is the slowest skill.** Both answers of a pair are right only 28-70% of the time on practised lengths after 24,000 steps.
- **No learner renumbers a row after a removal,** even when the view is given after the removal. But they had not learned what a removal does to a row, and had never met a count that changes, so this says nothing about VA.

## Decisions (Jeff)

- Noticing that a view fits is a separate step from applying it, and may be the same step as in analogy. Phase 4 will score the two separately.
- The practised lengths, held-out lengths and longer training described above.
- **Train from the start with and without removals.** This is the next model.

## Changes

- `row_world.py`, `row_run.py`: rows and sounds of 5 to 12; practice on 5, 6, 8, 9, 10; tests scored separately for practised, in-between (7) and longer rows (11, 12); no question about a row needs a number above ten. 36 checks pass.
- New: `row_diagnose.py` (errors by row length) and `row_removal.py` (what a learner makes of a removal).
- Paper: background revised from the original sources; new section on the counting pilots; the unasked-change test now states what a learner must already know for it to be fair.
- Results: `results/pilot2/`, `results/pilot3/`. The saved learners are only on Jeff's Mac.

## Next steps

1. Build the version with removals: rows with and without removals in the language stage, and counted things that are not in rows, with removals for one group only. Never a removal from a counted row.
2. Pilot it overnight. First check that learners understand removal where they were taught it.
3. Then `PREDICTIONS.md`, and the main runs on new replicates.

## Open questions for Jeff

- **How far should a count extend beyond the practised lengths** to pass? Falling off with length may be a limit of this small learner and not of the view.
- **Does VA require the view to keep up with changes by itself,** or is rebuilding when the view is applied enough?
- Still wanted for the paper: Nelli et al. (2023). The claims marked in blue and some bibliography summaries are unchecked.
