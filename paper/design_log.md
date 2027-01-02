# Design log

What changed in the experiment, why, and whether learners' results prompted it. For the paper's methods and disclosures. Newest last. Add an entry with every change to the world, tests, learner or training.

"Prompted by" is the important column: changes prompted by learners' scores need to be disclosed.

## 2026-12-29

Everything here happened before any main run. Commits: `cd0dbdb` holds the first version and pilot, `6309b53` changes 4-6, `bd50b38` change 7.

| # | Change | Why | Prompted by |
|---|---|---|---|
| 1 | Reversal test uses rows of six or more | In a row of five, only the middle object qualified, and its number does not change | A crash; no learner involved |
| 2 | Distance test asks about the same object with the row counted from **both** ends | A solver that does not know which way the count runs scored 93% on the old test; it gets 23% on the new one | A scripted solver, during the pilot. A pilot learner's 50% on the old test was known by then; it scored about 0% on the new one |
| 3 | Batch size set to 64 and the network's layers rewritten | Speed | Timing |
| 4 | Naming: the object sometimes stays in view, and separate naming scenes were added | Naming was at chance, because the object always vanished before "is" | Pilot learners' naming |
| 5 | Naming: objects are also named at once, on sight | Recalling a name a moment later stayed at 1-4% without an easier version | Trial learners' delayed naming |
| 6 | Following the caregiver along a row is felt as left or right | "Next" stuck near 65% even in simple scenes | Trial learners' "next" |
| 7 | Easy, medium and full row scenes, mixed evenly | "Next" was only 37-55% after 8,000 steps of the full language stage | Trial learners' "next" |

**Side effect of 6:** the *shown* signal ("one, two") now tells the learner which way the count runs; the *stated* signal does not. Shown may now be the easier of the two, which is the reverse of the draft prediction in `PLAN.md`. Say so when predictions are committed.

**Tried and not adopted:** bringing in easy, medium and full scenes in order. It ended about the same as mixing them from the start (two learners each). "Next" and "previous" were 59-64% ordered, 60-72% mixed.

**Finding about a skill test:** the "next" score hid a failure. About a third of its questions concern end objects, which have only one neighbour. On objects with two neighbours, three of four learners chose the side at chance (47-50% correct) and the fourth got 61%. From now on, judge "next" on objects with two neighbours. `row_run.py` does not do this yet.


## Open problems found while writing the methods

1. **Repaired, see 2026-12-30. Scrambled condition:** 15% of its counted-row questions ask for "next" or "previous" in the scrambled order. This teaches a wrong meaning of "next", so the control differs from `rows` in more than the missing view. Suggested repair: ask those questions in the row's true order.
2. **Renamed, see 2026-12-30. No-list condition:** only reciting is scrambled. Numerals are still heard in order when sounds and rows are counted. Either rename it "no recitation" or scramble more.
3. **No pass mark:** the plan says "beating every shortcut" but not by how much, or on how many replicates. Fix this with the predictions.
4. **No mastery level** is set for the ordinary skills.

## 2026-12-30

Still before any main run.

| # | Change | Why | Prompted by |
|---|---|---|---|
| 8 | Scrambled condition: "next" and "previous" follow the true row. The count starts at an end, and only the objects after the first get random numbers | The old version taught a wrong "next" | Writing the methods; no learner involved |
| 9 | `no-list` renamed `no-recitation`; what it does is unchanged | It never removed the count list, only practice in reciting | Writing the methods; no learner involved |

**Consequence of 8:** the first object is now always numbered correctly. If the count began anywhere, nothing would tell the learner which way "next" runs. The count tests never ask about position one. A new check confirms that "next" always follows the row and that the numbers do not.

**Trial: train longer, or show "next" more often?** Two learners each. "Two neighbours" is the fair measure of direction; about 50% means guessing the side.

| Learner | Total steps | "Next"/"previous", all | Two neighbours |
|---|---|---|---|
| Mixed 100, 101 | 10,000 | 60%, 70% | 47%, 61% |
| Same learners, continued | 20,000 | 92%, 91% | 92%, 90% |
| New learners, shown "next" more often | 10,000 | 63%, 81% | 51%, 77% |

- Training longer worked for both learners. Naming and delayed naming also rose to 95-96%.
- The continuation restarted the learning rate at its full value, so "longer" and "learning rate restarted" are not separated. An uninterrupted run is needed to confirm the length.
- Showing "next" more often gave slightly higher scores at 10,000 steps, but two learners are too few to tell. Not adopted.
- Weakest point: with two rows in the scene, objects with two neighbours were at 83% and 78%.

### 2026-12-30, morning: the runner

| # | Change | Why | Prompted by |
|---|---|---|---|
| 10 | The language stage ends when naming, delayed naming, "next to", and "next"/"previous" (two-neighbour objects) all reach 85% on two tests running. **85% is provisional** | The time needed varied between learners | Pilot learners' language skills |
| 11 | Conditions of one replicate share a language stage and branch from the same learner. `no-motor` and `no-joint` have their own, of equal length; `mixed-language` gets the same total experience | Saves time, and conditions start out identical | Planning |
| 12 | The learning rate stays at full value through the language stage, then falls steadily | With no fixed length, there is no end point to fall towards | Planning, and the restart noted above |
| 13 | "Next"/"previous" for two-neighbour objects, and the learning rate, are logged at every test | The overall score hid the failure on direction | Pilot learners' errors |

**Result.** Four learners trained without interruption all reached 85%, after 12,500 (learner 101), 16,000 (102), 24,250 (100) and 25,000 steps (103), under a limit of 30,000. This confirms that length was the problem, not the restarted learning rate. The learners differed mainly in when they stopped guessing the side: two-neighbour scores first passed 60% at 9,500, 11,250, 17,750 and 19,250 steps, and mastery came 3,000 to 6,500 steps later. The slowest learner used 83% of the limit, so the main runs should allow more than 30,000. Because replicates differ twofold in language experience, comparisons between conditions must be made within a replicate. Logs: `results/pilot2/`.

### 2026-12-30, late morning: first pilot pair (learner 101, `events` and `rows`, 12,000 steps)

One learner per condition, so nothing here is a finding. Both recite and count sounds almost perfectly by the end.

- **`events`** (never saw a counted row) is near chance on every row test: position 14%, distance 0% and reversal 2% (both answers of a pair right), unasked change 17%. It does answer mostly with numbers (77% of the weight), so the words "this is count" have some effect, but not the right numbers.
- **`rows`** (practised on rows of 5 or 6): position 69%, reversal 53%, unasked change 32%, distance 4%. On rows of 8: 35%, 19%, 38%, 6%.
- **What the tests did not show.** `row_diagnose.py` (new) asks one question at a time, by row length, including the very questions practised. Position was right on 98% and 96% of rows of 5 and 6, 49% of 7, 33% of 8. Distance was right only 76% of the time on practised questions, and worst for two to four steps, so its failure on longer rows says little yet.
- **A possible flaw in the design.** The seventh object of a row was never called "seven" (0 of 155). Practice stops at six, so no number above six is ever heard of an object in a row, and only two lengths are ever seen. A learner could fail on longer rows for that reason alone. This is not the whole story, since third to sixth objects also suffer in longer rows (31-78% for 7, 15-70% for 8).
- **A gap in the tests.** The main tests mix practised and longer rows (5 to 8). They should report practised lengths separately, or a learner that never mastered the practised skill looks like one that failed to extend it.

**Main runs held**, following the rule agreed beforehand: stop and think if learners that have practised counting rows fail on longer ones. Two trials started meanwhile, both from learner 101: `rows` for 24,000 steps, and `rows` with practice on rows of 3 to 6 (in a separate copy of the code; the world is unchanged).

### 2026-12-30, midday: two trials, and pilot pairs 102 and 103

Percentages are single questions from `row_diagnose.py`, 400 per length. The two trials have one learner each.

| Learner, condition | Position, rows of 5 / 6 / 7 / 8 | Distance, rows of 5 / 6 / 7 / 8 |
|---|---|---|
| 101 `rows`, 12,000 steps | 98 / 96 / 49 / 33 | 81 / 68 / 62 / 51 |
| 101 `rows`, 24,000 steps | 98 / 98 / 49 / 26 | 97 / 94 / 78 / 63 |
| 101 `rows`, practice on 3 to 6, 12,000 steps | 86 / 76 / 40 / 22 | 90 / 83 / 53 / 34 |
| 102 `rows`, 12,000 steps | 94 / 94 / 51 / 31 | 91 / 83 / 68 / 48 |
| 103 `rows`, 12,000 steps | 75 / 70 / 29 / 18 | 72 / 60 / 47 / 38 |
| 102 `events`, 12,000 steps | 17 / 14 / 10 / 10 | 25 / 20 / 18 / 12 |
| 103 `events`, 12,000 steps | 12 / 10 / 7 / 7 | 23 / 15 / 13 / 12 |

- **Training longer** brought distance on practised rows to mastery (practised questions: 72-76% to 95-96%) and raised it on longer rows. Position on longer rows did not improve at all. So undertraining explains some of the distance failure and none of the position failure.
- **Practice on rows of 3 to 6** did not help longer rows. But this learner was also worse on rows of 5 and 6 for position, so at 12,000 steps it had not mastered its practice, and the trial does not settle whether variety helps.
- **The seventh object** was right 0% of the time in rows of 7 in all three learner-101 runs. Objects 3 to 6, whose numbers are practised, are also worse in longer rows even after 24,000 steps (33-82% in rows of 7), so the unheard word is not the whole cause.
- **The pattern of the first pair repeated** in 102 and 103: no transfer in `events`; in `rows`, a drop from practised to longer rows. Learner 103 had not mastered its practice.

**Next trial (started 12:30), in a separate copy; the world is unchanged:** `rows` for 24,000 steps, learners 101 and 102, practising on rows of 5, 6 and 8, never 7. The words "seven" and "eight" are then heard of objects in rows, but a row of seven is still new. If seven is near the level of six and eight, the failure was about going beyond the practised range or about unheard words. If seven stays low, the learner has fitted particular lengths. Main runs still held.

**Last pilot pair, learner 100 (12,000 steps).** Same pattern as the other three. `events` stays low on rows (position 11-15%, distance 6-16% across lengths). `rows` has position 96 / 96 / 56 / 32 and distance 90 / 87 / 73 / 54 for rows of 5 / 6 / 7 / 8; the seventh object of seven was right 2% of the time. All four learners in `rows` therefore drop from practised to longer rows, and none of the four in `events` carries the count over to rows.

### 2026-12-30, afternoon: the held-out length (practice on rows of 5, 6 and 8, never 7; 24,000 steps)

| Learner | Position, rows of 5 / 6 / **7** / 8 | Distance, rows of 5 / 6 / **7** / 8 |
|---|---|---|
| 101 | 98 / 98 / **78** / 97 | 94 / 93 / **86** / 81 |
| 102 | 98 / 98 / **70** / 98 | 96 / 95 / **91** / 92 |

- **Neither of the two outcomes set out beforehand.** Position on the unpractised length is well above what learner 101 managed with practice on 5 and 6 for the same number of steps (49%), but below its neighbours (97-98%). Distance on seven is close to its neighbours. There is no matching 24,000-step run on 5 and 6 for learner 102.
- **Errors on seven** in position are almost all off by one (86 of 87; 121 of 121), and grow along the row: 97% and 94% right at the third object, 37% and 33% at the seventh.
- **Reading.** Practice on both sides of a length carries over to it in part. Much of the earlier failure was therefore about going beyond the practised range or unheard number words (this trial cannot separate those two), but not all of it: the learner still partly depends on having met that length.
- **The unasked change still fails:** 29% and 7% (stated), 35% and 15% (shown), although position and reversal are at 91-94%. The view is not yet shown to be maintained when the row changes, and by our criterion (distance, reversal and unasked change together) neither learner shows VA. Counted practice never includes a removal.

Main runs still held; the practised lengths are for Jeff to decide.

### 2026-12-30, evening: the world after the pilot (approved by Jeff)

| # | Change | Why | Prompted by |
|---|---|---|---|
| 14 | Counting is practised on rows of 5, 6, 8, 9 and 10, instead of 5 and 6. Held out: 7 (in between), 11 and 12 (longer) | Two neighbouring lengths are too narrow a base from which to judge whether the count extends | Pilot learners' results |
| 15 | Rows in the language stage, and series of sounds, now have 5 to 12 members instead of 5 to 8 | A row of 11 must be new only in being counted, not in being a row, and every number must be known from sounds | Follows from 14 |
| 16 | No test about a row asks for a number above ten | In the pilot "seven" was never heard of an object in a row, so an unheard word could explain the failure | Pilot learners' errors |
| 17 | Every count test is scored separately for practised, in-between and longer rows | The pooled scores hid what had been practised | Pilot diagnosis |
| 18 | 24,000 steps after language, instead of 12,000 | Distance on practised rows was not mastered at 12,000 | Pilot trial |

Removal stays out of counted practice, as before: it is the strictest test. Learners must be trained afresh, since the language stage has changed. Outputs go to `runs/pilot3`. Changes 14, 16 and 18 were made after seeing results, so the pilot learners cannot count as evidence for the final claims; the main runs use new replicates and predictions written beforehand.

### 2026-12-30, evening: pilot 3 (practice on 5, 6, 8, 9, 10) and what learners make of a removal

**Language.** 200, 203 and 201 reached mastery at 20,750, 22,500 and 25,750 steps. 202 did not in 50,000: it learned names and neighbours but still guessed the side (two-neighbour objects 52%). Its counting run was stopped early, as it could not be interpreted.

**Counting rows**, 24,000 steps, single questions, percent correct for learners 200 / 201 / 203:

| Row length | Position | Distance |
|---|---|---|
| 5, 6, 8, 9, 10 (practised; lowest and highest) | 97-98 / 94-98 / 95-99 | 81-95 / 74-91 / 78-93 |
| 7 (in between) | 83 / 89 / 90 | 91 / 78 / 85 |
| 11 | 73 / 70 / 77 | 72 / 58 / 69 |
| 12 | 41 / 39 / 45 | 55 / 47 / 47 |

The count carries over well to a length between those practised, and less the further a row goes beyond them. Distance with both answers of a pair right is 70 / 28 / 57 on practised lengths, so that skill is still not mastered.

**Removal.** On practised lengths, objects beyond the one removed kept their old number (87%, 85%, 94% in the runs' own test, view stated; the new number 8%, 9%, 2%). Jeff asked whether the learner sees a gap. It sees neither a gap nor the row closing up: the object is looked at with a "removed" signal and never appears again. `row_removal.py` (new) therefore asks more, on the same learners:

| On practised lengths | New number | Old number |
|---|---|---|
| View, remove, ask (original test) | 0-18 | 71-97 |
| The same, then the gaze crosses the gap in one step | 2-20 | 49-77 |
| Remove first, then give the view | 1-16 | 79-94 |
| View, remove, give the view again | 1-8 | 52-97 |

- Even when the view comes *after* the removal, the removed object is still counted. An ordinary row of the size left scores 84-100% (five objects or more), so the length is not the reason.
- "Next" across the gap, with nothing counted, is right 75-76% for learner 200, 30-48% for 201 and 33-41% for 203. The learners had not properly learned what a removal does to a row.
- On rows of 11 and 12 the new number is given 28-53% of the time, but with nothing removed these learners are right only 36-59% of the time there, so this may be ordinary misnumbering.

**Conclusion.** The removal failures so far say nothing about VA. The learners did not understand removal, and nothing in their experience shows a count changing: a view can carry over only what is known of the schema.

**Decision (Jeff): train from the start with and without removals.** Rows in the language stage will come with and without a removal in balance, and the closing of the gap will be shown. Things that are not in a row will be counted, and in one group something will then be taken away from them; the other group will count the same things with no removal. No learner will ever see a removal from a *counted row*. If only the first group renumbers a row, what it knows of counts has carried over.

### 2026-12-30, evening: training with and without removals (Jeff's design)

| # | Change | Why | Prompted by |
|---|---|---|---|
| 19 | Half of the single rows at difficulty levels 2 and 3 of the language stage lose an object (before: a quarter, at level 3 only). The gaze crosses an inner gap in one step half the time, and the first question is about the gap half the time | Learners must know what a removal does to a row | `row_removal.py` |
| 20 | "Next"/"previous" across a gap that was not crossed in view is a new skill test, and one of those that must reach 85% to end the language stage | Same | Same |
| 21 | New scene: loose objects, not in a row, counted. In half, one is taken away and the later numbers change | A view can carry over only what is known of the schema, and nothing had shown a count changing | Jeff |
| 22 | New condition `rows-still`: as `rows`, but no counted loose object is taken away. The two branch from the same learner | "With and without" removals | Jeff |
| 23 | New count tests: gap crossed in view before the question; removal before the view is given. For practised lengths, removal tests use rows of 6, 9 and 10, so that the row left is also of a practised length | To tell where a failure arises | `row_removal.py` |
| 24 | 36,000 steps after language, instead of 24,000 | Distance was still not mastered in pilot 3 | Pilot 3 |

A removal from a counted row is never seen in training, in any condition; a check enforces this. All 38 checks pass. Pilot 4 runs new learners 300-303, `rows` and `rows-still`, in `runs/pilot4`.

**What to look for, set down before the pilot.** First, `rows` learners must renumber loose objects (`loose-removed`) and cross gaps in uncounted rows; otherwise their result on counted rows cannot be interpreted. Given that, `rows` renumbering a counted row while `rows-still` does not would show that knowledge of the count carried over to the row. If `rows` fails on counted rows despite both skills, the view has not carried it over.

### 2026-12-31, early morning: pilot 4 (learners 300-303, `rows` and `rows-still`, 36,000 steps)

Language took 47,000, 49,000, 21,250 and 35,250 steps, up to the limit of 50,000, now that crossing a gap must be learned too.

Percent correct, 1,000 items each, final test, view stated / shown. Distance and reversal need both answers of a pair.

| | 300 | 301 | 302 | 303 |
|---|---|---|---|---|
| **`rows`**: renumbers loose objects | 100 | 100 | 100 | 100 |
| Position, practised lengths | 99 / 98 | 98 / 98 | 98 / 99 | 98 / 99 |
| Reversal | 98 / 98 | 98 / 97 | 98 / 98 | 96 / 97 |
| Distance | 77 / 84 | 76 / 77 | 79 / 81 | 56 / 59 |
| **Counted row renumbered after a removal** | 18 / 20 | **72 / 69** | 30 / 29 | 26 / 34 |
| ... old number given | 79 / 78 | 20 / 22 | 69 / 69 | 16 / 18 |
| ... removal before the view | 20 / 24 | 72 / 70 | 31 / 46 | 74 / 64 |
| Object *before* the removed one keeps its number | 86 / 86 | 69 / 69 | 90 / 90 | 28 / 35 |
| **`rows-still`**: renumbers loose objects | 7 | 11 | 28 | 1 |
| Counted row renumbered | 2 / 24 | 18 / 45 | 12 / 6 | 6 / 9 |

- **The conditions for interpreting the test now hold:** every `rows` learner renumbers loose objects perfectly and names the neighbour across a gap (88-92%).
- **By the reading set down beforehand, the view did not carry renumbering over to the row in three learners of four.** In 301 it largely did, although no learner has ever seen a counted row change. 301 also alters 31% of the numbers that should stay, so its renumbering is imprecise.
- `rows` is ahead of `rows-still` in all four replicates when the view is stated, and in three of four when it is shown. In 300 and 302 the gain is small.
- On rows of seven, which are never counted in practice, 301 has distance 78 / 78, reversal 97 / 96, unasked change 80 / 75: at or above the provisional pass mark of 75 on all three. This is one learner of four in a pilot, picked out after the fact.
- **Time course.** In 300, renumbering of counted rows rose to 57% at 9,000 steps, while position was still at 72%, and then fell to 18% as position approached 99%. 302 went from 51% (6,000 steps) to 30%, though its early answers were less selective. 301 rose and stayed. A possible reason: counted rows are 31.5% of experience and never change, so practice itself may teach that a row's numbers are fixed.
- **Other limits.** After one row of two is counted, all but one learner expect a number for objects of the *other* row too. "This is *not* count" is treated as "this is count". A view given before the row is seen is hardly used (position 13-26%). None of these were ever practised.
- `rows-still` 301 is odd: the shown signal works but the stated one does not (position 53, reversal 2). Not explained.

**Next trial, reading set down beforehand.** New condition `rows-few`: as `rows`, with seven in nine of the counted-row scenes replaced by sounds, so that counted rows are 7% of experience and loose objects are unchanged. Same four learners, 36,000 steps. If practice with unchanging rows suppresses renumbering, `rows-few` should renumber counted rows more than `rows` at the end, in at least three of the four, with no later fall, while still numbering rows of practised lengths well. If it does not, that explanation is wrong or incomplete. If position itself is poor (below 85%), the trial does not tell.

**Result of `rows-few`** (final test, view stated, practised lengths, percent, learners 300 / 301 / 302 / 303): position 81 / 79 / 85 / 30; counted row renumbered 44 / 48 / 53 / 23, against 18 / 72 / 30 / 26 in `rows`. **By the reading set down beforehand, the trial does not tell.** Position was meant to be 85% or better, and only 302 reached that, narrowly; 303 never learned to number rows. The prediction also fails as stated: renumbering was higher in two of four learners, not three. In those two (300, 302) there was no lasting fall late in training, unlike in `rows`, but in 300 `rows` had renumbered about as often (50-57%) when *its* position score was at 72-81%. So less practice may merely have kept learners at an earlier point on the same path. Whether practice with unchanging rows suppresses renumbering remains open.

### 2026-12-31, morning

| # | Change | Why | Prompted by |
|---|---|---|---|
| 25 | "This is not count" is no longer tested | The learners have heard "not" only in naming ("this is not ..." is answered with another object's name), never cancelling anything, so the test could say nothing about VA. In young children, too, a negative may simply prime the positive | Jeff |
| 26 | "Not" is removed from training too | About one naming question in eight was "this is not ...", answered with another object's name chosen at random. An object was followed by a wrong name, which worked against learning the right one | Jeff |

**Correction to the pilot 4 entry above.** Treating "this is not count" as "this is count" was listed there as a limit of the learners. It is not evidence of one. Likewise, learners never met a question for which not giving a number was right, so expecting numbers for an uncounted second row is reported only as a description.

All learners up to pilot 4 were trained with "not"; the main runs will be the first without it. The word's place in the vocabulary is kept, unused, so that saved learners still load. The traces and the paper's example scene were made again from the current code.

**Inside the pilot 4 `rows` learners** (`row_inside.py`, `row_inside_controls.py`; exploratory, no retraining, 400-500 items per figure).

- **301 (best) renumbers selectively but not cleanly.** On practised lengths, numbers drop by one for 76-77% of objects beyond the removed one, 26% of objects before it, and 1% when nothing is removed. Its errors before the gap are mostly close to it. 300 (worst): 15-17%, 10% and 1%. Every learner is perfect on both sides of the gap for loose objects.
- **The removal is taken into account when the question comes.** With the moment of removal hidden from the question, all four give the old number 98-99% of the time (100% for loose objects). The architecture cannot revise earlier moments, so any updating has to happen at the removal or later. This does not tell which.
- **Much the same attention heads serve loose objects and rows.** In each learner two or three heads are crucial to numbering both (301: 2.4, 3.1, 4.2). Some of them also matter for "next" (301: 2.4, 3.1), so part of this is knowledge of order in general, not of counting. It is what VA would predict, but weak evidence for it.
- **A false lead.** Silencing head 4.2 of learner 300 during the question raised its "renumbering" from 15-17% to 56-60%. But it then also answered one too low 41% of the time when nothing had been removed (1% intact), and its ordinary numbering fell from 99% to 55%. That is damage, not a hidden ability.

### 2026-12-31, midday: the best learner was mostly using a shortcut; spreading added

**Irrelevant changes** (`row_irrelevant.py`, pilot 4 learners, 600 items, practised lengths). How often a number was lowered by one, `rows` learners 300 / 301 / 302 / 303:

| After the count | Lowered by one |
|---|---|
| Nothing | 0 / 1 / 0 / 1 |
| An object never in the row is removed | 12 / 50 / 22 / 22 |
| An object of the row is looked at again | 5 / 43 / 13 / 24 |
| A later object of the row is removed | 16 / 42 / 19 / 20 |
| **An earlier object of the row is removed** (the only case where it should be) | 14 / 62 / 21 / 22 |

So 301, singled out above as closest to VA, was mostly lowering numbers whenever something happened. **This withdraws the reading given for it in the pilot 4 entry.** The first version of this test showed the stranger before the row; scores then fell to about half with nothing happening, so it was discarded.

| # | Change | Why | Prompted by |
|---|---|---|---|
| 27 | Rows have spacing: neighbours are a short or a long step apart. In the language stage a third of the single rows (levels 2 and 3) lose an object, which leaves a long step, and a third are spread or squeezed | After Piaget's conservation tasks: a change that looks big and alters no number. It also shows that a removal leaves a gap | Jeff |
| 28 | Distance is felt as a kind of step, not as empty places to look at | Empty places would lengthen every scene and separate neighbours; "next" is already the slowest skill | Jeff's worry that spacing would make learning harder |
| 29 | Counted loose objects: in three scenes of four one is removed, or things are moved, or one is looked at again, equally often. `rows-still` has only the last two | Contrast between changes that matter and changes that do not. `rows-still` now differs only in never seeing a removal, and not also in never seeing anything happen | `row_irrelevant.py`; Baillargeon (2004) on contrast |
| 30 | New tests on counted rows: spread or squeezed, an object looked at again, a stranger removed | Lowering every number after any event must not pass for renumbering | `row_irrelevant.py` |

Learners saved before this change need the code of commit 19bc5f5 or earlier.

**Pilot 5, set down beforehand.** Learners 400-403, no negatives. Language first, at most 50,000 steps; counting (`rows`, `rows-still`, 36,000 steps) starts only if at least three of the four reach mastery. In a `rows` learner, renumbering counts as real only if numbers are lowered clearly more often after a removal of an earlier object than after any of the three irrelevant changes.

### 2026-12-31, 1 pm: pilot 5 stopped after the language stage

None of learners 400-403 reached mastery within 50,000 steps (about 4 hours), so by the rule set beforehand no counting was trained. Nothing crashed. **Pilot 5 therefore says nothing yet about VA.** Naming and "next to" are at 96-100% in all four.

Means over the last few tests (45,000-49,750 steps), percent; mastery is 85 on every skill, twice running:

| Learner | "Next" inside a row | "Next" across a gap left by a removal, not seen crossed |
|---|---|---|
| 400 | 50 | 80 |
| 401 | 93 | 78 |
| 402 | 93 | 70 |
| 403 | 91 | 80 |

- **401, 402 and 403 lack one skill only**, and it was still rising slowly. When the gap has been seen crossed, they are right 94-96% of the time (900 items). When it has not, 71-84%, and the errors are mostly the neighbour on the wrong side, the removed object, or the object one too far.
- **Spreading is not a direct obstacle for those three.** After the row is spread or squeezed they give the right neighbour 94-97% of the time.
- **400 is stuck elsewhere**: it knows which two objects are the neighbours but not which is next, as with learner 202 in pilot 3. Learner 403 sat at the same 50% until about 35,000 steps and then got past it.
- Pilot 4 learners mastered the same list in 21,250-49,000 steps, two of the four only just inside the limit. Pilot 5 changed several things at once (spacing, spreading, no "not"), with four learners each, so it cannot say what made this slower, or whether it was more than chance.

| # | Change | Why | Prompted by |
|---|---|---|---|
| 31 | Learners 400-403 go on from step 50,000, to at most 80,000. The pass mark (85 on every skill, twice running) and the rule that at least three must pass are unchanged | The limit was a guess, and three of the four lacked one skill that was still improving. **Decided after seeing the results above**, so step limits for the main runs must be fixed beforehand | Results of the language stage |

Continued learners meet new scenes, not a repeat of the first 50,000 steps. The learners as they stood at 50,000 are kept.

### 2026-12-31, afternoon: the target is implicit VA

Jeff: VA as claimed is implicit and ubiquitous, not something triggered by "is". The target is a learner that views a row as a count because the situation calls for it, with nothing announcing the view. Phase 4 was "useful but not critical"; it now becomes the aim, and announced views become scaffolding or a comparison.

**What pilot 5 trains.** Every question with a number in it follows a view, either stated ("this is count") or shown (the caregiver begins to count). Uncounted rows are followed only by "next", "previous", "next to" and naming. So pilot 5 remains a test of announced views.

**What it can still tell us, set down before any counting result is seen.** Explore a row, show which way "next" runs, give no view, and ask "three after dax". The question calls for number but does not say that the row is a count. No learner has met this. The answer is an object, not a number, and the starting object is not the first, so no remembered number can supply it. Compared with the same question after a view:

- About as good without a view: the learner applies number to the row unannounced. Stepping along "next" three times would give the same answer, so this alone does not establish VA.
- Much worse without a view: what was learned depends on the announcement.

### 2026-12-31, 4 pm: two of four pass the language stage; counting goes ahead with two

Learner 403 passed at 56,250 steps and 400 at 74,000. 400 sat at 50% on "next" inside a row until about 70,000 steps and then rose to 90% within about 5,000. 401 and 402 did not pass by 80,000: over their last tests they average 83% across an unseen gap (95-97% inside a row), reaching 85 now and then but never twice running. They are therefore little behind 403 (84-87% when it passed), and the difference between passing and not is partly chance in a 300-item test.

| # | Change | Why | Prompted by |
|---|---|---|---|
| 32 | Counting starts with the two learners that passed, though the rule set beforehand asked for three. The pass mark stays; 401 and 402 are kept as they are | A pilot with two learners can still show whether renumbering is selective. **Decided after seeing the results.** It cannot support any claim about how common that is | Results; Jeff's standing instruction to carry on |
| 33 | `row_unannounced.py`: the test without a view that was set down this afternoon, with and without a view on otherwise equal scenes | Implicit VA is the target | Jeff |

Before any counting, 403 ignores the number in "three after dax" and answers with some object of the row, usually a neighbour when asked for two (0-1% right).

### 2026-12-31, late afternoon: what VA builds, and how a model becomes a view (discussion with Jeff; nothing tested)

- **Starting picture (Jeff):** the vector from male to female, added to king, gives something near queen: almost a VA. VA would then be vector addition with a complex abstraction. Refinement: the added vector may only bring the abstraction to bear; giving each object its own place needs more than one fixed vector.
- **What makes VA more than that (Jeff):** queen already exists. What VA yields is not a point already in the conceptual space. It is new and exists only dynamically.
- **The more interesting question (Jeff):** such models can be reified, but how does a model become a *view*, something other things can be seen through?
- **Ideas to test later.** (1) Take the average difference in internal state between rows with and without a view, add it to an unannounced row, and see whether numbers *and* renumbering follow. `rows-still` should give numbers only. (2) Look early, in the first few uses of a view, since with practice the result may simply be stored. (3) Same amount of practice on varied or on repeated cases: varied should give a view, repeated a stored fact. (4) Once rows have been counted, does row-as-count carry something spatial to things that have no space, such as sounds? Compare learners that never counted a row.

### 2026-12-31, 5 pm: coherence (Jeff's strong claim), first look with pilot 4 learners

**The claim.** VA never creates an incoherent new model. The model can be wrong, but not incoherent, because the views are themselves coherent (Shrager 1987 says so of IE, given properly written views). Jeff's example of incoherence: counting up but ending on the same number. Two qualifications, also Jeff's: incoherence is to be expected while the *views* are still being learned; and a view that always ends on the same number twice would be odd, perhaps useless, but coherent.

**Why it matters.** If VA is everywhere, success shows little. But learning piece by piece and applying a view differ in their *mistakes*: unrelated errors in the one case, errors that form one wrong model in the other.

**Measures.** `row_coherence.py` asks the number of every object in the same row, each as if it were the only question, and sees whether the answers form one count. `row_together.py` does not assume our kind of count: it asks only whether the answers for one row hang together. Both compare with answers exchanged between like rows.

**Pilot 4 `rows` learners** (200 rows per figure; learners 300 / 301 / 302 / 303):

| Percent of rows whose numbers do not form one count | Observed | If errors were unrelated |
|---|---|---|
| Loose objects, every length, with or without a removal | 0 / 0 / 0 / 0 | 0 |
| Rows, practised lengths | 12 / 9 / 10 / 11 | 13 / 11 / 11 / 12 |
| Rows of 7, never counted in training | 78 / 88 / 8 / 88 | 82 / 89 / 8 / 88 |
| Rows, practised lengths, after a removal | 50 / 82 / 56 / 100 | 63 / 88 / 73 / 98 |

- Counting is fully coherent where it was learned, including lengths of 7 and removals. So these learners do have the count, and the failure is in bringing it to rows.
- On rows of 7, three of four give things like 1 2 3 4 5 6 6, or 1 2 3 4 5 6 8. It is not an odd but steady view either: the pattern varies from row to row, and the answers hardly hang together (identical whole pattern 21 / 33 / 78 / 26%, against 21 / 32 / 76 / 26% if unrelated).
- After a removal, old and new numbers are mixed within a row (1 2 3 4 6 7 7 8). Here the answers do hang together somewhat (20 / 6 / 20 / 1%, against 9 / 3 / 11 / 0%).
- **Reading:** by this criterion the pilot 4 learners did not see rows through the count they already had. They learned numbers for rows piece by piece. Learner 302 may be an exception on rows of 7, but not after a removal.
- Limit: loose objects are seen one by one in order, rows in fragments, so rows are harder to take in. That does not explain why 7 fails while 6 and 8 succeed.

**For pilot 5, set down before its counting results are seen.** The same two measures, unchanged. If a view is being applied, rows that are wrong should be wrong as a whole (the old count kept throughout, or one shifted count), clearly more often than if errors were unrelated. **For later runs:** save learners at intervals, since the developmental prediction is that numbers for a new kind of thing are coherent from early on if they come from a view already learned, and become so only late if learned piece by piece.

### 2026-12-31, 7 pm: pilot 5 counting results (learners 400 and 403 only)

Percent, final test (1,000 items), view stated, practised lengths unless noted:

| | `rows` 400 | `rows` 403 | `rows-still` 400 | `rows-still` 403 |
|---|---|---|---|---|
| Position / distance / reversal | 100 / 89 / 99 | 99 / 88 / 99 | 100 / 91 / 99 | 99 / 89 / 98 |
| Position, rows of 7 / longer | 88 / 67 | 94 / 81 | 91 / 76 | 97 / 82 |
| Loose objects renumbered after a removal | 100 | 100 | 9 | 3 |
| **Rows renumbered after a removal** | **16** | **29** | 2 | 11 |
| One less after: spread / seen again / stranger removed | 0 / 1 / 7 | 2 / 2 / 14 | 1 / 0 / 5 | 1 / 2 / 7 |
| Whole row right / old count / mixed after a removal (mixed if errors unrelated) | 4 / 47 / 48 (59) | 8 / 42 / 50 (60) | 0 / 74 / 26 (37) | 0 / 30 / 69 (77) |
| Rows of 7, nothing happening: mixed (if unrelated) | 66 (66) | 24 (24) | 41 (42) | 14 (15) |

- **The pass mark is not met.** Distance and reversal pass, and numbers mostly hold after irrelevant changes. Renumbering is far below 75%.
- **The general "something happened" shortcut is gone** for spreading and looking again. What remains is a weaker tendency to subtract one after any removal. Renumbering is above all three irrelevant changes, but in `row_irrelevant.py` only slightly above the removal of a *later* object (13 against 8; 23 against 19), while `row_inside.py` shows a wider gap (25 against 5; 30 against 8). The tests differ in which objects they ask about; not resolved.
- **Something carries over from loose objects, but little:** `rows` exceeds `rows-still` by 14 and 18 points.
- **Coherence, as set down beforehand:** not clearly met. Counting loose objects is fully coherent. On rows of 7 errors are as scattered as if unrelated. After a removal there is some tendency to keep the whole old count, 10-11 points fewer mixed rows than if unrelated.
- **Number without a view** (`row_unannounced.py`): the planned comparison is not usable, because showing "next" first lowered the scores even when a view followed (from 93-98% to 37-79%). With neither direction nor view, learners still go the asked number of steps, though they cannot know which way: for "two after" they are right 57-58% and exactly the wrong way 27-31% of the time (`rows`). So the announcement is not what makes them use number on a row. Having practised number on rows is enough to explain it; it is not evidence of VA.

Nothing further is to be trained until discussed with Jeff.

### 2027-01-01, afternoon: the hand as the view, and what applying it means (discussion with Jeff; no design settled)

- **The hand (Jeff).** Begin with children's massive practice at counting the fingers of one hand. That is the view: a small set of items next to one another, having names.
- **No reaching (Jeff).** The learner does not choose or call up the view. It is etched into the network, so that everything is colored by it at least a little, depending on how closely the present ground fits the view's own ground. That ground is something quasi-perceptual which rings through the network according to the context. This is what the question about transistors was after: something seen activates the etched view.
- **Not a passage (Jeff).** Things do not pass *through* the view; they get colored by it. The paper said otherwise and is corrected.
- **Possible signs (Claude's suggestions).** A slight expectation of number words, in order, when nothing calls for them; more of it the more hand-like the situation; interference when things side by side are named in conflict with the hand.
- **Open.** What the fit is a fit of, in a world where looks are random and objects are seen one at a time.

### 2027-01-01, afternoon: away from "is"; growing the network (discussion with Jeff)

- **Mush is fine (Jeff).** Much of everyday cognition is mush; parents, teachers and coaches guide the de-mushing. So jumbled numbers in pilots 4 and 5 are not by themselves evidence against VA, and the readings above that treat them so are too strong. Each view is coherent in itself; several at once may not be.
- **"Is" is part of the trouble (Jeff).** It is all or nothing, declared from outside, and sounds like identity. The yes-or-no tests with a pass mark have the same fault.
- **Growing (Jeff).** Learn finger counting, then *add network* for more complex things. The additions are new bells, or metal for them, and the world is now met in the context of the etched counting view. Related: Johnson and Shrager's wave, Elman.
- Draft plan for discussion: `HAND_PLAN.md`. No training until agreed.

### 2027-01-01, afternoon: does the hand ring? First exploration (`hand_world.py`, `results/hand1`)

Jeff: these are exploratory experiments; structures and tests need not be fixed beforehand. Jeff on wiring: added network should be partly beside and partly on top of the hand network, with attention and a larger input space; several structures to be tried; things are colored by the view, not seen through it. Claude's suggestion for telling the two apart: mute the hand, and see whether the learner goes blind or only loses the color.

Nothing was added to the network yet. Small networks (2 layers, 64 units, 3,000 steps, about 3 minutes) were raised on a hand and on other things, never on a line of other things. Then they stepped along seven blocks with only the first named ("one"). Weight on the right number among one to five, at blocks 1-5 (chance 20), and weight on any number word at blocks 2-5; means of three learners (shuffled dressed: two):

| Raised on | Right number, blocks 1-5 | Any number, line | Any number, heap |
|---|---|---|---|
| Hand, look varies, each finger has a look of its own | 55 46 30 28 23 | 47-53 | 0 |
| The same, never varying | 21 11 26 23 21 | 7-9 | 0 |
| The first, names shuffled in each scene | 21 23 20 24 25 | 75-76 | 0 |
| All fingers look alike | 54 77 50 50 37 | 61-67 | 0 |
| **Every finger looks different each time** | **59 100 98 92 63** | 66-79 | 0 |
| The same, names shuffled | 20 24 25 25 25 | 73-77 | 0 |

- The coloring follows the fit (line against heap), grows with variety, and carries the order of the names when looks cannot tell one finger from another. If each finger has its own look, the names are tied to looks and the order hardly comes across.
- Silent throughout, it is faint: at most 22 percent on any number, at the second block, and then fading.
- Beyond five, the dressed learners expect mostly four, as after turning back on a hand, though they are still going the same way.
- Limits. Lines were met only with hands, so stepping along is itself a strong sign of a hand; and a learner that had to ignore looks will ignore those of blocks. This is transfer to new looks, a first step and no more. Going back along the blocks is poor (60, 39), but so it is on the hand itself (48, 38): the hand was not fully learned. "Blocks felt" is no test for the first and third kinds, which had felt hands that are the same thing.

### 2027-01-01, afternoon: other lines in the world (`results/hand2`)

Fingers look different each time ('dressed'). Three scenes in ten are now lines of other things, gone along just like a hand, never with numbers: one sort ('fence') or eight sorts ('lines'). 6,000 steps, three learners each (shuffled: two). Weight on any number word at the second thing:

| Raised on | Hand | Half hand-like | Blocks (new) | A known, uncounted line | Heap of blocks |
|---|---|---|---|---|---|
| Hand only, silent | 24 | 26 | 24 | (new to them) 28 | 0 |
| Hand and eight sorts of lines, silent | 23 | 15 | 6 | 3 | 0 |
| The same, after "one" at the first | 79 | 79 | 80 | 74 | 62 |

- **In silence the coloring is graded by likeness to the hand, but only in learners that knew other lines.** For those that knew only hands, every line was a hand.
- **The order still comes across.** After "one", the right number for blocks 2-5 gets 100 99 97 78 of the weight among one to five (shuffled names: 26 25 23 27). At the sixth, "four" gets 95. In silence 69 72 50 17, of a faint total.
- **"One" drowns the fit.** It makes numbers expected even along lines known never to be counted, and in heaps, which is new: learners raised on hands only expected 1 there. In heaps the order is lost after the second thing.
- Limit: "one" was only ever heard of fingers, so it is itself a strong sign of a hand.

### 2027-01-01, afternoon: network grown around the hand (`hand_grow.py`, `results/grow1`)

The hand network (kind 'lines') is fixed and a new network of the same size is added, in five wirings. It learns to name five blocks in a line; a parent gives the name only when the learner is wrong. Corrections needed until 95 percent right (means; three learners, shuffled two; * one learner never got there and is left out):

| Wiring | one two three four five | three one four five two | five new words | one to five, *shuffled* hand |
|---|---|---|---|---|
| deaf | 4,002 | 3,573* | 3,633 | |
| listen (attention to world and hand) | 3,176 | 2,735 | 3,718 | 3,869* |
| tint (hand added in) | 1,209 | 1,522 | 1,778 | 3,096 |
| on top (hand only) | 649 | 1,382 | 1,365 | 2,214 |
| listen, and the hand speaks | 351 | 3,096 | 2,520 | 2,006 |

- **A range (Jeff: this may be part of the result).** The more directly the hand is heard, the less help the hand's own names need: 4,002 down to 351. Little of this is seen with the shuffled hand.
- **The cost** of names that fight the hand shows only when the hand itself speaks: 3,096 against 2,520 for new words. For tint and on top, hearing the hand helps with any fixed order, which is knowledge of place and not of the names.
- **Nothing came along untaught.** Helped at the first three blocks only, every wiring ended at 0 on the fourth and fifth. Where the hand speaks, the fourth was right 48 percent of the time before any help, and teaching one to three *wiped that out*. Likewise turning back mostly fails: the new part learns what to say at which moment, not at which place.
- **Muting.** Naming sorts of things, which has nothing to do with the hand, falls from 98-99 to 79-87 (listen), 29-47 (tint), 8-80 (listen, hand speaks) and 0-2 (on top). So 'listen' is colored rather than seeing through, and is helped least; 'on top' is blind. A network that has never met silence from the hand may also just be thrown by it, so the middle figures are hard to read.

### 2027-01-01, early evening: numseq and synchrony (`numseq.py`, `results/numseq1`)

**Jeff's proposal.** The sound sequence and the sequence of attention are bound together by the parent leading the child through finger counting, and their synchrony is what etches the view: *numseq*. So the view is the coupling, not the hand.

**Test.** All learners hear "one two three four five" in order, equally often, and are led along fingers in order, equally often. What differs is whether the words come in step with attention, on their own clock in the same scene, or apart. Then a parent leads them along things never counted, counts to three, and falls silent. Attention rests at the third thing for seven moments and is then led on. Weight on any number word, blocks in a line, means of three learners:

| Raised with words | While attention rests | When it arrives at the fourth | Share of that on "four" |
|---|---|---|---|
| in step | 0 0 0 0 | 67 (85, 28, 88) | 100 |
| on their own clock | 40 50 49 1 | 0 | (52) |
| apart | 6 3 1 0 | 0 | (36) |

- **Synchrony makes the difference.** The in-step learners wait and then say "four" when attention moves. The out-of-step learners go by the clock: "four" is due a few moments after "three", wherever attention is, and is then given up. Learners raised apart hardly expect numbers where there is anything to attend to.
- **It carries to heaps** (66 on arrival at the fourth), which the hand as a view did not in silence. It is tied to attention moving on, not to lines.
- **The count does not go on by itself.** At the fifth, with the fourth unspoken, number words fall to 14 for blocks. The parent's silence was met in training as the end of counting.
- Limits: three learners each, one of the three much weaker than the others. Some carrying over to new looks is expected, as looks were useless in training; what is new is that what carries over depends on synchrony alone.

**Aloud** (`numseq_aloud.py`, the same learners). The parent counts to three, then only leads; the learner now says what it most expects and hears itself. Seven blocks:

- **In step:** two of three learners go 1 2 3 4 5 **5 5**, one word as attention reaches each thing, on 100 percent of rows, and the same after the parent says only "one". The third does so on 14 percent and is otherwise silent after the parent stops. In heaps: 77, 60 and 98 percent.
- **Out of step:** typically 1 2 *3 4* 5 - -, with "four" said while attention still rests on the third. The words run ahead of the things.
- **Apart:** nothing after the parent stops.
- With nothing said by the parent, in-step learners count hands by themselves (90-96 percent start) but blocks only 8-10 percent of the time.
- 1 2 3 4 5 5 5 is the very example Jeff gave on 2026-12-31 of a count that would be odd, perhaps useless, and yet coherent if it is the learner's view. Here it is steady over every row, unlike the scattered repeats of pilot 4. These learners have never heard "six".

### 2027-01-01, evening: a stack of views (discussion with Jeff)

- **Order (Jeff).** The sound of the counting sequence comes first, from a different training: counting songs. That then maps to attention going along a sequence of objects. So there is a stack of views.
- **Coloring, not coupling (Jeff),** of how one view bears on the next. Attending to things, when led along them while the song plays, takes on the color of the song; practised enough, that is numseq, which colors what comes next. On this reading synchrony is how the color gets in.
- **Tentative title (Jeff):** "A Model of the Development of the Enumerable View: Coupling Singing and Counting to Learn and Apply Deep Abstraction"; then "Guided Singing and Counting ...".
- **Stance of the paper (Jeff).** View Application is taken as a fact; the paper's question is only how it develops. The introduction says that the case for VA was made in the earlier papers and is not argued again.

### 2027-01-01, evening: songs mixed in with the fingers (`results/numseq2`): the song does not reach the things

Four learners each, in step and out of step, also hear the count to ten and do re mi fa so la ti as songs, sung alone with nothing attended to. Fingers are still counted only to five, and do re mi is never met with things. Songs and fingers are mixed throughout. Tested aloud, parent saying the first three words in step:

- **No learner ever says "six" on the sixth of ten things** (0 percent, all eight). In-step learners go to five as before (right at four and five on blocks: 50, 78, 6 and 54 percent) and then repeat "five", fall silent, or use ordinary names.
- **No learner goes on from "do re mi"** (0 percent, all eight). Most go on with ordinary names, as they have learned that things may have any name.
- So the songs and the fingers are kept apart. What was etched is the count to five on things, not "any song, one word to each thing".
- Possible reasons: the song should come first (running: `numseq_order.py`); only one song was ever led along things, so nothing says that others could be.

- **Priming (Jeff).** Priming primes a view: a bug found in a hotel room on vacation, and one found while giving a talk at the CIA. Now in the paper.
- **Coherence again (Jeff).** VA is fundamental and ubiquitous, but what it gives is not just mush: the results cohere, based on the abstraction. Now stated in the introduction. For the experiments: priming one right word is not enough; what matters is whether the consequences come together as a set.
- **What priming is (Jeff).** To say that something primes the microphone or the insect meaning is to say that the spying or the insect abstraction colors one's understanding of the *setting*. So the example is VA, and not merely the selection of a stored word meaning as the paper first had it. Corrected.

### 2027-01-01, evening: songs first? And does one word color the setting?

**Order** (`numseq_order.py`, `results/order1`; three learners each, equal numbers of songs and finger countings). Ten things, parent says "one two three" in step, then only leads. Final percent right on blocks at the fourth and fifth / at the sixth:

| | Learner 1 | 2 | 3 |
|---|---|---|---|
| Songs first | 42 / 0 | 28 / 0 | 60 / 0 |
| Together | 38 / 0 | 48 / 0 | 60 / 0 |
| Fingers first | 18 / 0 | 57 / **28** | 100 / 2 (heap 92 / **28**) |

- Songs first did not help. The only learners ever to say "six" of a sixth thing met the *fingers* first and the songs afterwards: two of three, at best 45 percent, and never "seven". This is the opposite of what was proposed, in three learners, and may be peculiar to the model.
- Do re mi never carried over, in any order. Scores jump about a great deal from test to test.

**The setting** (`numseq_setting.py`). The learner also predicts what it will *see*. If the parent says "one" at the first block, the next look it expects leans 25-31 percent of the way towards skin; after an ordinary name, or nothing, 0. All three in-step learners; the two out-of-step learners tried do the same (25, 27), the one raised apart does not (3). So one word colors what is expected beyond words, and this needs the words and the hand to have been met together, but not in step.

**Next, running:** `numseq_many.py`: one, four or eleven of twelve songs led along fingers; does the twelfth come across?

### 2027-01-01, evening: many songs (`numseq_many.py`, `results/many1`)

Twelve songs of seven words known by singing; 1, 4 or 11 of them also led along fingers, in step, first five words only. Parent starts a song on seven blocks and then only leads. Percent right and in step at things 4 5 6 7, averaged over the songs of each sort (retested at the end with the saved learners; 160 rows each):

| Songs led | Led songs | Songs never met with things |
|---|---|---|
| 1 (two learners) | 82 82 0 0; 100 100 0 0 | 0 0 0 0; 0 0 0 0 |
| 4 (two learners) | 100 100 0 0; 90 90 0 0 | 4 12 0 0; 2 0 0 0 |
| 11 (three learners) | 85 85 **39 13**; 80 80 1 1; 82 82 **29 8** | 7 4 0 0; 1 0 0 0; **48** 0 0 0 (heap **79** 2 2 0) |

- With eleven songs, two of three learners carry led songs on past the fifth thing, with words they only ever sang. With one or four songs none does.
- One learner gives the next word of a never-led song, in step, in about half of the lines and four fifths of the heaps, but only that one word. This is the first sign that the view is coming loose from particular songs. With eleven led there is only one such song to test, so it is a thin sign.
- Running next: sixty songs, ten or fifty led.

### 2027-01-01, 6 pm: sixty songs (`results/many2`, `numseq_tint.py`)

Sixty songs known by singing (all learners sing every one of them without a mistake, tested on twenty), ten or fifty also led along fingers for their first five words. Four learners each, 9,000 steps. The parent says three words of a song along blocks and then only leads.

| Learner | Led songs: right in step at the 6th thing | Never-led songs: says the right 4th word in step | Never-led: strongest word *under the silence*, as attention arrives, is the right one |
|---|---|---|---|
| 10 led: 1 2 3 4 | 0 0 0 0 | 0 0 0 0 | 10 0 10 5 |
| 50 led: 1 2 3 4 | 40 8 36 8 | 2 18 9 0 | **56 54 63 55** |

(First two columns: last test in training, eight songs of each sort. Third: ten songs, 300 rows. There are 43 words, so guessing would give about 2.)

- **Variety decides how far the view reaches,** with every learner raised on fifty above every learner raised on ten, on the sixth thing and under the silence.
- With a song that has never met a thing, learners mostly stay silent (76-86 percent). But as attention moves on, the word they most nearly say is the right one more than half the time. While attention rests, it is so in 3-24 percent, and any word at all is hardly expected (0-2). So the never-led song is colored by the view: faintly, in the right order, and in step.
- **Overlap between songs** (`numseq_overlap.py`). Songs draw on the same 43 or so words, so with fifty led, six of the ten held-back songs have a third-fourth pair that occurs in some led song, and this inflates the table. Under the silence, only songs whose pair occurs in *no* led song: 50 30 70 74 with fifty led (only four such songs), 10 13 9 4 with ten led (45 songs). With eleven led of twelve, 100 95 90 (one song). So the difference stands, on few songs.
- Saying a led song's sixth word at the sixth thing, only where the fifth-sixth pair was never met on fingers: 18 5 17 4 with fifty led (35 songs), 30 7 30 with eleven led (11 songs), 0 0 0 0 with ten led (8 songs, plus 2 whose sixth word was never on fingers). Where the pair was met on fingers in another song: 51 16 43 8. So part of the 40 8 36 8 above was such overlap, and the rest is weak.
- In nearly every case the word itself had been met on some finger, in some song. Whether a word never met on a thing would carry over is untested with many songs ("six" did not, with one).
- Running next: ninety songs, ten or fifty led, new learners, so that there are many more held-back songs with new pairs.

### 2027-01-01, evening: ninety songs, eight new learners (`results/many3`)

Same training, 9,000 steps, with as many led scenes whether ten or fifty songs are led. Blocks; songs or pairs met on fingers elsewhere left out.

| | Ten led (learners 5-8) | Fifty led (learners 5-8) |
|---|---|---|
| Never-led song: strongest word under the silence, arriving at the 4th thing, is right | 16 6 7 5 (69 songs) | **36 39 42 20** (23 songs) |
| The same song: right word said aloud in step (last test, eight songs, overlap not removed) | 0 0 0 0 | 0 2 2 9 |
| Led song: sixth word said aloud at the sixth thing | 0 0 0 0 (8 songs) | 3 8 7 0 (35 songs) |

- **The difference holds**, with every fifty-led learner above every ten-led one, but it is smaller than with sixty songs (mean 34 against 56, the latter on four songs). Mean for ten led: 9.
- It is a coloring and not yet an ability: almost nothing is said aloud, and led songs hardly go on past the fifth thing.
- Four held-back songs in the ten-led runs have a fourth word never met on any finger: 0 0 4 0. Too few to say much, but there is no sign of carrying over to words that have never been met with things.

### 2027-01-01, evening: how many things varies too (`results/many4`)

Fifty of ninety songs led, as before, but along two to five or two to seven things instead of always five. Same replicate numbers as the always-five learners of `many3`. Songs with a pair of words met elsewhere left out.

| | Always five | Two to five | Two to seven |
|---|---|---|---|
| Never-led song: strongest word under the silence is right, 4th thing (23 songs) | 36 39 42 20 | **42 58 63 46** | **59 77 75 56** |
| Never-led song: said aloud in step, 4th thing (mean of last six tests, overlap not removed) | 2 7 10 10 | 2 4 16 2 | 10 11 34 2 |
| Led song: said aloud at the 6th thing (35 songs) | 3 8 7 0 | 3 19 23 3 | 63 36 88 4 (practised) |

- Varying the number deepens the coloring of unmet songs: mean 34, 52, 67. Those led along two to five things heard *fewer* words on fingers than the always-five learners, so this is not more practice. Two to seven is also longer, so there variety and length are mixed.
- The wall at five: two of four learners get past it somewhat better, two do not. Not settled.
- Aloud there is still little. Where learners fail they are mostly silent, and the two-to-seven learners who say the fourth word go on to the seventh (64 64 64 59). The question is whether they speak at all, more than what they would say.
- Possible reason, from the training and not from the view: in three led scenes of ten the parent falls silent partway and stays silent. That teaches silence. Running next: the same without it (`--full`).

### 2027-01-01, evening: the parent never falls silent partway (`results/many5`, `numseq_speaks.py`)

As `many4`, except that the parent always says a word for every finger. Never-led songs on blocks, parent says three words and then only leads; only the 23 songs whose third-fourth pair is in no led song, 460 rows per learner. What the learner says at the fourth block:

| | Right, in step | Another word of the songs | Nothing |
|---|---|---|---|
| Two to five things, parent sometimes stops | 2 8 12 7 | 7 1 2 4 | 91 90 86 89 |
| **Two to five, never stops** | **25 26 39 20** | 75 74 60 80 | 0 |
| Two to seven, parent sometimes stops | 10 4 23 0 | 1 0 3 2 | 89 96 74 98 |
| **Two to seven, never stops** | **46 55 67 29** | 54 45 33 70 | 0 |

- **The silence was taught.** Without it, learners say the next word of a song that has never met a thing, aloud and in step. There are about 43 song words, so guessing would give about 2.
- **Right or wrong, it has the form of the view.** At the fourth to seventh blocks learners say exactly one word, on arrival, in 88-100 percent of cases, for songs never met with things. This includes the sixth and seventh blocks for learners never led past five.
- **The mistakes come from other songs.** Of wrong fourth words, 57-78 percent are words that follow the third word in some *led* song (about 16 would be expected by chance, a rough figure). The learner slips from the unmet song into a led one.
- The wall at five is lower: led songs' sixth word, pair not met elsewhere, 12 25 38 29 for learners led along two to five.
- The strongest word is right *less* often than when the parent sometimes stops (26 28 40 22 against 42 58 63 46; 49 54 70 28 against 59 77 75 56). Not understood.
- Limits: all of this is on blocks; in heaps never-led songs do much worse. Songs fade after the fourth thing. Controls running (`many6`): ten songs led, and always five things, parent never stopping.

### 2027-01-01, evening: controls, parent never falling silent (`results/many6`)

Never-led songs, fourth block, right word said in step, on the same 23 songs for everyone (learners 5-8):

| Led | Right, in step | Mean |
|---|---|---|
| Fifty songs, two to seven things | 46 55 67 29 | 49 |
| Fifty songs, two to five things | 25 26 39 20 | 28 |
| Fifty songs, always five things | 23 24 29 15 | 23 |
| **Ten songs, two to seven things** | **7 8 2 2** | **5** |

- **Variety of songs is what matters**: every learner led through fifty is above every one led through ten, now in words said aloud. The ten-song learners had as much leading, and say their led songs perfectly.
- **Variety in the number of things matters little in itself**: two to five is above always five in all four pairs of learners, but by 2 to 10 points. The larger gain with two to seven may be length, or more of each song being led. The earlier explanation of the wall at five (that five never varied) is not supported.
- **The form does not need variety.** Exactly one word, on arrival, in 88-100 percent of cases in all groups, also with ten songs, and at the sixth and seventh blocks with always five. So being led gives the form, and variety decides whether a new song can fill it.
- Not checked: how far the form comes from led scenes with ordinary names, where things are also named in turn.

### 2027-01-01, evening: where does the form come from? (`results/many7`, `numseq_form.py`)

In half of the ordinary scenes things are named in turn, in step, up to seven of them, so "one word per thing" might have come from naming. Here those names come at any moments instead (`--loose`), and only songs led along fingers are in step. Fifty of ninety songs led, parent never falling silent, learners 5-8, the same 23 never-led songs on blocks:

| | Right at the 4th, in step | with names in step (before) | Exactly one word, on arrival, at 4 5 6 7 (range over learners) |
|---|---|---|---|
| Two to seven fingers | 48 44 40 48 | 46 55 67 29 | 98-100, 96-100, 95-100, 90-100 |
| Always five fingers | 13 28 24 12 | 23 24 29 15 | 95-100, 94-100, 90-100, 72-100 |

- **The form survives**: it comes from being led along the fingers, not from naming. Learners led along five fingers only, with no other in-step experience, still give one word to the sixth and seventh blocks.
- Wrong words again mostly follow the third word in some led song (59-82 percent).
- Limits: in the test the parent's first three words are in step on the blocks, so the form is shown before it is continued. In heaps never-led songs mostly fail (right at the 4th in the last test: 0 50 6 1, and 4 or less for most always-five learners).

### 2027-01-01, 7 pm: corrections to chance levels, and what has been modelled before

- **Corrections** (`numseq_chance.py`). The songs are built from 27 words, not 43 as written above. Guessing the next word is therefore right about 4 percent of the time, not 2. With fifty songs led, a wrong word picked at random follows the third word in some led song 35 percent of the time, not 16 (9 with ten led). The observed 57-82 percent (29-37 with ten led) is above that, but less strikingly. The ten-song learners (7 8 2 2) are at chance on unmet songs.
- All the learners of `many5`, `many6` and `many7` sing the 23 test songs without a mistake when nothing is led.
- **Modelled before.** Learning to count with pointing, often with recitation learned first: Rucinski; Pecyna and Cangelosi; Pecyna et al. 2020 (recites to ten and points before counting); De La Cruz et al. 2014 (number words in sequence with finger configurations); Fang et al. 2018; Sabathiel et al. 2020 (several counting tasks from a teacher's demonstrations; learning to touch or to recite first helps). Chang and Bisk 2025: transformers that recite a longer list perfectly still count poorly beyond the sizes met; the same as our "six". All train counting itself, with one list.
- **Variety.** Gomez 2002: infants and adults pick up what stays the same only when what lies between varies most. Raventos et al. 2023: transformers solve new tasks in context only above a threshold of task diversity. So our effect of variety has precedents in both infants and networks. Not found: a model in which the *list* varies, or in which one learned way of attending spreads to sequences never met with things. The search was short, mostly of abstracts.
- **Code for Sabathiel et al. 2020 (Jeff asked).** Not found: no link in the paper, nothing under the title or author on GitHub. Found on the way: Dulberg, Webb and Cohen 2021, whose agent carries counting beyond the trained sizes by using an arbitrary count sequence; there the separation of symbols from things is built in. Now in the paper.

### 2027-01-01, 7:30 pm: starting unasked (`numseq_start.py`, `results/start1`)

Ninety songs, fifty led, two to seven things, parent never falling silent partway. Half of led scenes use the count, one to seven. Led scenes are about 1 (fingers), 4 or 16 kinds of things, as many scenes in all; eight other kinds of line, and heaps, are never counted. Test: attention led along seven things, parent says nothing. Percent of 200 rows in which the learner starts with "one", four learners each:

| Kinds counted | A counted kind | **A kind never seen** | A kind known but never counted | Heap |
|---|---|---|---|---|
| 1 | 87 86 86 86 | **23 18 22 23** | 7 8 6 8 | 8 9 8 9 |
| 4 | 86 86 86 85 | **46 46 46 47** | 11 11 11 12 | 5 4 6 6 |
| 16 | 82 82 81 81 | **64 66 62 60** | 20 21 14 20 | 3 4 3 4 |

- **Variety of things counted decides how readily new things are counted unasked.** It also makes the learner count more of what it knows is not counted, but much less so.
- **It comes whole.** In a line, a learner that says "one" goes on to "seven", one word to a thing, every time. In a heap it stops after "one", as attention jumps.
- The learners agree suspiciously well because they all had the same kinds of things and the same test items. So the kinds are one sample, not four. Rerunning with kinds of its own for each learner (`--own`, `runs/start2`).
- Starting is probably decided on the first look: how much the thing looks like counted rather than uncounted ones. Not checked.
- Also running: the test of variety of songs with an LSTM (119,000 weights) in place of the transformer.

### 2027-01-01, 7:55 pm: own kinds for each learner, resemblance, and a recurrent network

- **Starting unasked, with kinds of its own for each learner** (`results/start2`): starts on kinds never seen: fingers only 22 34 28 33, sixteen kinds 57 67 60 60. Counted kinds 87 86 84 82 and 76 86 80 70; known but never counted 10 6 14 10 and 18 10 18 14; heaps 3 to 5. The earlier result holds.
- **It is graded by resemblance** (`numseq_resemble.py`, 1,500 new lines per learner). By fifths of how much nearer the first look is to a counted than to a never-counted kind, sixteen-kind learners start in 7-11, 36-51, 64-83, 81-89, 92-96 percent; finger learners 0, 0-1, 5-13, 33-51, 81-85. So most of the effect of variety here is that a new thing is likelier to be near something counted. Not evidence that things in general are seen as countable. But it is coloring by closeness of ground.
- The start is graded, what follows is whole: whoever says "one" in a line goes on to "seven".
- **LSTM** (`results/lstm1`, 119,000 weights): never-led song, same 23 songs: fifty led 42 58 47 85, ten led 2 2 6 9. One word on arrival 94-100 percent. All sing the songs perfectly alone. So not a peculiarity of transformers.

### 2027-01-01, evening: is it really a view? Three tests on learners already trained (`results/view1`)

Learners of `many5`, `many6` (ten songs), `many7` and `lstm1`, two to seven things, parent never falling silent. Led songs throughout.

**Breaking the count** (`view_break.py`). The parent does something odd at the fourth of seven blocks and then only leads. What the learner says at blocks 5 to 7:

- Skips the block, says the third word again, or says two words on one block: the eight fifty-song transformers go on from the last word heard, one word to a block, in 94-100 percent of rows. They *never* say the word that belongs at that place. So things do not have numbers for these learners: the next word goes to the next thing.
- Jumps ahead a word (1 2 3 5): 25-38 percent go on from there (6 7), and 19-50 percent go back for the missing word and then on (4 6 7). In the rest the song is lost.
- A word from no part of the song: the song is lost in about six rows of ten. It still goes one word to a block: this form is lost in 0-10 percent of rows, for every oddity.
- The ten-song learners do the same. The LSTMs keep the song less well (again: 41-56), and after a skip two of the four lose the form in 34 and 68 percent.
- Caution: going on from the last word is also what any learner of sequences does. What bears on the view is that it goes on one word to a thing.

**Coloring downward** (`view_down.py`). Nothing found. Hearing a led song with nothing attended to does not make the learner expect attention to move, or to see skin, more than a song never led does; and silent leading does not make it expect a song word. All are at the floor: in training, singing alone is never accompanied and a parent leading in silence stays silent, so there was nothing to expect. The test may say more about the training than about views.

**Damage** (`view_damage.py`, eight transformers). Half of the inner units silenced: the song sung alone stays right at 89-97 percent, the form (one word, on arrival) at 69-95, the two together at 46-69. The count does *not* fail as a whole: 48-71 percent of rows are right at some blocks and wrong at others. Single heads: see the next entry.
- **Single heads.** In three of the eight, silencing one head of eight nearly abolishes the count on things (11, 7 and 19 percent right) and spares both the song alone (82, 100, 97) and the form (95, 83, 91). In two others a head can be silenced that spares the song (100, 100) and mostly harms the form (35, 61). In the remaining learners no single head does so much. So song, form, and the bringing of the song to things can come apart; the last is a thing of its own. (Heads were searched, eight per learner; naming was not tested.)

**What this says.** For: the form holds under oddities, and the joining of song and things is a separable part. Against: under damage the count wears away and does not go as a whole, and nothing spreads downward.
- **McClelland, Mickey, Hansen, Yuan and Lu 2016 (Jeff).** A research program; its Box 2 proposes an agent that looks at, touches and counts things in a line, with a teacher "guiding the agent's hand and reciting the count words". That is our being led along, proposed ten years earlier. No results for it in the box; Sabathiel et al. 2020 look like the follow-up. What is ours is varying the list, and asking what carries over. Now in the paper.
- **Lu and McClelland 2016 (Jeff; cited by Dulberg et al.).** A one-page abstract, read in full. A network with eye and hand moving together learns to touch each thing in a line once and stop; being put through the movements, and reward at each thing, both help, most of all together. No number words: the leading without the song. Code is public (github.com/qihongl/mathCognition_PDP_RL). Now in the paper.
- **Damage and coherence (Jeff).** That a damaged network gives incoherent results is no evidence against the coherence of VA: brain damage can break the VA machinery itself. The entry above wrongly counted it against. Damage tells which parts there are, no more. Corrected in the paper.
- **Dulberg, Webb and Cohen train counting-specific machinery (Jeff).** Confirmed from their methods: a counter module trained on the successor function to fifteen, then frozen, hands the agent the next number at every step. Only the key/value memory is general. So the stepping of the count with action, which is numseq, is given to their agent and not learned. Only one sequence was used; "arbitrary" in their abstract does not mean that others were tried. The paper, written from the abstract, is corrected.
- Further to Dulberg et al.: their agent did even better when the general memory was replaced by a direct comparison of the number reached with the number asked for, which they say was designed for the task. So the counting-specific parts did much of the work.

### 2027-01-01, 8:30 pm: lines and piles (Jeff: one of our strongest) (`numseq_form_or_look.py`)

- **An artefact found.** Things in heaps had one part to their look and things in lines three, so heap things were "smaller" (3.9 against 6.8). Starting is decided at the first look, before layout can show. So the low rate of starting in heaps (3 to 5 percent) reported above came from the looks, and not from the layout. The heap column is taken out of the paper's table.
- **With looks matched, layout matters a great deal.** Same things, line or pile. Of all silent rows, percent counted from "one" to "seven", learners 5-8:

| | New kind, line | New kind, pile | Counted kind, line | Counted kind, pile |
|---|---|---|---|---|
| Sixteen kinds | 58 70 54 59 | 1 0 18 0 | 81 86 82 84 | 1 0 28 2 |
| Fingers only | 26 34 29 31 | 13 1 10 12 | 83 83 83 80 | **66 2 64 50** |

- When the parent says "one two three" first, all go on to seven along every line (99-100), even of things looking like heap things; in piles sixteen-kind learners 1 0 22 2 (new kind).
- **Variety moves the view from the stuff to the form:** three of four finger learners go on counting scattered fingers; of sixteen-kind learners none does so often.
- Caution: piles were met in training and never counted. Queued: learners who never meet a pile (`--noheaps`, `runs/start3`).
- A first version of this test had a bug (looks of "strangers" not stored); found and rerun before use.

### 2027-01-01, 8:35 pm: how many (`how_many.py`, `how_many_errors.py`, `results/how1`)

After two to five fingers counted in 25 of the 50 led songs, attention sweeps over all and the last word is said again. Four learners each bring numseq, songs only, or nothing; 6,000 steps. Tests on blocks.

- **It is learned song by song.** Swept songs, three to five things: 99-100 percent everywhere. Songs led but never swept: 20-41 (numseq), 19-33 (songs), 18-27 (nothing). Songs never led: 13-31, 16-27, 17-29. Picking any word just heard would give about 26. Errors: words heard earlier, words not yet reached, and words from other songs (about 14-45 percent). So no rule "say the last word again".
- **It does not go to six and seven** even for swept songs (5-19).
- **Never by keeping the count itself** (last word not heard): 0-5. **Things are not expected to have their number:** 0-1.
- **Coming with numseq is quicker.** Swept songs reach 50 percent at steps 600 400 400 400; songs only 600 600 800 800; nothing 1250 1000 1250 1250. But numseq learners had also practised being led, which this world includes. The advantage is in speed only; all end alike.
- Queued: 10 or 50 songs swept, to see whether variety is what is missing, as it was for numseq.

### 2027-01-01, 8:46 pm: learners who never met a pile (`runs/start3`, `results/start3`)

**This overturns the reading given at 8:30.** Silent, percent of all rows counted to seven, learners 5-8:

| | New kind, line | New kind, pile | Counted kind, pile |
|---|---|---|---|
| Sixteen kinds, no piles ever | 48 62 54 56 | **11 58 48 7** | 13 84 78 14 |
| Fingers only, no piles ever | 24 31 25 28 | 2 0 2 0 | 40 0 50 0 |

- Not counting piles was largely taught, by meeting piles nobody counted. It is not that the view is by its nature about a steady passage along.
- The claim that variety ties the view to the line is withdrawn. Without piles the order is the other way: more kinds, more counting of new piles (two learners of four strongly, two weakly).
- Starting on things that look like the former heap things is now 32-63 percent, so the earlier 3-5 was learned from looks too.
- Large differences among learners; four per cell.

### 2027-01-01, 8:55 pm: how many, by number of songs (`runs/how2_s10`, `s50`; `how_many_pairs.py`)

All four learners per cell bring numseq. Songs never led, three to five blocks, only where the last two words had never ended a swept count, percent saying the last word again: 10 songs swept 9 10 8 12; 25 songs 25 23 13 22; 50 songs **49 55 27 51**. Picking any word heard: about 26. With 50, six and seven things in songs never led: 49 42 21 36, though never shown. Still 0-3 when the last word was not heard, and 0-1 for a thing being expected to have its number.

**Confound:** more songs also meant more sweeps in all. Control running: 50 songs (and 25) with as many sweeps in all as the 10-song learners had (`--often .16`, `.32`; `runs/how3_*`). Not in the paper until then.

### 2027-01-01, 9:01 pm: do they count under their breath? (Jeff) (`how_many_under.py`)

Parent says three words, leads on in silence, then sweeps. Learners from `how2_s50` and, before any "how many", `many7/upto7`.

- **Hearing nothing:** a word is expected at every block (95-100 percent, all eight), but it is the same word. In led songs the fourth word is the likeliest at blocks four, five, six and seven (96-100), the word belonging there 0-1. So the impulse to count is there at every thing, but it does not move on. There is no hidden count.
- **Hearing what it says itself:** led songs are counted rightly to seven (100). After the sweep `how2_s50` learners then give the last word, their own, 62 63 44 54 percent; songs never led 33 24 14 19. Before "how many" was lived through: 0-3.
- So the count is kept in the heard words. The earlier "kept" test (0-3) had the learner hear nothing, and so stopped its count; "does not keep the count itself" is true only of silent counting.
- A silent count would need the learner's own expected words to come back to it: inner speech. Not in the model. Candidate next step.

### 2027-01-01, 9:03 pm: how many, with the amount held equal (`results/how3_s25`, `how3_s50`)

Songs never led, last two words a new pair, three to five blocks, same number of sweeps in all: 10 songs 9 10 8 12; 25 songs 24 18 14 19; 50 songs **35 39 26 40**. With about five times as many sweeps, 50 songs gave 49 55 27 51. So variety matters with amount held equal, and amount adds to it. Still modest: any word heard would give about 26. Not yet in the paper. Jeff wants to take stock before anything further; inner speech is on hold.

### 2027-01-01, evening: the theory restated (Jeff), and the runs on entry order (`silent1`)

- The child hears the song; the parent leads its attention along fingers or toes. There is no "slap": no signal that something was wrong. The view is built of attentional sequencing with a sound sequence laid onto it. Words are separable, by action and spacing. The child's random flailing is left out.
- **Similar is a temporal property:** a similar sound sequence or a similar attentional sequence. That is where line and pile differ. Looks do not come into it, so the earlier tests of starting unasked, which turned on looks at the first thing, do not test this.
- **Order of entry.** Jeff is torn: the view should work out, passively, that it does not matter which comes first if the two are bound; or it burns in as it was learned, but the child sees it all ways. My guess, before results: those who only ever saw the count begin at the first thing will mostly stay silent or go wrong, and those who saw late entry will come in at the right place, also where they never heard it come in.
- Design: looks tell nothing (each scene a fresh kind); counted scenes go steadily one way, uncounted ones wander. `first`, `late` (attention first), `sound` (song first), `turns` (by batch), `random` (by scene). Entry at 2, 4, 6 is lived through; 3, 5, 7 are kept for the test.
- Inner speech is on hold (Jeff): take stock first.

### 2027-01-01, 9:32 pm: attention first, first results (`silent1`, first and late; four learners each)

- **`first` (the count always begun at the first thing).** When the first thing passes in silence the count does not come on later: at things 2-7 the word belonging there is never expected (chance of any word 9, 3, 1, 0 percent). They do not work out that entry may be late. (At the first thing itself they say "one" whether attention will go steadily or wander. It cannot be told yet, and the count was a little the likelier.)
- **`late` (silence, then entry at the second, fourth or sixth).** Led in silence, they come in by themselves with the right word at the fourth (73-92 percent of rows) and sixth (97-100), and when attention wanders they almost never do (silent throughout in 94 percent). So **attention alone does bring on the count, in the right place**. But at the third, fifth and seventh, where they never heard entry, the right word is never even the likeliest (0). The places of entry were burned in.
- My guess was right about `first`, and wrong that `late` would carry over to places not met.
- Control added to `numseq_entry.py` for the sound-first test: the song's own timing.
- **What the paper is (Jeff; binding).** We do not compete with McClelland's or Cohen's groups: we are not making a model that learns numeracy like a child. Counting is a lens ("a view, if you will") on View Application. And enumerability is an early and deep view that many others are built from. The last is an idea, not something we have shown. Now in the abstract, introduction, background and discussion.

### 2027-01-01, 9:50 pm: entry order, all twenty learners (`results/silent1/entry.txt`)

- **Sound first, attention joins silently partway.** Learners who had met this (`sound`, `turns`, `random`): the right word as attention is taken up, 97-100 percent at every point, **also at the third, fifth and seventh, never met**. Control, the same moments with attention not taken up: 30-65. Learners who had never met it: `first` 0-100, mostly above the control in two of four; `late` mostly below.
- **Attention first, in silence.** Those who had met it come in at the fourth and sixth (25-92 and 76-100) and never at the third, fifth or seventh (0, all twelve). Having met sound-first too (`turns`, `random`) does not help. `sound` learners never come in late (0).
- By turns or at random makes no clear difference. Each direction is learned for itself.
- **Likely reason:** when the song is heard it says where one is, and attention only has to bring out the next word. In silence the learner must keep its place by itself, which it cannot do (see the test of counting under the breath). So not knowing the place, and not the lack of a bond, may be what limits attention-first.
- **Where this is going (Jeff; binding).** We may or may not build a next view. In the end VA is there to make new models, scientific ones or at least naively scientific. Those do not become views. The BigTrak theory is not a view: it is a model of one device, built by several view applications. (Some models may become views in time; that remains a separate question.) So the program is a view that might be *used* in building such a model, and not the goal. The goal is several views applied to one new thing.
- **Quicker is the point (Jeff; binding).** Anything learnable is learned eventually. What a view gives is a jump in the space of models to be searched. So views are to be judged by how soon the next thing is learned, and not by where learners end up. I had scored "quicker, but no better in the end" as a weakness of `many_how1`. It is the result: steps to half right, numseq 600 400 400 400, songs 600 600 800 800, nothing 1250 1000 1250 1250. From now on report the head start first.
- **Correction on the confound in `many_how1`.** I said the head start might come from practice at being led. But the songs-only learners were led too: 45 percent of their scenes were lines and heaps, in silence or with names out of step. They had less steady leading than numseq learners (about 22 against 50 percent of scenes), and never along fingers. So practice at being led is partly controlled for, not wholly.

### 2027-01-01, 10:05 pm: a second view, starting over (Jeff) (`two_views.py`, `runs/two1`)

- Aim: several views applied to one new thing, making a model of it, which is not itself a view. The thing will be a toy with a row of cards that does something at each, and then goes through the row again. Enumerable: one happening at each card, in order. Starting over: after one time through, the next is known. Both: each time through can itself be counted, which neither view gives. Judge by how soon the toy is learned.
- Step 1, running: four groups (both views, either, neither) with the same amount of the same things. Happenings are a stream of their own, apart from words, so that the two views do not compete for one slot. Where they may clash is at the last thing: go on, stop, or go back.

### 2027-01-01, 10:31 pm: the two views side by side (`two1`, four learners each)

- **Starting over** is learned fully and is not hurt: with three or four happenings 98-100 percent, with five, never met, 80-96; the same with and without the enumerable view. Without it, 0-8.
- **The enumerable view** keeps led songs (94-100) but reaches songs never led less well when raised with starting over: first silent thing 22 28 48 34 against 45 40 72 76 alone. So there is interference, in what the view reaches and not in what it was taught. The network may be too small for both, or starting over, which copies what was met before, may draw learners to known songs. Not settled.
- Not broken, and it weighs against the hypothesis, so on to the toy (`toy1`). A bigger network is the thing to try if the toy is unclear.

### 2027-01-01, 10:52 pm: the looping toy (`toy1`; four learners each, 3,000 steps)

Steps until the whole second time through is right for half of new toys with three cards:

| Both views | Starting over only | Enumerable only | Neither | No past |
|---|---|---|---|---|
| 60 60 80 60 | 130 130 80 80 | 400 400 650 500 | 500 800 1250 650 | 1000 800 1000 800 |

- **Two views narrow the search more than either.** Each seems to cut it by its own factor (enumerable about 0.6, starting over about 0.13, both about 0.08, near their product). So no sign that together they give more than their shares.
- Before any toy, the likeliest happening the second time through is right in 35 percent for those with both, 16 for starting over, 6-8 for the rest. But with three cards, any happening just seen would give 33.
- The form (a happening when attention arrives) is learned by all within 20-60 steps, so it does not tell groups apart.
- In the end all learn it. Cards in another order the second time: no group settles on the card's own happening or the one due by order.
- **Times through are not counted** by anyone: third word right 3-6 percent at the end, at its best 13 (enumerable, neither). Four learners, and the difference between both and starting over alone is small in number of steps, so both points are followed up (`toy2`, `toy3`).

### 2027-01-01, 11:45 pm: the toy, followed up (`toy2`, `toy3`)

- **Twelve learners each, finer steps** (the second time through all right for half of new toys): both views 50 60 70 50 40 50 50 50 60 60 50 50; starting over alone 110 110 80 80 70 80 140 100 90 120 80 80. The enumerable view nearly halves the time even on top of starting over.
- **Times through: my test was at fault.** Third word right for songs used with toys 89-98 percent (four learners looked at per run, both and enum). For songs never used, 2-12, but those same songs heard alone had fallen from 92-97 to 2-13 once toys began, as they were no longer heard. They had been forgotten, and half or more of the wrong words followed the second word in a used song. So "nobody counts the times through" is withdrawn. `toy4` keeps all songs alive (30 percent of scenes).

### 2027-01-01, 11:55 pm: counting the times through, songs kept alive (`toy4`, four learners each)

| | Both | Starting over | Enumerable | Neither |
|---|---|---|---|---|
| Songs used with toys, steps to half right | 800 300 400 500 | 250 650 500 400 | 200 200 200 130 | 130 160 250 200 |
| Songs never used with toys or fingers, right at the end | 4 13 15 15 | 22 8 27 18 | 31 13 12 37 | 61 32 27 38 |
| The toy itself, steps to half right | 60 80 80 60 | 130 160 130 100 | 650 650 1000 650 | 800 2000 2000 1000 |

- **Against the hypothesis.** Counting whole runs is learned no sooner with the enumerable view, later with starting over, and reaches new songs least in those with both views. All come to about 90 percent with songs used that way. The songs themselves were not forgotten this time (91-99 alone).
- The toy itself still comes soonest with both.
- **A guess at why, not tested:** the enumerable view here was only ever met as a word when attention reaches a thing. A run is not a thing attention reaches, and its word comes in a pause in which, for starting over, nothing is ever said. The views are etched to the circumstances they were learned in. If so, having counted other sorts of things (claps, turns, not only things attended to) should help.
- Decision for Jeff: what next.

### 2027-01-02, 1:05 am: widening the enumerable view (`wide_count`, `wide_seen`, `toy5_*`; four learners each)

| | Narrow (toy4) | Claps and jumps counted | Same claps, not counted |
|---|---|---|---|
| Runs counted, used songs, steps to half: both views | 800 300 400 500 | 650 400 650 500 | 800 300 300 650 |
| enumerable only | 200 200 200 130 | 160 300 500 300 | 250 160 250 250 |
| New songs at the end: both views | 4 13 15 15 | 7 13 21 13 | 13 16 26 11 |
| enumerable only | 31 13 12 37 | 15 13 2 15 | 18 27 10 22 |

- **Widening does not help.** My explanation (etched to attention reaching a thing) finds no support. Why the views hinder counting runs is open.
- By the way: learners with the enumerable view only, who met claps in either way, learn the toy itself sooner (250-400 steps against 650-1000). As it makes no difference whether the claps were counted, it is from meeting one deed over and over, and not from the view.
- The richer toy (`rich1`) therefore uses the narrow version.

### 2027-01-02, 2:00 am: a toy told how far to go (`rich1`; four learners each, 2,000 steps with toys)

All views were learned by those meant to have them (*until* 74-96 percent against 0-5 without; starting over, later happenings right the second time, 90-100 against 0-10, for three to five happenings; led songs 89-100).

| Lacking | Second run right, steps to half | When to stop (used songs), steps to half | New songs, right at the end |
|---|---|---|---|
| nothing | 180 120 180 120 | 800 400 500 500 | 39 43 63 51 |
| enumerable | 300 250 250 250 | 500 650 650 1000 | 45 37 39 27 |
| starting over | 650 1250 800 1000 | 650 500 250 300 | 57 35 41 45 |
| until | 120 120 120 100 | 1000 650 650 800 | 30 43 23 32 |
| all three | 1500 never 1500 1250 | 650 500 500 1500 | 42 55 55 21 |

- **Going round again:** as in the simpler toy, and with no overlap between groups apart from *until*, which makes no such difference (if anything those without it are a little sooner).
- **When to stop:** the learner without *until* is later than the one with all three in each of the four pairs, as hoped, but the ranges overlap. Those lacking starting over tend to be the soonest, as if starting over led attention to be expected back at the first card every time. Those with no view at all are not clearly worse than those with all. So the three-view story is not shown for this part.
- *Until* in its own songs fades while they are with toys (about 84 to 34 percent on average in those with all three), as it is no longer met. Only songs are kept alive.
- Followed by `rich2`: eight more of each, finer steps.

### 2027-01-02, 4:15 am: the richer toy, twelve learners each (`rich2`, `rich_why`)

Medians of steps to half right, `rich1` and `rich2` together (`rich1` was looked at in coarser steps from 200 on). In brackets, pairs (same replicate) in which the learner was later / sooner than the one with all three views.

| Lacking | Second run | When to stop | Both parts (the later of the two) |
|---|---|---|---|
| nothing | 160 | 500 | 500 |
| enumerable | 250 (11/1) | 500 (5/5) | 500 |
| starting over | 725 (12/0) | 300 (2/10) | 725 |
| until | 120 (1/7) | 650 (10/1) | 650 |
| all three | 1500 (12/0; five never) | 525 (6/4) | 1500 |

- The eight new learners alone show the same: without *until* 550-700 steps to know when to stop, against 300-700 with all; without starting over 250-550.
- So *until* helps with its part, starting over hinders it, and they about cancel: all three are no better than none for stopping. "Both parts" was chosen after seeing the results.
- New songs: 35-43 percent on average at the end, no clear difference between groups there. Without *until* the course is lower in 10 of 12 pairs.
- **Why starting over hinders (`rich_why`, first 800 steps again, the two cases apart).** Guess: attention is always expected back at the first card. Then only "should stop" would go wrong. At 500 steps, attention expected to rest: should stop 60 (all) against 66 (no starting over); should go on 28 against 21. Worse on both sides, so the guess is wrong: the two cases are told apart more slowly. Without *until* worse still: 54 and 35.
- `test_row_world.py` rerun after the earlier changes to the model: passes (rc 0).

### 2027-01-02: surprised when a repeating thing stops (`stops_surprise.py`, `results/stops_surprise.json`)

Jeff: that starting over gets in the way of stopping seems a correct result; children are surprised when something that is repeating stops. Tested on the 60 learners as raised, before any toy. Three happenings, two or three rounds, then nine quiet moments. Surprise = -log2 of the chance given to nothing happening, summed over those moments.

| | Rounds were repeats | New happenings each round | Repeats more surprising |
|---|---|---|---|
| With starting over (36), two rounds / three | 37 / 35 bits | 22 / 15 | 36 of 36 / 36 of 36 |
| Without (24) | 44 / 43 | 44 / 45 | 10 / 6 of 24 |

- Those with starting over expect the very first happening in particular: 91 / 93 percent at the peak, against 8 / 7.
- Compare within learners, not between groups: nobody was ever shown happenings end and stay quiet, so all are surprised by that, and those without the view more in total.
- **Correction to the entry above:** "the guess is wrong" was too strong. With toys, at 100 to 300 steps those with all three views expect attention back at the first card when it should stop more than those without starting over in 11, 9 and 10 of 12 pairs, and at 100 steps they do so also when it should go on (11 of 12). From 300 steps they also rest more when it should go on (9 to 11 of 12 pairs at 300 to 700). That second part is still unexplained.

### 2027-01-02, 8:30 am: piggies and the count, one song after another (`piggies1`; 24 learners, 600 steps of each song)

Jeff: what many songs loosen is *sequencing*, a view of its own; *enumerating* is built on it. And "sooner" is the key, though here, unlike BigTrak, the thing learned is itself etched as a view. So: four songs with no word in common, led one after another. All four known perfectly from hearing (100 percent next word) before any was led.

Right word said in step at the fourth to seventh thing, things never seen, after 20 steps of leading (mean of 8 learners, both orders):

| What the earlier songs were | First song | Second | Third | Fourth |
|---|---|---|---|---|
| Led | 8 | 64 | 87 | 95 |
| Out of step | 8 | 38 | 46 | 55 |
| Never together with things | 8 | 8 | 1 | 2 |

- Before any leading of the song itself, the fourth song is right on its own things in 9 79 14 0 and 22 65 8 0 percent after three led songs, 0-1 in both controls. So with few but distinct songs the view may begin to come loose, for one replicate strongly. (Ten songs with shared words: 2-11 after 9,000 steps.)
- Out of step gives about half the gain: words and leading in each other's company help later, even without synchrony. Never together gives none, so it is not practice with the songs or the leading.
- Piggies, led on toes only, reaches new things poorly when first (42 52 43 29 at the end), and better after the count, which is led on anything (79 94 85 82).
- "How many" half right after 40-60 steps with led or out-of-step pasts, 60-100 when never together.
- Chosen after seeing it: looking at step 20. Steps to half are mostly 20 or 40 on this grid, too coarse. `piggies2` repeats it, finer.

### 2027-01-02, 8:40 am: activation and operation (Jeff)

I had treated starting by looks as a failing, holding to "similar must be a temporal property". Jeff: a view can be activated by anything that is encoded in it, and activation and operation are separate. This replaces the earlier reading. It fits what we had: starting is graded by looks, and then the count runs whole; "one" brings on the look of a finger; silent leading and song bring each other on. The temporal part is the operation. Paper: "Starting unasked" and "Which sequence comes first" brought into line.
Hypotheses now have a page of their own, `HYPOTHESES.md`.

### 2027-01-02, 9:20 am: one song after another, finer (`piggies2`; 16 new learners per group, both orders together)

Steps of being led until half right, medians (own things / new things):

| Earlier songs | First | Second | Third | Fourth |
|---|---|---|---|---|
| Led | 32 / 126 | 16 / 20 | 8 / 12 | 8 / 8 |
| Out of step | 32 / 126 | 24 / 24 | 16 / 24 | 16 / 20 |
| Never together | 32 / 126 | 30 / 34 | 30 / 600 | 28 / 300 |

- Led, own things: second sooner than first in 16 of 16, third sooner than second in 16 of 16, fourth sooner than third in 7 and later in 3.
- Led against out of step, same replicate: sooner in 14, 16, 15 of 16 for the second to fourth song, never later. Against never together: 16, 16, 16.
- Before being led at all: third song 19 percent (0-68), fourth 23 (2-61). Out of step 0 and 0.3; never together 0.
- New things: the mean of the two orders hides that the piggies, led on toes only, reach new things slowly when first (200-300 steps or never half), the count in 32-52.
- "How many": 36 (24-48), 40 (28-52), 56 (52-80).
- Limits: four songs only, all of seven words; the controls are copies trained through the song in step, so each song is their first in step.

### 2027-01-02, 9:45 am: duck-rabbit (`duck1`, `duck_second.py`; eight learners, 6,000 steps)

After "one, two, three": four (sequencing, learned on fingers) or one (starting over, learned on another sort). Same fifty songs for both. Percent of rows gone through wholly in one way, led songs, means: on / over.

| | On | Over |
|---|---|---|
| Row looks like fingers | 98 | 1 |
| Row looks like the other ground | 1 | 99 |
| New row, first thing finger-like | 67 | 25 |
| The same row, first thing like the other | 38 | 50 |
| The same kind of row, no cue | 55 | 38 |
| After a silent glance at fingers / the other | 43 / 40 | 23 / 26 |

- Same rows, only the first thing changed: on to over in 15-22 percent, over to on in 0, all eight learners.
- Morph between grounds: smooth change. Mixed rows 2-9 percent in the middle with likeliest words, 6-15 with words drawn by chance.
- **Second choice.** Of rows that went back, about 90 percent went back again at the midpoint, but most rows were already decided by their look. Only in rows with even chances at first (30-70 percent): 50 at the first choice, then 68 79 74 72 76 81 82 81. Selection alone would give about 53. So they lean to the way taken, without being bound to it.
- **Songs never led:** whole rows 0-6 percent. Chance given to word four / word one: on fingers 22 / 5, on the other ground 9 / 13. Faint. These learners had 6,000 steps, and each view half the leading, less than where unled songs did well.
- A critic can still say that context changes the next word. Whether a counted thing has a *place* is next.

### 2027-01-02, 10:05 am: does a counted thing have a place? (`place1`, `place2`, `place_two.py`)

"One two three _ five six", then attention goes back to the silent thing. Right word, led songs, four learners each:

| | Its word was said: fingers / new things | Passed in silence: fingers / new things |
|---|---|---|
| Going back only to spoken things, 9,000 steps | 100 100 100 100 / 99 99 98 99 | 0 0 0 0 / 0 0 0 0 |
| The same learners, then going back to silent ones too, on fingers only, 6,000 more | 100 100 100 100 / 99 100 99 100 | 82 88 95 95 / 72 75 83 89 |
| Both from the start, 9,000 | 15 12 17 18 / 12 13 12 14 | 47 43 42 40 / 47 40 43 38 |
| Both from the start, 15,000 | 10 9 92 10 / 9 9 77 10 | 59 64 51 57 / 60 59 43 55 |

- The second stage was decided after seeing the first.
- **Only the missing word?** Two silent things, back to one, new things. Right / the other missing word. Apart: 55 56 68 70 / 9 8 10 6. Side by side: 44 51 53 56 / 28 25 28 24. Both ways right in the very same row: 29 30 43 49 apart, 14 23 23 28 side by side. The learners given everything at once: 25-30 / 22-31, so for them it is only the missing word.
- Songs never led: 1-8 percent for silent things, 91-97 for spoken ones. A label comes free with any song; a place does not.
- Ordinary names: nothing to expect at a silent thing. They say some other word.
- Still climbing at the end of the second stage.

### 2027-01-02, 10:30 am: place, repeated (`place3`; eight new learners, steps and tests as before)

Led songs, new things, learners 11-18:

| | |
|---|---|
| First stage, own word said | 100 98 99 99 23 86 98 99 |
| First stage, passed in silence | 0 0 0 0 0 0 0 0 |
| Second stage, passed in silence | 83 81 86 78 45 65 82 80 |
| Two silent things apart, right / the other | 60 54 68 65 33 45 65 63 / 11 14 9 8 22 7 6 6 |
| Two side by side, right / the other | 50 42 56 49 26 36 52 56 / 29 31 24 26 25 27 23 21 |

- Here nothing was changed after seeing results. It holds in seven of eight.
- Learner 15 had not learned to know a thing again by the end of the first stage (23 percent) and does worst. Learner 16, next slowest (86), is next worst. Knowing a thing again seems to come before giving it a place; with two such learners this is only a hint.
- Songs never led: 3-8 percent.
