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
| 9 |  |  |  | lorp | **answer** |
| 10 | F | follows caregiver | same thing | this |  |
| 11 |  |  |  | lorp | **answer** |
| 12 | F | follows caregiver | same thing | this |  |
| 13 |  |  |  | lorp | **answer** |
| 14 | F | follows caregiver | same thing | this |  |
| 15 |  |  |  | is | question |
| 16 |  |  |  | lorp | **answer** |
| 17 | B | follows caregiver | same thing | this |  |
| 18 |  |  |  | dax | **answer** |
| 19 | C | follows caregiver | same thing | this |  |
| 20 | C |  | same thing | is | question |
| 21 |  |  |  | toma | **answer** |

## A row, easy

One walk from end to end, each object named while in view.

Really there: A = niz, B = rudd, C = zav, D = wug, E = gorp, F = blick, G = fep

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | A | jumps | same thing | niz |  |
| 2 | B | moves right | same thing | rudd |  |
| 3 | C | moves right | same thing | zav |  |
| 4 | D | moves right | same thing | wug |  |
| 5 | E | moves right | same thing | gorp |  |
| 6 | F | moves right | same thing | blick |  |
| 7 | G | moves right | same thing | fep |  |
| 8 | F | follows caregiver | same thing | this |  |
| 9 | E | moves left | same thing | next |  |
| 10 |  |  |  | previous | question |
| 11 |  |  |  | blick | question |
| 12 |  |  |  | fep | **answer** |
| 13 |  |  |  | after | question |
| 14 |  |  |  | wug | question |
| 15 |  |  |  | zav | **answer** |
| 16 |  |  |  | after | question |
| 17 |  |  |  | fep | question |
| 18 |  |  |  | blick | **answer** |
| 19 |  |  |  | after | question |
| 20 |  |  |  | fep | question |
| 21 |  |  |  | blick | **answer** |
| 22 |  |  |  | previous | question |
| 23 |  |  |  | niz | question |
| 24 |  |  |  | rudd | **answer** |

## A row, medium

Two overlapping pieces, each object named while in view.

Really there: A = niz, B = rudd, C = zav, D = wug, E = gorp, F = blick, G = fep

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | F | jumps | same thing | blick |  |
| 2 | G | moves right | same thing | fep |  |
| 3 | G | jumps | same thing | fep |  |
| 4 | F | moves left | same thing | blick |  |
| 5 | E | moves left | same thing | gorp |  |
| 6 | D | moves left | same thing | wug |  |
| 7 | C | moves left | same thing | zav |  |
| 8 | B | moves left | same thing | rudd |  |
| 9 | A | moves left | same thing | niz |  |
| 10 | A | follows caregiver | same thing | this |  |
| 11 | B | moves right | same thing | next |  |
| 12 |  |  |  | previous | question |
| 13 |  |  |  | fep | question |
| 14 |  |  |  | blick | **answer** |
| 15 |  |  |  | previous | question |
| 16 |  |  |  | rudd | question |
| 17 |  |  |  | niz | **answer** |
| 18 |  |  |  | next | question |
| 19 |  |  |  | niz | question |
| 20 |  |  |  | rudd | **answer** |
| 21 |  |  |  | previous | question |
| 22 |  |  |  | fep | question |
| 23 |  |  |  | blick | **answer** |
| 24 |  |  |  | before | question |
| 25 |  |  |  | wug | question |
| 26 |  |  |  | zav | **answer** |

## A row, full

The caregiver sometimes names a neighbour of the object the learner sees. Here one object is also removed.

Really there: A = vash, B = tolk, C = zav, D = gorp, E = keet, F = rudd, G = toma

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | D | jumps | 1 to the right | keet |  |
| 2 | E | moves right | 1 to the right | rudd |  |
| 3 | F | moves right | 1 to the right | toma |  |
| 4 | G | moves right | same thing | toma |  |
| 5 | A | jumps | same thing | vash |  |
| 6 | B | moves right | same thing | tolk |  |
| 7 | C | moves right | same thing | zav |  |
| 8 | D | moves right | same thing | gorp |  |
| 9 | C | (it is removed) |  |  |  |
| 10 | D | jumps | same thing | gorp |  |
| 11 | B | moves left | same thing | tolk |  |
| 12 | D | follows caregiver | same thing | this |  |
| 13 | E | moves right | same thing | next |  |
| 14 |  |  |  | previous | question |
| 15 |  |  |  | gorp | question |
| 16 |  |  |  | tolk | **answer** |
| 17 |  |  |  | next to | question |
| 18 |  |  |  | rudd | question |
| 19 |  |  |  | toma | **answer** (also right: keet) |
| 20 |  |  |  | after | question |
| 21 |  |  |  | tolk | question |
| 22 |  |  |  | gorp | **answer** |
| 23 |  |  |  | after | question |
| 24 |  |  |  | vash | question |
| 25 |  |  |  | tolk | **answer** |
| 26 |  |  |  | before | question |
| 27 |  |  |  | gorp | question |
| 28 |  |  |  | tolk | **answer** |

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
| 25 |  |  |  | next | question |
| 26 |  |  |  | gorp | question |
| 27 |  |  |  | rudd | **answer** |
| 28 |  |  |  | before | question |
| 29 |  |  |  | rudd | question |
| 30 |  |  |  | gorp | **answer** |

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

Really there: A = pim, B = dax, C = toma, D = keet, E = mib, F = lorp, G = tolk, H = sull, I = zav, J = gorp, K = wug

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 |  |  | whole scene | this |  |
| 2 |  |  |  | is |  |
| 3 |  |  |  | count |  |
| 4 | C | follows caregiver | same thing | start |  |
| 5 | A | (a sound happens) | same thing | pim |  |
| 6 | B | (a sound happens) | same thing | dax |  |
| 7 | C | (a sound happens) | same thing | toma |  |
| 8 | D | (a sound happens) | same thing | keet |  |
| 9 | E | (a sound happens) | same thing | mib |  |
| 10 | F | (a sound happens) | same thing | lorp |  |
| 11 | G | (a sound happens) | same thing | tolk |  |
| 12 | H | (a sound happens) | same thing | sull |  |
| 13 | I | (a sound happens) | same thing | zav |  |
| 14 | J | (a sound happens) | same thing | gorp |  |
| 15 | K | (a sound happens) | same thing | wug |  |
| 16 |  |  |  | one | question |
| 17 |  |  |  | after | question |
| 18 |  |  |  | keet | question |
| 19 |  |  |  | mib | **answer** |
| 20 |  |  |  | previous | question |
| 21 |  |  |  | lorp | question |
| 22 |  |  |  | mib | **answer** |
| 23 |  |  |  | eight | question |
| 24 |  |  |  | after | question |
| 25 |  |  |  | toma | question |
| 26 |  |  |  | wug | **answer** |
| 27 |  |  |  | one | question |
| 28 |  |  |  | before | question |
| 29 |  |  |  | lorp | question |
| 30 |  |  |  | mib | **answer** |
| 31 |  |  |  | gorp | question |
| 32 |  |  |  | is | question |
| 33 |  |  |  | eight | **answer** |

## Counting sounds, view shown

The caregiver just begins to count.

Really there: A = blick, B = wug, C = zav, D = tolk, E = sull

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | A | follows caregiver | same thing | one |  |
| 2 | B | follows caregiver | same thing | two |  |
| 3 | A | (a sound happens) | same thing | blick |  |
| 4 | B | (a sound happens) | same thing | wug |  |
| 5 | C | (a sound happens) | same thing | zav |  |
| 6 | D | (a sound happens) | same thing | tolk |  |
| 7 | E | (a sound happens) | same thing | sull |  |
| 8 |  |  |  | zav | question |
| 9 |  |  |  | is | question |
| 10 |  |  |  | three | **answer** |
| 11 |  |  |  | tolk | question |
| 12 |  |  |  | is | question |
| 13 |  |  |  | four | **answer** |
| 14 |  |  |  | wug | question |
| 15 |  |  |  | is | question |
| 16 |  |  |  | two | **answer** |
| 17 |  |  |  | one | question |
| 18 |  |  |  | before | question |
| 19 |  |  |  | sull | question |
| 20 |  |  |  | tolk | **answer** |
| 21 |  |  |  | sull | question |
| 22 |  |  |  | is | question |
| 23 |  |  |  | five | **answer** |

## Counting loose objects

One is taken away partway through the questions, and later numbers change.

Really there: A = vash, B = dax, C = gorp, D = pim, E = fep, F = niz

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | A | follows caregiver | same thing | vash |  |
| 2 | B | follows caregiver | same thing | dax |  |
| 3 | C | follows caregiver | same thing | gorp |  |
| 4 | D | follows caregiver | same thing | pim |  |
| 5 | E | follows caregiver | same thing | fep |  |
| 6 | F | follows caregiver | same thing | niz |  |
| 7 |  |  | whole scene | this |  |
| 8 |  |  |  | is |  |
| 9 |  |  |  | count |  |
| 10 | A | follows caregiver | same thing | start |  |
| 11 |  |  |  | next | question |
| 12 |  |  |  | gorp | question |
| 13 |  |  |  | pim | **answer** |
| 14 |  |  |  | one | question |
| 15 |  |  |  | before | question |
| 16 |  |  |  | gorp | question |
| 17 |  |  |  | dax | **answer** |
| 18 | B | (it is removed) |  |  |  |
| 19 |  |  |  | niz | question |
| 20 |  |  |  | is | question |
| 21 |  |  |  | five | **answer** |
| 22 |  |  |  | fep | question |
| 23 |  |  |  | is | question |
| 24 |  |  |  | four | **answer** |
| 25 |  |  |  | before | question |
| 26 |  |  |  | niz | question |
| 27 |  |  |  | fep | **answer** |

## Counting a row, view stated

Only in conditions with counted rows.

Really there: A = blick, B = toma, C = wug, D = mib, E = vash, F = sull

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | E | jumps | same thing | vash |  |
| 2 | F | moves right | same thing | sull |  |
| 3 | E | jumps | same thing | vash |  |
| 4 | D | moves left | same thing | mib |  |
| 5 | C | moves left | same thing | wug |  |
| 6 | B | moves left | same thing | toma |  |
| 7 | A | moves left | same thing | blick |  |
| 8 |  |  | whole scene | this |  |
| 9 |  |  |  | is |  |
| 10 |  |  |  | count |  |
| 11 | A | follows caregiver | same thing | start |  |
| 12 |  |  |  | wug | question |
| 13 |  |  |  | is | question |
| 14 |  |  |  | three | **answer** |
| 15 |  |  |  | three | question |
| 16 |  |  |  | after | question |
| 17 |  |  |  | blick | question |
| 18 |  |  |  | mib | **answer** |
| 19 |  |  |  | blick | question |
| 20 |  |  |  | is | question |
| 21 |  |  |  | one | **answer** |
| 22 |  |  |  | vash | question |
| 23 |  |  |  | is | question |
| 24 |  |  |  | five | **answer** |
| 25 |  |  |  | mib | question |
| 26 |  |  |  | is | question |
| 27 |  |  |  | four | **answer** |

## Counting a row, view shown

Only in conditions with counted rows.

Really there: A = pim, B = dax, C = toma, D = keet, E = mib, F = lorp, G = tolk, H = sull, I = zav

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | F | jumps | same thing | lorp |  |
| 2 | G | moves right | same thing | tolk |  |
| 3 | H | moves right | same thing | sull |  |
| 4 | I | moves right | same thing | zav |  |
| 5 | F | jumps | same thing | lorp |  |
| 6 | E | moves left | same thing | mib |  |
| 7 | D | moves left | same thing | keet |  |
| 8 | C | moves left | same thing | toma |  |
| 9 | B | moves left | same thing | dax |  |
| 10 | A | moves left | same thing | pim |  |
| 11 | A | follows caregiver | same thing | one |  |
| 12 | B | moves right | same thing | two |  |
| 13 |  |  |  | next | question |
| 14 |  |  |  | pim | question |
| 15 |  |  |  | dax | **answer** |
| 16 |  |  |  | mib | question |
| 17 |  |  |  | is | question |
| 18 |  |  |  | five | **answer** |
| 19 |  |  |  | eight | question |
| 20 |  |  |  | after | question |
| 21 |  |  |  | pim | question |
| 22 |  |  |  | zav | **answer** |
| 23 |  |  |  | previous | question |
| 24 |  |  |  | sull | question |
| 25 |  |  |  | tolk | **answer** |
| 26 |  |  |  | previous | question |
| 27 |  |  |  | zav | question |
| 28 |  |  |  | sull | **answer** |

## Counting a row, scrambled control

Numbers after the first object are random. "Next" still follows the row.

Really there: A = blick, B = toma, C = wug, D = mib, E = vash, F = sull

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | E | jumps | same thing | vash |  |
| 2 | F | moves right | same thing | sull |  |
| 3 | E | jumps | same thing | vash |  |
| 4 | D | moves left | same thing | mib |  |
| 5 | C | moves left | same thing | wug |  |
| 6 | B | moves left | same thing | toma |  |
| 7 | A | moves left | same thing | blick |  |
| 8 |  |  | whole scene | this |  |
| 9 |  |  |  | is |  |
| 10 |  |  |  | count |  |
| 11 | A | follows caregiver | same thing | start |  |
| 12 |  |  |  | blick | question |
| 13 |  |  |  | is | question |
| 14 |  |  |  | one | **answer** |
| 15 |  |  |  | mib | question |
| 16 |  |  |  | is | question |
| 17 |  |  |  | six | **answer** |
| 18 |  |  |  | blick | question |
| 19 |  |  |  | is | question |
| 20 |  |  |  | one | **answer** |
| 21 |  |  |  | vash | question |
| 22 |  |  |  | is | question |
| 23 |  |  |  | five | **answer** |
| 24 |  |  |  | wug | question |
| 25 |  |  |  | is | question |
| 26 |  |  |  | four | **answer** |

# Test scenes

Only the last answer is scored. All of these use rows of six; the real tests use five to twelve.

## Position, view stated

What number is this object?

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
| 9 |  |  | whole scene | this |  |
| 10 |  |  |  | is |  |
| 11 |  |  |  | count |  |
| 12 | F | follows caregiver | same thing | start |  |
| 13 |  |  |  | toma | question |
| 14 |  |  |  | is | question |
| 15 |  |  |  | four | **answer** |

## Distance, view stated

The same row, counted from each end. Both answers must be right.

**Counted from one end.**

Really there: A = pim, B = dax, C = toma, D = keet, E = mib, F = lorp

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | F | jumps | 1 to the left | mib |  |
| 2 | E | moves left | 1 to the right | lorp |  |
| 3 | A | jumps | 1 to the right | dax |  |
| 4 | B | moves right | 1 to the left | pim |  |
| 5 | C | moves right | same thing | toma |  |
| 6 | D | moves right | same thing | keet |  |
| 7 | E | moves right | same thing | mib |  |
| 8 | F | moves right | 1 to the left | mib |  |
| 9 |  |  | whole scene | this |  |
| 10 |  |  |  | is |  |
| 11 |  |  |  | count |  |
| 12 | F | follows caregiver | same thing | start |  |
| 13 |  |  |  | two | question |
| 14 |  |  |  | before | question |
| 15 |  |  |  | keet | question |
| 16 |  |  |  | lorp | **answer** |

**Counted from the other end.**

Really there: A = pim, B = dax, C = toma, D = keet, E = mib, F = lorp

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | F | jumps | 1 to the left | mib |  |
| 2 | E | moves left | 1 to the right | lorp |  |
| 3 | A | jumps | 1 to the right | dax |  |
| 4 | B | moves right | 1 to the left | pim |  |
| 5 | C | moves right | same thing | toma |  |
| 6 | D | moves right | same thing | keet |  |
| 7 | E | moves right | same thing | mib |  |
| 8 | F | moves right | 1 to the left | mib |  |
| 9 |  |  | whole scene | this |  |
| 10 |  |  |  | is |  |
| 11 |  |  |  | count |  |
| 12 | A | follows caregiver | same thing | start |  |
| 13 |  |  |  | two | question |
| 14 |  |  |  | before | question |
| 15 |  |  |  | keet | question |
| 16 |  |  |  | dax | **answer** |

## Reversal, view shown

The same row, counted from each end. Both answers must be right.

**Counted from one end.**

Really there: A = pim, B = dax, C = toma, D = keet, E = mib, F = lorp

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | B | jumps | same thing | dax |  |
| 2 | A | moves left | 1 to the right | dax |  |
| 3 | F | jumps | same thing | lorp |  |
| 4 | E | moves left | same thing | mib |  |
| 5 | D | moves left | same thing | keet |  |
| 6 | C | moves left | same thing | toma |  |
| 7 | B | moves left | 1 to the left | pim |  |
| 8 | F | follows caregiver | same thing | one |  |
| 9 | E | moves left | same thing | two |  |
| 10 |  |  |  | toma | question |
| 11 |  |  |  | is | question |
| 12 |  |  |  | four | **answer** |

**Counted from the other end.**

Really there: A = pim, B = dax, C = toma, D = keet, E = mib, F = lorp

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | B | jumps | same thing | dax |  |
| 2 | A | moves left | 1 to the right | dax |  |
| 3 | F | jumps | same thing | lorp |  |
| 4 | E | moves left | same thing | mib |  |
| 5 | D | moves left | same thing | keet |  |
| 6 | C | moves left | same thing | toma |  |
| 7 | B | moves left | 1 to the left | pim |  |
| 8 | A | follows caregiver | same thing | one |  |
| 9 | B | moves right | same thing | two |  |
| 10 |  |  |  | toma | question |
| 11 |  |  |  | is | question |
| 12 |  |  |  | three | **answer** |

## Unasked change, view stated

An object is removed after the count is given. Nobody says that any number has changed.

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
| 9 |  |  | whole scene | this |  |
| 10 |  |  |  | is |  |
| 11 |  |  |  | count |  |
| 12 | F | follows caregiver | same thing | start |  |
| 13 | E | (it is removed) |  |  |  |
| 14 |  |  |  | dax | question |
| 15 |  |  |  | is | question |
| 16 |  |  |  | four | **answer** |
