# What the learner sees, does, attends to and hears

Made by `row_trace.py` from the same code that makes the learner's experience. Do not edit by hand.

## How to read this

Each line is one moment. The learner receives the four middle columns together and must predict the next line.

- **Sees:** the one object in view. The letters are only for us. The learner gets 16 numbers, slightly different at each glance, and never a letter. Blank means nothing is in view (16 zeros).
- **Own movement:** what the learner feels itself do. Happenings, in parentheses, share this stream.
- **Caregiver attends to:** relative to what the learner is looking at. A word refers to what the *caregiver* is attending to. Blank means nothing in particular.
- **Hears:** one word, or silence. To the learner every word is an arbitrary symbol, including the numerals. The names are invented here for readability and are dealt out afresh in each scene.
- **Last column:** our own marks. The learner is not told what is a question or an answer. In tests, only the final answer is scored, and it is hidden from the learner.
- **Really there:** the true layout, left to right. The learner is never told this.

Each scene is the first one the generator produces that shows the feature described, so none was picked for how a learner did on it. For example, object A of the easy row below looks like this at one glance:

`[1.21, -0.10, -0.28, -1.36, 0.35, 0.42, 1.72, 0.79, -0.67, 1.07, -0.51, 0.65, -0.44, -0.60, -0.92, -0.31]`

# Training scenes

## Naming

Loose objects are named, then named again on request.

Really there: A = pim, B = dax, C = toma, D = keet, E = mib, F = lorp

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | A | follows caregiver | same thing | pim |  |
| 2 | B | follows caregiver | same thing | dax |  |
| 3 | C | follows caregiver | same thing | toma |  |
| 4 | D | follows caregiver | same thing | keet |  |
| 5 | E | follows caregiver | same thing | mib |  |
| 6 | F | follows caregiver | same thing | lorp |  |
| 7 | F | follows caregiver | same thing | this |  |
| 8 |  |  |  | is | question |
| 9 |  |  |  | not | question |
| 10 |  |  |  | dax | **answer** (also right: keet, mib, pim, toma) |
| 11 | F | follows caregiver | same thing | this |  |
| 12 |  |  |  | lorp | **answer** |
| 13 | F | follows caregiver | same thing | this |  |
| 14 |  |  |  | lorp | **answer** |
| 15 | F | follows caregiver | same thing | this |  |
| 16 |  |  |  | is | question |
| 17 |  |  |  | lorp | **answer** |
| 18 | E | follows caregiver | same thing | this |  |
| 19 | E |  | same thing | is | question |
| 20 |  |  |  | mib | **answer** |
| 21 | A | follows caregiver | same thing | this |  |
| 22 |  |  |  | pim | **answer** |

## A row, easy

One walk from end to end, each object named while in view.

Really there: A = niz, B = rudd, C = zav, D = wug, E = gorp, F = blick

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | A | jumps | same thing | niz |  |
| 2 | B | moves right | same thing | rudd |  |
| 3 | C | moves right | same thing | zav |  |
| 4 | D | moves right | same thing | wug |  |
| 5 | E | moves right | same thing | gorp |  |
| 6 | F | moves right | same thing | blick |  |
| 7 | C | follows caregiver | same thing | this |  |
| 8 | D | moves right | same thing | next |  |
| 9 |  |  |  | after | question |
| 10 |  |  |  | zav | question |
| 11 |  |  |  | wug | **answer** |
| 12 |  |  |  | next | question |
| 13 |  |  |  | niz | question |
| 14 |  |  |  | rudd | **answer** |
| 15 |  |  |  | next | question |
| 16 |  |  |  | niz | question |
| 17 |  |  |  | rudd | **answer** |
| 18 |  |  |  | previous | question |
| 19 |  |  |  | rudd | question |
| 20 |  |  |  | niz | **answer** |
| 21 |  |  |  | next | question |
| 22 |  |  |  | zav | question |
| 23 |  |  |  | wug | **answer** |

## A row, medium

Two overlapping pieces, each object named while in view.

Really there: A = niz, B = rudd, C = zav, D = wug, E = gorp, F = blick

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | D | jumps | same thing | wug |  |
| 2 | C | moves left | same thing | zav |  |
| 3 | B | moves left | same thing | rudd |  |
| 4 | A | moves left | same thing | niz |  |
| 5 | F | jumps | same thing | blick |  |
| 6 | E | moves left | same thing | gorp |  |
| 7 | D | moves left | same thing | wug |  |
| 8 | D | follows caregiver | same thing | this |  |
| 9 | E | moves right | same thing | next |  |
| 10 |  |  |  | next | question |
| 11 |  |  |  | gorp | question |
| 12 |  |  |  | blick | **answer** |
| 13 |  |  |  | after | question |
| 14 |  |  |  | zav | question |
| 15 |  |  |  | wug | **answer** |
| 16 |  |  |  | previous | question |
| 17 |  |  |  | gorp | question |
| 18 |  |  |  | wug | **answer** |
| 19 |  |  |  | after | question |
| 20 |  |  |  | wug | question |
| 21 |  |  |  | gorp | **answer** |
| 22 |  |  |  | after | question |
| 23 |  |  |  | niz | question |
| 24 |  |  |  | rudd | **answer** |

## A row, full

The caregiver sometimes names a neighbour of the object the learner sees. Here one object is also removed.

Really there: A = pim, B = wug, C = keet, D = fep, E = lorp, F = niz

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | A | jumps | same thing | pim |  |
| 2 | B | moves right | same thing | wug |  |
| 3 | C | moves right | same thing | keet |  |
| 4 | D | moves right | 1 to the left | keet |  |
| 5 | F | jumps | same thing | niz |  |
| 6 | E | moves left | same thing | lorp |  |
| 7 | D | moves left | same thing | fep |  |
| 8 | A | (it is removed) |  |  |  |
| 9 | C | follows caregiver | same thing | this |  |
| 10 | B | moves left | same thing | next |  |
| 11 | C | follows caregiver | same thing | this |  |
| 12 |  |  |  | is | question |
| 13 |  |  |  | keet | **answer** |
| 14 | D | follows caregiver | same thing | this |  |
| 15 |  |  |  | fep | **answer** |
| 16 | C | follows caregiver | same thing | this |  |
| 17 |  |  |  | keet | **answer** |
| 18 |  |  |  | after | question |
| 19 |  |  |  | lorp | question |
| 20 |  |  |  | fep | **answer** |
| 21 |  |  |  | previous | question |
| 22 |  |  |  | keet | question |
| 23 |  |  |  | fep | **answer** |

## Two rows

Two rows, with questions about one of them.

Really there: A = niz, B = zav, C = tolk, D = rudd, E = gorp / F = dax, G = keet, H = pim, I = fep

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | E | jumps | same thing | gorp |  |
| 2 | D | moves left | same thing | rudd |  |
| 3 | C | moves left | same thing | tolk |  |
| 4 | B | moves left | same thing | zav |  |
| 5 | C | jumps | same thing | tolk |  |
| 6 | B | moves left | same thing | zav |  |
| 7 | A | moves left | same thing | niz |  |
| 8 |  | goes to other row |  |  |  |
| 9 | F | jumps | 1 to the right | keet |  |
| 10 | G | moves right | 1 to the left | dax |  |
| 11 | G | jumps | same thing | keet |  |
| 12 | H | moves right | same thing | pim |  |
| 13 | I | moves right | same thing | fep |  |
| 14 | D | follows caregiver | same thing | this |  |
| 15 | C | moves left | same thing | next |  |
| 16 |  |  |  | previous | question |
| 17 |  |  |  | tolk | question |
| 18 |  |  |  | rudd | **answer** |
| 19 |  |  |  | next to | question |
| 20 |  |  |  | zav | question |
| 21 |  |  |  | niz | **answer** (also right: tolk) |
| 22 | A | follows caregiver | same thing | this |  |
| 23 |  |  |  | is | question |
| 24 |  |  |  | niz | **answer** |
| 25 |  |  |  | next to | question |
| 26 |  |  |  | gorp | question |
| 27 |  |  |  | rudd | **answer** |
| 28 | A | follows caregiver | same thing | this |  |
| 29 |  |  |  | is | question |
| 30 |  |  |  | niz | **answer** |

## Reciting

The count list alone.

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 |  |  |  | seven |  |
| 2 |  |  |  | eight |  |
| 3 |  |  |  | nine |  |
| 4 |  |  |  | ten |  |
| 5 |  |  |  | eleven |  |
| 6 |  |  |  | twelve |  |
| 7 |  |  |  | one | question |
| 8 |  |  |  | before | question |
| 9 |  |  |  | six | question |
| 10 |  |  |  | five | **answer** |
| 11 |  |  |  | six | question |
| 12 |  |  |  | four | question |
| 13 |  |  |  | more | question |
| 14 |  |  |  | ten | **answer** |
| 15 |  |  |  | previous | question |
| 16 |  |  |  | four | question |
| 17 |  |  |  | three | **answer** |
| 18 |  |  |  | six | question |
| 19 |  |  |  | five | question |
| 20 |  |  |  | more | question |
| 21 |  |  |  | eleven | **answer** |
| 22 |  |  |  | two | question |
| 23 |  |  |  | one | question |
| 24 |  |  |  | more | question |
| 25 |  |  |  | three | **answer** |
| 26 |  |  |  | five | question |
| 27 |  |  |  | before | question |
| 28 |  |  |  | six | question |
| 29 |  |  |  | one | **answer** |
| 30 |  |  |  | six | question |
| 31 |  |  |  | five | question |
| 32 |  |  |  | more | question |
| 33 |  |  |  | eleven | **answer** |

## Counting sounds, view stated

"This is count", then "start".

Really there: A = pim, B = dax, C = toma, D = keet, E = mib, F = lorp, G = tolk, H = sull

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | A | (a sound happens) | same thing | pim |  |
| 2 | B | (a sound happens) | same thing | dax |  |
| 3 | C | (a sound happens) | same thing | toma |  |
| 4 | D | (a sound happens) | same thing | keet |  |
| 5 | E | (a sound happens) | same thing | mib |  |
| 6 | F | (a sound happens) | same thing | lorp |  |
| 7 | G | (a sound happens) | same thing | tolk |  |
| 8 | H | (a sound happens) | same thing | sull |  |
| 9 |  |  | whole scene | this |  |
| 10 |  |  |  | is |  |
| 11 |  |  |  | count |  |
| 12 | B | follows caregiver | same thing | start |  |
| 13 |  |  |  | one | question |
| 14 |  |  |  | before | question |
| 15 |  |  |  | mib | question |
| 16 |  |  |  | keet | **answer** |
| 17 |  |  |  | dax | question |
| 18 |  |  |  | is | question |
| 19 |  |  |  | one | **answer** |
| 20 |  |  |  | four | question |
| 21 |  |  |  | before | question |
| 22 |  |  |  | tolk | question |
| 23 |  |  |  | toma | **answer** |
| 24 |  |  |  | dax | question |
| 25 |  |  |  | is | question |
| 26 |  |  |  | one | **answer** |
| 27 |  |  |  | keet | question |
| 28 |  |  |  | is | question |
| 29 |  |  |  | three | **answer** |

## Counting sounds, view shown

The caregiver just begins to count.

Really there: A = blick, B = toma, C = wug, D = mib, E = vash, F = sull

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | A | (a sound happens) | same thing | blick |  |
| 2 | B | (a sound happens) | same thing | toma |  |
| 3 | C | (a sound happens) | same thing | wug |  |
| 4 | D | (a sound happens) | same thing | mib |  |
| 5 | E | (a sound happens) | same thing | vash |  |
| 6 | F | (a sound happens) | same thing | sull |  |
| 7 | C | follows caregiver | same thing | one |  |
| 8 | D | follows caregiver | same thing | two |  |
| 9 |  |  |  | previous | question |
| 10 |  |  |  | sull | question |
| 11 |  |  |  | vash | **answer** |
| 12 |  |  |  | sull | question |
| 13 |  |  |  | is | question |
| 14 |  |  |  | four | **answer** |
| 15 |  |  |  | mib | question |
| 16 |  |  |  | is | question |
| 17 |  |  |  | two | **answer** |
| 18 |  |  |  | sull | question |
| 19 |  |  |  | is | question |
| 20 |  |  |  | four | **answer** |
| 21 |  |  |  | one | question |
| 22 |  |  |  | after | question |
| 23 |  |  |  | vash | question |
| 24 |  |  |  | sull | **answer** |

## Counting a row, view stated

Only in conditions with counted rows.

Really there: A = gorp, B = wug, C = sull, D = lorp, E = mib

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | E | jumps | same thing | mib |  |
| 2 | D | moves left | 1 to the left | sull |  |
| 3 | C | moves left | 1 to the right | lorp |  |
| 4 | B | moves left | 1 to the left | gorp |  |
| 5 | A | jumps | same thing | gorp |  |
| 6 | B | moves right | same thing | wug |  |
| 7 |  |  | whole scene | this |  |
| 8 |  |  |  | is |  |
| 9 |  |  |  | count |  |
| 10 | A | follows caregiver | same thing | start |  |
| 11 |  |  |  | lorp | question |
| 12 |  |  |  | is | question |
| 13 |  |  |  | four | **answer** |
| 14 |  |  |  | gorp | question |
| 15 |  |  |  | is | question |
| 16 |  |  |  | one | **answer** |
| 17 |  |  |  | four | question |
| 18 |  |  |  | before | question |
| 19 |  |  |  | mib | question |
| 20 |  |  |  | gorp | **answer** |
| 21 |  |  |  | two | question |
| 22 |  |  |  | before | question |
| 23 |  |  |  | mib | question |
| 24 |  |  |  | sull | **answer** |
| 25 |  |  |  | mib | question |
| 26 |  |  |  | is | question |
| 27 |  |  |  | five | **answer** |

## Counting a row, view shown

Only in conditions with counted rows.

Really there: A = pim, B = dax, C = toma, D = keet, E = mib, F = lorp

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | E | jumps | same thing | mib |  |
| 2 | D | moves left | same thing | keet |  |
| 3 | C | moves left | same thing | toma |  |
| 4 | B | moves left | same thing | dax |  |
| 5 | A | moves left | same thing | pim |  |
| 6 | F | jumps | same thing | lorp |  |
| 7 | E | moves left | same thing | mib |  |
| 8 | D | moves left | same thing | keet |  |
| 9 | F | follows caregiver | same thing | one |  |
| 10 | E | moves left | same thing | two |  |
| 11 |  |  |  | toma | question |
| 12 |  |  |  | is | question |
| 13 |  |  |  | four | **answer** |
| 14 |  |  |  | lorp | question |
| 15 |  |  |  | is | question |
| 16 |  |  |  | one | **answer** |
| 17 |  |  |  | four | question |
| 18 |  |  |  | before | question |
| 19 |  |  |  | pim | question |
| 20 |  |  |  | mib | **answer** |
| 21 |  |  |  | lorp | question |
| 22 |  |  |  | is | question |
| 23 |  |  |  | one | **answer** |
| 24 |  |  |  | keet | question |
| 25 |  |  |  | is | question |
| 26 |  |  |  | three | **answer** |

## Counting a row, scrambled control

Numbers after the first object are random. "Next" still follows the row.

Really there: A = blick, B = toma, C = wug, D = mib, E = vash

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | E | jumps | 1 to the left | mib |  |
| 2 | D | moves left | same thing | mib |  |
| 3 | C | moves left | same thing | wug |  |
| 4 | A | jumps | 1 to the right | toma |  |
| 5 | B | moves right | 1 to the left | blick |  |
| 6 | C | moves right | same thing | wug |  |
| 7 | D | moves right | 1 to the right | vash |  |
| 8 |  |  | whole scene | this |  |
| 9 |  |  |  | is |  |
| 10 |  |  |  | count |  |
| 11 | E | follows caregiver | same thing | start |  |
| 12 |  |  |  | one | question |
| 13 |  |  |  | after | question |
| 14 |  |  |  | blick | question |
| 15 |  |  |  | wug | **answer** |
| 16 |  |  |  | toma | question |
| 17 |  |  |  | is | question |
| 18 |  |  |  | two | **answer** |
| 19 |  |  |  | mib | question |
| 20 |  |  |  | is | question |
| 21 |  |  |  | five | **answer** |
| 22 |  |  |  | mib | question |
| 23 |  |  |  | is | question |
| 24 |  |  |  | five | **answer** |
| 25 |  |  |  | three | question |
| 26 |  |  |  | before | question |
| 27 |  |  |  | mib | question |
| 28 |  |  |  | toma | **answer** |

# Test scenes

Only the last answer is scored. All of these use rows of six; the real tests use five to eight.

## Position, view stated

What number is this object?

Really there: A = vash, B = tolk, C = lorp, D = dax, E = toma, F = keet

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | E | jumps | same thing | toma |  |
| 2 | D | moves left | same thing | dax |  |
| 3 | C | moves left | same thing | lorp |  |
| 4 | B | moves left | same thing | tolk |  |
| 5 | A | moves left | same thing | vash |  |
| 6 | F | jumps | same thing | keet |  |
| 7 | E | moves left | same thing | toma |  |
| 8 | D | moves left | same thing | dax |  |
| 9 |  |  | whole scene | this |  |
| 10 |  |  |  | is |  |
| 11 |  |  |  | count |  |
| 12 | A | follows caregiver | same thing | start |  |
| 13 |  |  |  | dax | question |
| 14 |  |  |  | is | question |
| 15 |  |  |  | four | **answer** |

## Distance, view stated

The same row, counted from each end. Both answers must be right.

**Counted from one end.**

Really there: A = vash, B = tolk, C = lorp, D = dax, E = toma, F = keet

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | F | jumps | 1 to the left | toma |  |
| 2 | E | moves left | 1 to the right | keet |  |
| 3 | A | jumps | 1 to the right | tolk |  |
| 4 | B | moves right | 1 to the left | vash |  |
| 5 | C | moves right | same thing | lorp |  |
| 6 | D | moves right | same thing | dax |  |
| 7 | E | moves right | same thing | toma |  |
| 8 | F | moves right | 1 to the left | toma |  |
| 9 |  |  | whole scene | this |  |
| 10 |  |  |  | is |  |
| 11 |  |  |  | count |  |
| 12 | A | follows caregiver | same thing | start |  |
| 13 |  |  |  | two | question |
| 14 |  |  |  | before | question |
| 15 |  |  |  | dax | question |
| 16 |  |  |  | tolk | **answer** |

**Counted from the other end.**

Really there: A = vash, B = tolk, C = lorp, D = dax, E = toma, F = keet

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | F | jumps | 1 to the left | toma |  |
| 2 | E | moves left | 1 to the right | keet |  |
| 3 | A | jumps | 1 to the right | tolk |  |
| 4 | B | moves right | 1 to the left | vash |  |
| 5 | C | moves right | same thing | lorp |  |
| 6 | D | moves right | same thing | dax |  |
| 7 | E | moves right | same thing | toma |  |
| 8 | F | moves right | 1 to the left | toma |  |
| 9 |  |  | whole scene | this |  |
| 10 |  |  |  | is |  |
| 11 |  |  |  | count |  |
| 12 | F | follows caregiver | same thing | start |  |
| 13 |  |  |  | two | question |
| 14 |  |  |  | before | question |
| 15 |  |  |  | dax | question |
| 16 |  |  |  | keet | **answer** |

## Reversal, view shown

The same row, counted from each end. Both answers must be right.

**Counted from one end.**

Really there: A = vash, B = tolk, C = lorp, D = dax, E = toma, F = keet

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | B | jumps | same thing | tolk |  |
| 2 | A | moves left | 1 to the right | tolk |  |
| 3 | F | jumps | same thing | keet |  |
| 4 | E | moves left | same thing | toma |  |
| 5 | D | moves left | same thing | dax |  |
| 6 | C | moves left | same thing | lorp |  |
| 7 | B | moves left | 1 to the left | vash |  |
| 8 | A | follows caregiver | same thing | one |  |
| 9 | B | moves right | same thing | two |  |
| 10 |  |  |  | dax | question |
| 11 |  |  |  | is | question |
| 12 |  |  |  | four | **answer** |

**Counted from the other end.**

Really there: A = vash, B = tolk, C = lorp, D = dax, E = toma, F = keet

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | B | jumps | same thing | tolk |  |
| 2 | A | moves left | 1 to the right | tolk |  |
| 3 | F | jumps | same thing | keet |  |
| 4 | E | moves left | same thing | toma |  |
| 5 | D | moves left | same thing | dax |  |
| 6 | C | moves left | same thing | lorp |  |
| 7 | B | moves left | 1 to the left | vash |  |
| 8 | F | follows caregiver | same thing | one |  |
| 9 | E | moves left | same thing | two |  |
| 10 |  |  |  | dax | question |
| 11 |  |  |  | is | question |
| 12 |  |  |  | three | **answer** |

## Unasked change, view stated

An object is removed after the count is given. Nobody says that any number has changed.

Really there: A = vash, B = tolk, C = lorp, D = dax, E = toma, F = keet

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | E | jumps | same thing | toma |  |
| 2 | D | moves left | same thing | dax |  |
| 3 | C | moves left | same thing | lorp |  |
| 4 | B | moves left | same thing | tolk |  |
| 5 | A | moves left | same thing | vash |  |
| 6 | F | jumps | same thing | keet |  |
| 7 | E | moves left | same thing | toma |  |
| 8 | D | moves left | same thing | dax |  |
| 9 |  |  | whole scene | this |  |
| 10 |  |  |  | is |  |
| 11 |  |  |  | count |  |
| 12 | A | follows caregiver | same thing | start |  |
| 13 | B | (it is removed) |  |  |  |
| 14 |  |  |  | toma | question |
| 15 |  |  |  | is | question |
| 16 |  |  |  | four | **answer** |
