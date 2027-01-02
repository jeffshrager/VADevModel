# The idea behind each run

Newest last. "Idea" is what we thought, or wanted to know, when it was started. Numbers and corrections: `paper/design_log.md`. Summary: `FINDINGS.md`. Results are in `results/` under the same names, where kept.

## How the experiments hang together

By question, not by date. Dashed boxes were withdrawn or came to nothing.

```mermaid
flowchart TD
  A["One song led on fingers<br>numseq, order"] --> B["Goes onto new things,<br>but stuck to its song"]
  B --> C["Many songs loosen it<br>many1-7, lstm1"]
  B --> P["A few songs, one after another:<br>each goes on sooner<br>piggies1, 2"]
  C --> S(["SEQUENCING<br>each thing gets the next piece"])
  P --> S
  S --> H["How many: the last word again<br>how1-3"]
  H --> E(["ENUMERATING<br>not yet reached in full"])
  S --> ACT["What brings it on?"]
  ACT --> K["Looks, by degrees<br>start1, 2"]
  ACT --> N["Sound or attention<br>silent1"]
  ACT --> L["Lines and piles<br>start3"]
  S --> OP["What does it do?"]
  OP --> F["Form survives odd moves<br>view1"]
  OP --> CO["Coloring: thin<br>view1"]
  OP --> DR["Duck-rabbit: same row, two views<br>duck1"]
  OP --> PL["A counted thing has a place,<br>once practised on fingers<br>place1-3"]
  OP --> U["Counting under the breath: no<br>how_many_under"]
  S --> T["Two views, side by side<br>two1"]
  T --> T1["Looping toy: both are soonest<br>toy1, 2"]
  T1 --> T4["Counting the toy's runs: views hinder<br>toy3, 4"]
  T4 --> W["Widening: no help<br>wide1"]
  T1 --> R["Three views, a toy that stops<br>rich1, 2"]
  R --> X["Starting over: surprised by stopping<br>rich_why, stops_surprise"]
  X -.-> BT["BigTrak: one new machine<br>not yet"]
  E -.-> BT
  D["Damage: says nothing about coherence"]
  F -.- D
  L -.- DL["'Form decides': withdrawn"]
  classDef dead stroke-dasharray: 5 5
  class D,DL,W,U dead
```

| Run | Script | Idea | What came of it |
|---|---|---|---|
| numseq2 | `numseq.py` | Sound and attention led in step etch a view | They do; the song and the leading apart do not |
| order1 | `numseq_order.py` | Hearing the songs first helps | It did not |
| many1-7 | `numseq_many.py` | Many songs free the form from any one song | Fifty do, ten do not |
| lstm1 | `numseq_many.py --lstm` | It is not peculiar to one kind of network | It is not |
| start1, 2 | `numseq_start.py` | With more kinds of things led, counting starts unasked on new kinds | It does, but by looks, at the first thing |
| view1 | `view_break.py`, `view_down.py`, `view_damage.py` | If it is a view it holds together when disturbed, and colors how things look | Form holds; no such coloring found. Damage says nothing about coherence (Jeff) |
| start3 | `numseq_start.py --noheaps` | Piles are not counted because of their form | Mostly because piles had been seen left uncounted |
| many_how1 | `how_many.py` | Numseq makes the next view, "how many", easier | Yes: quicker, which is the point of a view. Learned song by song, though |
| how2, how3 | `how_many.py --swept --often` | "How many" too needs variety, and not only amount | Both matter |
| (test only) | `how_many_under.py` | They count under their breath (Jeff) | A word is expected at each thing, but the count does not move on |
| silent1: first, late | `numseq_silent.py` | Similar means a similar sequence, so attention alone should bring on the count. Does the view work out by itself that entry order does not matter, or must it be seen? | Attention alone brings on the count, but only at the very places where entry was met; not worked out unaided |
| silent1: sound, turns, random | `numseq_silent.py`, `numseq_entry.py` | Either sequence can come first and the other join (Jeff: run both ways, by turns, and at random) | Sound first: joins anywhere, also where never met. Attention first: only where met, even when both ways were lived through |
| two1 | `two_views.py` | Jeff: a second view, **starting over** (after the end comes the beginning), to be joined with the enumerable view in a model of a new thing, a toy that loops. First: can both be learned side by side, or do they wreck each other? | They live together. Starting over is unhurt; the enumerable view reaches new songs less well |
| toy1 | `toy.py` | Two views applied to one new thing narrow the search more than either: those with both learn a looping toy soonest. Each time through the toy may itself be counted, which neither view gives (Jeff: quicker is what views are for) | Yes: both 60-80 steps, starting over alone 80-130, enumerable alone 400-650, neither 500-1250, no past 800-1000. Each view gives its share, no more. Nobody counts the times through |
| toy2 | `toy.py --fine` | Does "both sooner than starting over alone" hold with twelve learners each, and finer steps? | Yes: 40-70 steps against 70-140 |
| toy3 | `toy.py --songs 50` | Times through went uncounted because 25 songs were too few, as with "how many" | Wrong: they were counted, with songs used that way. The songs of the test had been forgotten |
| toy4 | `toy.py --songs 50 --sing .3` | With the other songs kept alive, does counting the times through reach songs never used for it? Do those with the enumerable view get there sooner? | No. Both views slow it, and reach new songs least. The views help with the toy and get in the way of counting its runs |
| wide1 | `two_views.py --wide`, then `toy.py` | Counting was etched to attention reaching a thing. Having also counted claps and jumps should loosen it, so that the toy's runs are counted sooner, and with new songs. Control: the same claps, not counted | No: no sooner, and no better with new songs. My explanation was wrong |
| rich1 | `rich_toy.py` | A toy that is told how far to go needs three views: enumerable, starting over, and **until** (things go on until the thing named comes). Each missing view should cost something, and mostly in its own part of the toy's model. Nearer to BigTrak | For going round again: yes, clearly. Starting over matters most, the enumerable view helps, *until* does not. For when to stop: those without *until* took longer than those with all three (4 of 4), but times overlap; starting over seems to get in the way. Too few to tell |
| rich2 | `rich_toy.py` | The same with eight more learners of each sort and finer steps. To settle: (a) does lacking *until* make learning when to stop later; (b) does starting over make it later | (a) Yes, 10 of 12 pairs. (b) Yes, 10 of 12 pairs. The two about cancel, so for stopping alone all three views are no better than none. For the whole model (both parts) the views win easily |
| rich_why | `rich_why.py` | Starting over delays learning when to stop because attention is always expected back at the first card | Partly right. In the first 300 steps or so, yes; later, errors go both ways and the two cases are told apart more slowly, which is open |
| (test only) | `stops_surprise.py` | Jeff: starting over getting in the way of stopping is a *correct* result, as children are surprised when something that is repeating stops | Yes: all 36 learners with starting over are more surprised when a repeating thing stops than when a thing that was new each round does; those without it are not |
| piggies1 | `piggies.py` | Jeff: what the many songs loosen is **sequencing**, a view of its own, and **enumerating** is built on it. A child gets few songs, each the same every time: piggies on toes, the count on anything, alphabet, days. If sequencing is a view, each further song should go onto things *sooner* than the one before, and then "how many" sooner too. Two orders: piggies first or count first. Controls: the same songs and the same leading, out of step, or never together | Looks so: after 20 steps of leading, the right word on new things in 8, 64, 87 and 95 percent for the first to fourth song. Out of step 8, 38, 46, 55; never together 8, 8, 1, 2. Steps were too coarse to time it |
| piggies2 | `piggies.py --fine` | The same with eight new learners of each sort, looked at every 4 steps. Measure: steps to half right | Yes. Led: 32, 16, 8, 8 steps for the first to fourth song. Out of step: 32, 24, 16, 16. Never together: 32, 30, 30, 28. Third and fourth songs are partly there before being led (19 and 23 percent, 0 in the controls). "How many": 36, 40, 56 |
| duck1 | `duck_rabbit.py` | One thing, two views. "One, two, three" is followed by four if things are being counted, and by one if a beat is. Brought on by different ground, do the two views make the very same row go differently? When the ground hints at both, does a learner settle on one (coherence: Jeff) or make a mush? Folding fingers was dropped: it belongs to fingers and not to counting. Planned next: does a counted thing have a *place*, so that going back to it gives the word after its own? | With led songs, yes, by degrees: changing only the first thing's look turns about a fifth of rows from going on to going back, and none the other way. In between, learners lean to the way they took (even chances at first, 77 percent the second time), but are not bound to it. Barely with songs never led. A silent glance beforehand does nothing. `duck_second.py` |
| place1 | `place.py` | Does a counted thing take on a place in the order? The parent passes one thing in silence (one two three _ five six); attention then goes back to it. Nobody ever said four there, so to expect "four" is to take it from where the thing stands, and not from a label. Two groups: going back to silent things never met, or met on fingers only; tested on new things | Not yet. Those who never went back to silent things: a thing's own word 98-100 percent, a silent thing's word 0, also on fingers. Those who did: only 43, and they had not learned to tell which thing they were at (15) |
| place2 | `place.py --source` | Decided after seeing place1: one thing at a time. Learners who already know a thing again when attention returns now go back to silent ones too, on fingers only. The other group just gets more time | Yes, once lived through on fingers: silent things never met get their word in 72 75 83 89 percent. Not just the missing word: with two silent things, right 55-70 against 6-10 for the other (`place_two.py`). The other group does only the trick. Not with songs never led |
| place3 | `place.py`, `place_two.py` | The same again, both stages, with eight new learners | Holds in seven of eight (silent things, new: 83 81 86 78 65 82 80). The eighth had not learned to know a thing again in the first stage, and does poorly (45) |

**Ideas on hold:** songs are kept alive by being heard here, but in people by being *used* (adults still run the count and the alphabet under their breath); a program, a row of things seen as steps to carry out, as the next view built on this one (Jeff: something computational, built on top of the enumerable view; proposed, not decided); inner speech (a big jump); things taking on a role from being counted (first, next, already counted); growing the network.
