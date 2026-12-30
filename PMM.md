# PMM: a micro perceptual-motor model that learns View Application

Brief for building this in Claude Code. Written 2026-12-28.

> **Update, 2026-12-29.** The world described here has been replaced by the row-as-count world (see `README.md`). The question, rationale and definition of VA still stand. Reasons for the change:
>
> - Every kind is a row of one lookup table, so treating an A as a B only swaps rows. Nothing in A's theory has to be rebuilt.
> - In about 30% of demonstration probes, the probed action has just been demonstrated, so the answer is in view.
> - In about 13% of midway probes, the object was never acted on before the cue.
> - `pmm.py` leaves the world number out of its output filenames, so replicates in different worlds overwrite each other.

## Question

Can a small network with no built-in mechanism for View Application (VA) come to do VA through development? If so, what has to be in place first, and which experiences does it need?

## Rationale

**What VA is.** The learner takes an abstract schema (a view), treats the current thing *as an instance of it*, and rebuilds its theory in the schema's terms (Shrager, 1987, *Machine Learning* 2:247-276). It is "is", not "like". Analogy maps between two things that stay separate. In VA the view becomes part of the theory.

**The gap.** Symbolic VA needs shared terms between the view and the theory, and interesting views often share none. Shrager's later answer was perceptual grounding (1989, 1990). The Shrager and Johnson plasticity-wave model (*Neural Networks* 9(7), 1996) addresses how cortical function gets organized. How such a network could learn to *do* VA was left open.

**The hypothesis (Shrager).** Children acquire perceptually and motor-grounded VA in about the first three years, through a rich combination of cortical organization, self-perception, language acquisition, and caregiver modeling and guidance. These can't be assigned separate functions one by one.

**Why model it.** "A rich combination" fits any result unless it is made to run. A model that has the components but not VA lets us watch VA appear and vary the combination.

**Why not just use an LLM.** LLM training snapshots allow a similar developmental study, but LLMs have no perceptual-motor stream. PMM adds one, at a scale where everything can be inspected.

## What counts as VA here

An object looks like kind A. Something indicates that it is now a B. The model must predict what happens when it acts on the object, using B's rules.

| Test | Question | Rules out |
|---|---|---|
| Cued object | Do predictions follow B? | No effect of the view |
| Other object in the scene | Does it still follow its own kind? | Simple priming by the cue |
| New kinds | Does it work for kinds never seen in any pretend episode? | Memorized pretences |
| Old facts | Is a fact seen *before* the view reinterpreted under B? | Schema recall without theory change |
| View given midway | Does it work after the object has already behaved as an A? | Setting the kind once at the start |
| Cue by demonstration | Does it work when a caregiver *acts* as if it is a B, with no word? | "Trust the word over the look" |

VA in the strong sense means passing all six. Score only the first action after the cue, because later results give the answer away. Score only cases where A and B predict different outcomes.

## Approach

**World**
- Each kind has a visual prototype. Objects are noisy copies, so individuals can be told apart.
- Each object has a level, seen once at the start. This is the "old fact".
- Physics is a fixed random table: `outcome = T[kind, action, level]`.
- Two objects per scene, so attaching the view to the right one matters.

**Streams in one sequence:** looks, own actions and results, caregiver's words, caregiver's actions and results.

**Learner:** a small causal transformer (about 350k parameters) trained only to predict action outcomes. Nothing in the architecture refers to views.

**Conditions**

| Condition | Experience |
|---|---|
| `separate` | Looks and caregiver cues never occur in the same episode |
| `together` | They co-occur and always agree |
| `few` | `together` plus pretend episodes using 4 kinds |
| `many` | `together` plus the *same number* of pretend episodes using 18 kinds |

In a pretend episode the caregiver treats an A-looking object as a B, and outcomes follow B. Six of the 24 kinds never appear in pretend. In training, pretend views come only at the start of an episode, so the midway test is new. Give `separate` twice the training steps to roughly equalize exposure per stream.

**Snapshots.** Run every test at regular points in training. The order in which abilities appear is evidence. General improvement is not.

## Early results (exploratory)

Prototype runs, all with a view given by word at the start unless noted. Figures are the share of predictions following the new view. Guessing is about 10%.

| Run | Practiced kinds | New kinds |
|---|---|---|
| First version: 10 kinds, 6 used in pretend, 1,000 steps | 98% | 3% |
| `few`, 4,000 steps | 100% | 24% |
| `many`, 4,000 steps | 99% | 47% |
| `few`, second world, 2,500 steps | 100% | 26% |

For the `many` run, on new kinds:
- The other object kept its own kind 97% of the time, so this is not just priming.
- View given midway: 27%.
- View given by demonstration: 15%, close to guessing.

**Reading:** the model learned specific pretences first. Variety of pretend play, at equal amount, seemed to help transfer to new kinds. It did not reach VA in the strong sense.

**Limits**
- `many` has one run. The planned comparison of four conditions over three worlds was stopped partway. `separate` and `together` have no reported results.
- The `few`/`many` contrast was chosen after seeing the first run, so it needs a fresh test.
- Pretend episodes directly demonstrate treating A as B. VA is absent from the architecture, but not from the experience. `together` and `separate` are the tests of whether it can arise without that.
- Weak transfer by demonstration means "trust the word over the look" could explain much of the success.
- This version is barely perceptual-motor. Actions, results and words are discrete symbols. Only looks are continuous.

## Build order

1. **Replicate the prototype.** Four conditions, at least five worlds each. Write predictions down before running.
2. **Test the word shortcut.** Balance word and demonstration cues. Add episodes where a word is spoken but does not apply to either object.
3. **Make it perceptual-motor.** Replace symbols with a simple 2D body: continuous movement, sensed limb position, and vision of its own and the caregiver's actions. This brings in self-perception.
4. **Make the caregiver responsive.** It reacts to what the learner does and follows its attention, instead of playing a script.
5. **Add the plasticity wave.** Move peak learning rate from early to late layers over training. Compare with uniform plasticity and a reversed wave.
6. **Vary the combination, not the parts.** Give identical experience in different orders, and in step versus out of step.
7. **Look inside.** Swap the internal state for view B with one for view C. Predictions should switch coherently to C. Use random changes of equal size as controls, since any interference changes something.

## Predictions to commit to first

- Attaching a view to the right object appears before old facts are reinterpreted. The reverse order would count against the idea that VA depends on temporary binding.
- Streams experienced in step produce more transfer than the same streams out of step.
- Variety of pretend play matters more than amount.
- An early-to-late plasticity wave helps more than a reversed one.

If the second fails, the "rich combination" hypothesis is in trouble as modeled here.

## Open decisions

- Should pretend episodes be included at all, or must VA arise without them? This decides what a positive result means.
- What separates "is" from "like" in behavior? One candidate: when the view causes a wrong prediction, does the model drop it, or repair its theory to keep it?
- How much of the strong definition must be met before calling it VA?

## Practical notes

- PyTorch on CPU is enough at this size: about 90 ms per training step on one core (batch 128), so 2,500 steps takes roughly 4 minutes plus testing.
- Generate a new world (prototypes and physics) for each replicate, not just new network weights.
- Keep the kinds held out of pretend fixed before any run.
