# Row-as-count: a first test of View Application in a perceptual-motor learner

## Context

The older work (`20260425_VA_Experiments_Proposal.md`, `VAandLLMs.tex`) looks for VA inside existing LLMs. PMM (`PMM.md`, `pmm.py`) is the better approach: define VA by behaviour, then see whether a small learner acquires it.

PMM's current world does not require VA, though. Every kind is a row of one lookup table, so "treat A as B" is just a row swap. Its tests also leak: in about 30% of demonstration probes the probed action has just been demonstrated, and in about 13% of midway probes the object was never acted on before the cue.

**Decided in discussion**
- Replace unrelated kinds with views that build on one another: next-to, named sequence, numbered sequence, then number line, grid, 3D.
- Streams: perception, motor, language, attention. Attention means the learner's own gaze plus joint attention with the caregiver.
- Relational language ("next", "previous" and similar) comes before counting, learned through joint attention.
- VA is signalled two ways, and the two are compared: stated with "is", or only shown by using the view.
- No cortical development for now: uniform plasticity.

**This round builds only the bottom rung.** Can a learner that knows a row by its neighbours, and knows counting from elsewhere, rebuild the row *as a count*?

## The world

A scene is a row of 5-12 objects (5-8 before 2026-12-30) with new random looks each time, so the row must be learned within the scene.

| Stream | Each time step contains |
|---|---|
| Perception | The look of the one object under the learner's gaze |
| Motor | Own last movement: left, right, jump, stay, point |
| Language | One word at a time, from the vocabulary below, or silence |
| Joint attention | Where the caregiver is looking or pointing, relative to the learner's gaze |

**Vocabulary (about 30 words)**
- Pointing words: "look", "this", "that"
- Applying: "is", "not"
- Whole things: "row", "count"
- Relations: "next", "previous", "next to", "before", "after"
- Sequence: "start", "end", "more"
- Numerals 1-12, plus a few object names assigned afresh in each scene

**How "next" gets its meaning.** The caregiver looks at an object, says "this", shifts gaze one object along and says "next"; "previous" goes back the other way. So "next" depends on which way the caregiver is going, not on left or right, and can only be learned by following their attention. "Next to" has no direction.

**How VA is indicated**

| Signal | What the caregiver does |
|---|---|
| Stated | "this" (gaze sweeps the row) "is count", then "start" (looks at one end) |
| Shown | Points along the row from one end, saying "one", "two", and never names the view |

"Is" is learned in stage 1 through ordinary naming: "this is dax" (one object), "this is row" (gaze sweep). "This is not dax" teaches "not". Both signals are used when counting events, so in `events` every word is familiar and only its application to a row is new. "Is" is general, so later views can use it unchanged.

The row is seen in fragments: short walks broken up by jumps, so it must be assembled rather than read off in order.

**Training signal:** predict the next input in every stream, instead of only action outcomes.

**Gaze control:** in this round, gaze is random "babbling" plus following the caregiver some of the time. Letting the learner choose its own gaze comes next, once the basic result is known.

## Experience

**Stage 1, prior language:** exploring rows with the caregiver, learning names, "is", pointing words and relations. No numerals. This is a small language grounded in the same world, not a pretrained language model, which would bring in unknown experience with counting and rows.

**Stage 2** (stage 1 material continues, mixed in):
1. **Reciting** the count list without objects, including "next" and "previous": "four, next, five"
2. **Counting events** such as claps, including "two more". This is where "count" gets its meaning, away from any row.
3. **Counted rows**, in some conditions only

| Condition | Experience | Question |
|---|---|---|
| `events` | Reciting and events, never a counted row | Does VA arise without being shown? |
| `events-split` | As `events`, but the count list uses *different words* for next and previous | Do shared relational words carry the view across? |
| `rows` | All of the above, counted rows of 5, 6, 8, 9 and 10 objects only (5-6 before 2026-12-30); tested also on 7, 11 and 12 | Does practiced VA extend to longer rows? |
| `scrambled` | As `rows`, but numerals are paired with objects in random order | Control: same words and objects, no usable view |
| `mixed-language` | As `rows`, same total experience, but no prior language stage | Does language need to come first? |
| `no-motor`, `no-joint`, `no-recitation` (was `no-list`) | As `rows`, with one kind of experience scrambled | Which combinations matter? |

`events` against `events-split` is the most informative comparison: the amount of experience is identical, and only the shared words differ.

`events` also fixes the earlier problem with the no-pretend conditions: the cue has a learned meaning, but has never been applied to a row.

## Tests

Score only the first answer, with gaze hidden so the learner cannot step along the row.

| Test | Example | Rules out |
|---|---|---|
| Position | "Start at red": what number is blue? | No effect of the view |
| Distance | What is three after blue? | Knowing only neighbours, or only numerals |
| Reversal | Start at the other end: numbers flip, neighbours do not | Fixed labels; loss of old facts |
| Unasked change | An object is removed: which numbers shift? | Stepping through neighbours only when asked |
| Scope | Two rows, one counted | Simple priming |
| Late view | View given after exploring, versus before | Setting the view once at the start |
| Stated or shown | Every test above, run with each signal | VA that depends on being told, or on a cue word |
| Wording | "This is count", "count" alone, "this is not count" | "Count" as a mere trigger for number-talk |

Passing means beating every shortcut below on **distance, reversal, and unasked change** together.

## Files

- `row_world.py` (new): scenes, experience types, tests, and scripted solvers
- `row_model.py` (new): adapt the `PMM` class in `pmm.py`, with new stream embeddings and one prediction head per stream
- `row_run.py` (new): training, snapshots, results. Reuse the structure of `run()` and `evaluate()` in `pmm.py`. Put condition, world and seed in every filename; `pmm.py` omits the world, so replicates overwrite each other.
- `test_row_world.py` (new): checks on the world and tests
- `PREDICTIONS.md` (new): written and committed before the main runs
- `PMM.md`: add a short section pointing to this design and listing the v0 problems above
- `README.md` (new): what is current and what is background

`pmm.py` and the older documents stay unchanged.

## Steps

1. **Environment.** The default `python3` has no torch, and this is an Intel Mac, so expect to need an older torch (2.2.x) on Python 3.11 or 3.12 in a local, git-ignored environment.
2. **World and scripted solvers, no learning.** In shown-signal tests, never probe an object or number the caregiver has already pointed to or said. Solvers: guess, neighbours only, numerals only, "next" within the row only, copy the last cue, and an ideal observer.
   **Gate:** the ideal observer is near 100% on every test and each shortcut is near chance on the three key tests. If not, fix the tests first.
3. **Pilot.** One world, `events` and `rows`. Check that the ordinary skills (neighbours, "next" and "previous" in both directions, reciting, counting events) are learned, and time a training step.
   **Gate:** if ordinary skills fail, fix the model or world before interpreting any VA result.
4. **Commit predictions**, then use new worlds for the main runs.
5. **Main runs.** First `events`, `events-split`, `rows` and `scrambled`, five worlds each, with every test run at regular snapshots. Then `mixed-language` and the three stream removals.
6. **Report** all runs, including failures, with the spread across worlds.

## Draft predictions

- `rows` passes the key tests on longer rows; `scrambled` does not.
- `events` does worse than `rows`. Above-shortcut performance there would be the strongest result.
- `events` beats `events-split`: shared relational words help the view transfer.
- `rows` beats `mixed-language`: language helps more when it comes first.
- The stated view transfers to rows before the shown one does.
- "This is not count" leaves the row as it was.
- Position appears before distance, and distance before unasked change.
- `no-joint` hurts most, because neither names nor "next" can be tied to objects.

If `rows` fails on longer rows, this learner has memorized counted rows and has not acquired the view. We stop and rethink before climbing the ladder.

## Verification

- `test_row_world.py` passes, including the step 2 gate
- A short end-to-end run of `row_run.py` produces a results file with all tests
- Rerunning the same condition, world and seed gives the same numbers

## Later, not in this round

**Internal-state test** (Jeff agreed 2026-12-30; prompted by the comparison with JEPA). Does hearing "this is count" reorganize how the learner represents the row, before anyone asks about a number?
- Train a simple readout to recover each object's number from the learner's internal state, and compare states before and after the view is given.
- Needs no new training of the learners, only saved ones.
- Controls: the same readout on `scrambled` learners, on rows given no view, and on shuffled numbers, so that a readout that does the work itself is not mistaken for VA.
- After a removal, does the readout shift without a question? This would be an internal version of the unasked-change test.
- Run it after the main behavioural tests, and report it separately from the pass mark.

**Applying the view unprompted** (phase 4 in the paper's figure). Useful, not critical (Jeff, 2026-12-30). A new row, and nobody mentions counting: does the learner begin to treat it as a count?
- **No need to rerun phases 1-3:** every run saves its final learner and optimizer state, with the condition, replicate, step and code version. Each phase 4 attempt branches from those. Phase 3 only tests, so nothing is learned after phase 2.
- **Preferred route, automatic:** withdraw the prompt gradually during training: "this is count", then only "one, two", then only "one", then nothing.
- **Other route, metacognitive:** the learner prompts itself. It already predicts words, so it could come to produce "this is count" and then respond to it.
- **Tests:** look at what it does unasked, since a number question suggests the view. Use rows longer than those practised, and something never counted in training. Include things that should not be counted, so that always counting does not pass.
- **Noticing is not yet applying** (Jeff, 2026-12-30). Noticing an analogy is not making one, and the noticing step may be the same for analogy and VA. So phase 4 adds a test of *noticing*. Evidence for VA still has to come from what follows it: distance, reversal and unasked change together. Score the two separately.

Learner-chosen gaze; "is like" as a contrast to "is"; number line (can a view built by VA be applied as a view?); grid and 3D (does each level get cheaper than in a non-composing control?); cortical development; swapping internal states between views, which is the useful remnant of the older LLM proposal.
