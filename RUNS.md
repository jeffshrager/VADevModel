# The idea behind each run

Newest last. "Idea" is what we thought, or wanted to know, when it was started. Numbers and corrections: `paper/design_log.md`. Summary: `FINDINGS.md`. Results are in `results/` under the same names, where kept.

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

**Ideas on hold:** a program, a row of things seen as steps to carry out, as the next view built on this one (Jeff: something computational, built on top of the enumerable view; proposed, not decided); inner speech (a big jump); things taking on a role from being counted (first, next, already counted); growing the network.
