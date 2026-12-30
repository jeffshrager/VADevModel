# Session summary, 2026-12-29: from PMM to row-as-count

## Where things stand

**There is no evidence of View Application (VA) yet.** The world, learner, tests and training code are built. The pilot failed its check on ordinary skills: the learner did not connect what an object looks like with its name. Naming has since been repaired; "next" and "previous" are partly repaired. The pilot has to be rerun before the main runs. Predictions have not been written or committed.

## Decisions

- **PMM is the way forward,** not looking for VA in existing LLMs.
- **The PMM world was replaced.** Treating an A as a B there only swapped rows of a lookup table, so nothing had to be rebuilt.
- **Views build on one another** (Jeff's idea): next-to, named sequence, numbered sequence, then number line, grid, and 3D. This round covers only the first step: can a row be rebuilt *as a count*?
- **Four streams:** perception, motor, language, and attention (gaze plus joint attention). Cortical development is set aside for now.
- **Language comes first,** including "next" and "previous", learned through joint attention.
- **VA is signalled two ways:** stated ("this is count; start") or only shown ("one, two" while pointing).
- **Logging:** long runs print a keep-alive line every minute.

The full design is in `PLAN.md`.

## Pilot results

One replicate each, so these are for debugging only. "Rows" practised counting short rows; "events" never counted a row.

| Test | events, 10k steps | rows, 10k | rows, 20k | Guessing |
|---|---|---|---|---|
| Reciting | 100% | 100% | 100% | |
| Neighbours ("next", "previous") | 51% | 42% | 62% | 15-20% |
| Sounds: distance | 99% | 61% | 100% | 20% |
| Sounds: position | 28% | 16% | 24% | 25% |
| Naming a seen object, among names in the scene | 13% | 15% | 15% | 15% |
| Row: position | 0% | 18% | 23% | 25% |
| Row: distance, corrected test | 0.0% | 0.1% | 0.0% | 4% |
| Row: reversal | 0% | 0% | 0.5% | 4% |
| Row: number after a removal | 0% | 28% | 17% | 24% |

Row figures are for the stated signal, from `results/pilot/rescored_*.json`. Other figures are from the original runs.

**Reading:** the caregiver shows where a count starts by looking at an object. A learner that cannot recognise that object cannot know where the count starts, which explains the chance-level position scores. Distance for sounds can be solved from names alone.

## Mistakes found, and what they mean

1. **The first distance test was too easy.** In the 20k run it scored 50%, which looked encouraging. But a solver that does not know which way the count runs scored 93% on it. The test now asks about the same object with the row counted from each end, and that solver gets 23%. The learners get about 0%, as expected if they ignore the direction of the count. **Distance scores inside the pilot logs use the old test.**
2. **The first naming trial was invalid.** A bug repeated one test item 300 times. It was stopped, fixed and restarted. The main runner was checked and does not have this bug.
3. **10,000 steps was too short.** "Next" and "previous" only began to improve after about 5,000 steps of language, after the short runs had moved on.

## After the pilot: repairing the language stage

All of these were flaws in the scenes, not limits of the learner. Logs and scripts are in `results/naming/`.

| Problem | Cause | Repair | Result |
|---|---|---|---|
| Naming at chance | The object vanished before "is" was said | Keep it in view in some cases | 88-92% in the full language stage |
| Recalling a name a moment later, 1-4% | No easier version to build on | Also name objects at once, on sight | 93% in the full language stage (one learner) |
| "Next" stuck near 65% in simple scenes | Following the caregiver gave no feeling of left or right | The learner now feels the direction it moves | 100% in simple scenes with the row walked once |

The first three naming trials (A, B, C) kept the vanishing object and ended at 4-8%.

**Still open when this was written:** "next" with the row seen in two pieces, and "next" in the full language stage. Both were still training.

A first draft of the paper is in `paper/`, with no results.

## Next steps

1. Confirm that "next" and "previous" are learned in the full language stage.
2. End the language stage when naming, "next" and "previous" are learned, not at a fixed step.
3. Rerun the pilot, then commit `PREDICTIONS.md`, then start the main runs on new replicates.
4. Check the 28 unchecked summaries in `related.bib`, and confirm the title of Shrager (1989).

**Worth remembering:** Geerts et al. (2025) report that transformers given neighbouring pairs in context tend to match and copy instead of working out the whole order, unless pretrained on structured tasks. Our learner may meet the same problem.
