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
| 1 | C | jumps | same thing | zav |  |
| 2 | B | moves left | same thing | rudd |  |
| 3 | A | moves left | same thing | niz |  |
| 4 | B | jumps | same thing | rudd |  |
| 5 | C | moves right | same thing | zav |  |
| 6 | D | long step right | same thing | wug |  |
| 7 | E | long step right | same thing | gorp |  |
| 8 | F | long step right | same thing | blick |  |
| 9 | G | long step right | same thing | fep |  |
| 10 |  | (things are moved) | whole scene |  |  |
| 11 | A | jumps | same thing | niz |  |
| 12 | B | long step right | same thing | rudd |  |
| 13 | C | long step right | same thing | zav |  |
| 14 | C | follows caregiver | same thing | this |  |
| 15 | B | long step left | same thing | next |  |
| 16 |  |  |  | before | question |
| 17 |  |  |  | rudd | question |
| 18 |  |  |  | zav | **answer** |
| 19 |  |  |  | before | question |
| 20 |  |  |  | zav | question |
| 21 |  |  |  | wug | **answer** |
| 22 |  |  |  | next | question |
| 23 |  |  |  | zav | question |
| 24 |  |  |  | rudd | **answer** |
| 25 |  |  |  | before | question |
| 26 |  |  |  | rudd | question |
| 27 |  |  |  | zav | **answer** |
| 28 |  |  |  | before | question |
| 29 |  |  |  | gorp | question |
| 30 |  |  |  | blick | **answer** |

## A row, spread or squeezed

The spacing changes, and part of the row is seen again. Order stays.

Really there: A = niz, B = rudd, C = zav, D = wug, E = gorp, F = blick, G = fep

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | C | jumps | same thing | zav |  |
| 2 | B | moves left | same thing | rudd |  |
| 3 | A | moves left | same thing | niz |  |
| 4 | B | jumps | same thing | rudd |  |
| 5 | C | moves right | same thing | zav |  |
| 6 | D | long step right | same thing | wug |  |
| 7 | E | long step right | same thing | gorp |  |
| 8 | F | long step right | same thing | blick |  |
| 9 | G | long step right | same thing | fep |  |
| 10 |  | (things are moved) | whole scene |  |  |
| 11 | A | jumps | same thing | niz |  |
| 12 | B | long step right | same thing | rudd |  |
| 13 | C | long step right | same thing | zav |  |
| 14 | C | follows caregiver | same thing | this |  |
| 15 | B | long step left | same thing | next |  |
| 16 |  |  |  | before | question |
| 17 |  |  |  | rudd | question |
| 18 |  |  |  | zav | **answer** |
| 19 |  |  |  | before | question |
| 20 |  |  |  | zav | question |
| 21 |  |  |  | wug | **answer** |
| 22 |  |  |  | next | question |
| 23 |  |  |  | zav | question |
| 24 |  |  |  | rudd | **answer** |
| 25 |  |  |  | before | question |
| 26 |  |  |  | rudd | question |
| 27 |  |  |  | zav | **answer** |
| 28 |  |  |  | before | question |
| 29 |  |  |  | gorp | question |
| 30 |  |  |  | blick | **answer** |

## A row, full

The caregiver sometimes names a neighbour of the object the learner sees. Here one object is also removed.

Really there: A = blick, B = rudd, C = fep, D = vash, E = niz, F = wug, G = gorp, H = zav, I = sull

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | E | jumps | same thing | niz |  |
| 2 | D | moves left | same thing | vash |  |
| 3 | C | moves left | 1 to the left | rudd |  |
| 4 | B | long step left | 1 to the right | fep |  |
| 5 | A | moves left | same thing | blick |  |
| 6 | D | jumps | same thing | vash |  |
| 7 | E | moves right | same thing | niz |  |
| 8 | F | moves right | same thing | wug |  |
| 9 | G | moves right | same thing | gorp |  |
| 10 | H | long step right | same thing | zav |  |
| 11 | I | moves right | same thing | sull |  |
| 12 | B | (it is removed) |  |  |  |
| 13 | E | follows caregiver | same thing | this |  |
| 14 | D | moves left | same thing | next |  |
| 15 |  |  |  | next | question |
| 16 |  |  |  | fep | question |
| 17 |  |  |  | blick | **answer** |
| 18 | D | follows caregiver | same thing | this |  |
| 19 | D |  | same thing | is | question |
| 20 |  |  |  | vash | **answer** |
| 21 |  |  |  | before | question |
| 22 |  |  |  | fep | question |
| 23 |  |  |  | vash | **answer** |
| 24 |  |  |  | next to | question |
| 25 |  |  |  | blick | question |
| 26 |  |  |  | fep | **answer** |
| 27 |  |  |  | next to | question |
| 28 |  |  |  | zav | question |
| 29 |  |  |  | gorp | **answer** (also right: sull) |

## Two rows

Two rows, with questions about one of them.

Really there: A = niz, B = zav, C = tolk, D = rudd, E = gorp / F = dax, G = keet, H = pim, I = fep

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | C | jumps | same thing | tolk |  |
| 2 | B | moves left | same thing | zav |  |
| 3 | A | moves left | same thing | niz |  |
| 4 | E | jumps | same thing | gorp |  |
| 5 | D | moves left | same thing | rudd |  |
| 6 | C | moves left | same thing | tolk |  |
| 7 |  | goes to other row |  |  |  |
| 8 | I | jumps | 1 to the left | pim |  |
| 9 | H | long step left | same thing | pim |  |
| 10 | H | jumps | 1 to the right | fep |  |
| 11 | G | moves left | same thing | keet |  |
| 12 | F | moves left | same thing | dax |  |
| 13 | G | follows caregiver | same thing | this |  |
| 14 | H | moves right | same thing | next |  |
| 15 |  |  |  | after | question |
| 16 |  |  |  | pim | question |
| 17 |  |  |  | fep | **answer** |
| 18 |  |  |  | previous | question |
| 19 |  |  |  | pim | question |
| 20 |  |  |  | keet | **answer** |
| 21 |  |  |  | next to | question |
| 22 |  |  |  | fep | question |
| 23 |  |  |  | pim | **answer** |
| 24 | I | follows caregiver | same thing | this |  |
| 25 |  |  |  | fep | **answer** |
| 26 | G | follows caregiver | same thing | this |  |
| 27 |  |  |  | is | question |
| 28 |  |  |  | keet | **answer** |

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

Really there: A = blick, B = toma, C = wug, D = mib, E = vash, F = sull, G = lorp

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | A | follows caregiver | same thing | blick |  |
| 2 | B | follows caregiver | same thing | toma |  |
| 3 | C | follows caregiver | same thing | wug |  |
| 4 | D | follows caregiver | same thing | mib |  |
| 5 | E | follows caregiver | same thing | vash |  |
| 6 | F | follows caregiver | same thing | sull |  |
| 7 | G | follows caregiver | same thing | lorp |  |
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
| 19 | E | (it is removed) |  |  |  |
| 20 |  |  |  | mib | question |
| 21 |  |  |  | is | question |
| 22 |  |  |  | four | **answer** |
| 23 |  |  |  | lorp | question |
| 24 |  |  |  | is | question |
| 25 |  |  |  | six | **answer** |
| 26 |  |  |  | blick | question |
| 27 |  |  |  | is | question |
| 28 |  |  |  | one | **answer** |

## Counting a row, view stated

Only in conditions with counted rows.

Really there: A = blick, B = mib, C = vash, D = toma, E = dax, F = sull, G = tolk, H = rudd, I = zav, J = gorp

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | A | jumps | same thing | blick |  |
| 2 | B | long step right | same thing | mib |  |
| 3 | C | moves right | same thing | vash |  |
| 4 | D | long step right | same thing | toma |  |
| 5 | E | long step right | same thing | dax |  |
| 6 | F | moves right | same thing | sull |  |
| 7 | J | jumps | same thing | gorp |  |
| 8 | I | moves left | same thing | zav |  |
| 9 | H | moves left | same thing | rudd |  |
| 10 | G | long step left | same thing | tolk |  |
| 11 | F | moves left | same thing | sull |  |
| 12 |  |  | whole scene | this |  |
| 13 |  |  |  | is |  |
| 14 |  |  |  | count |  |
| 15 | J | follows caregiver | same thing | start |  |
| 16 |  |  |  | dax | question |
| 17 |  |  |  | is | question |
| 18 |  |  |  | six | **answer** |
| 19 |  |  |  | next | question |
| 20 |  |  |  | sull | question |
| 21 |  |  |  | dax | **answer** |
| 22 |  |  |  | after | question |
| 23 |  |  |  | gorp | question |
| 24 |  |  |  | zav | **answer** |
| 25 |  |  |  | gorp | question |
| 26 |  |  |  | is | question |
| 27 |  |  |  | one | **answer** |
| 28 |  |  |  | before | question |
| 29 |  |  |  | zav | question |
| 30 |  |  |  | gorp | **answer** |

## Counting a row, view shown

Only in conditions with counted rows.

Really there: A = pim, B = dax, C = toma, D = keet, E = mib, F = lorp, G = tolk, H = sull, I = zav

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | H | jumps | same thing | sull |  |
| 2 | G | moves left | same thing | tolk |  |
| 3 | F | moves left | same thing | lorp |  |
| 4 | E | long step left | same thing | mib |  |
| 5 | D | moves left | same thing | keet |  |
| 6 | C | moves left | same thing | toma |  |
| 7 | B | long step left | same thing | dax |  |
| 8 | A | moves left | same thing | pim |  |
| 9 | I | jumps | 1 to the left | sull |  |
| 10 | H | long step left | 1 to the right | zav |  |
| 11 | A | follows caregiver | same thing | one |  |
| 12 | B | moves right | same thing | two |  |
| 13 |  |  |  | six | question |
| 14 |  |  |  | before | question |
| 15 |  |  |  | zav | question |
| 16 |  |  |  | toma | **answer** |
| 17 |  |  |  | two | question |
| 18 |  |  |  | before | question |
| 19 |  |  |  | sull | question |
| 20 |  |  |  | lorp | **answer** |
| 21 |  |  |  | tolk | question |
| 22 |  |  |  | is | question |
| 23 |  |  |  | seven | **answer** |
| 24 |  |  |  | seven | question |
| 25 |  |  |  | after | question |
| 26 |  |  |  | pim | question |
| 27 |  |  |  | sull | **answer** |
| 28 |  |  |  | five | question |
| 29 |  |  |  | before | question |
| 30 |  |  |  | sull | question |
| 31 |  |  |  | toma | **answer** |

## Counting a row, scrambled control

Numbers after the first object are random. "Next" still follows the row.

Really there: A = pim, B = dax, C = toma, D = keet, E = mib, F = lorp, G = tolk, H = sull, I = zav

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | H | jumps | same thing | sull |  |
| 2 | G | moves left | same thing | tolk |  |
| 3 | F | moves left | same thing | lorp |  |
| 4 | E | long step left | same thing | mib |  |
| 5 | D | moves left | same thing | keet |  |
| 6 | C | moves left | same thing | toma |  |
| 7 | B | long step left | same thing | dax |  |
| 8 | A | moves left | same thing | pim |  |
| 9 | I | jumps | 1 to the left | sull |  |
| 10 | H | long step left | 1 to the right | zav |  |
| 11 |  |  | whole scene | this |  |
| 12 |  |  |  | is |  |
| 13 |  |  |  | count |  |
| 14 | A | follows caregiver | same thing | start |  |
| 15 |  |  |  | pim | question |
| 16 |  |  |  | is | question |
| 17 |  |  |  | one | **answer** |
| 18 |  |  |  | dax | question |
| 19 |  |  |  | is | question |
| 20 |  |  |  | eight | **answer** |
| 21 |  |  |  | before | question |
| 22 |  |  |  | toma | question |
| 23 |  |  |  | dax | **answer** |
| 24 |  |  |  | one | question |
| 25 |  |  |  | after | question |
| 26 |  |  |  | zav | question |
| 27 |  |  |  | tolk | **answer** |
| 28 |  |  |  | previous | question |
| 29 |  |  |  | keet | question |
| 30 |  |  |  | toma | **answer** |

# Test scenes

Only the last answer is scored. All of these use rows of six; the real tests use five to twelve.

## Position, view stated

What number is this object?

Really there: A = pim, B = dax, C = toma, D = keet, E = mib, F = lorp

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | C | jumps | 1 to the left | dax |  |
| 2 | B | long step left | same thing | dax |  |
| 3 | A | long step left | same thing | pim |  |
| 4 | C | jumps | same thing | toma |  |
| 5 | D | moves right | 1 to the right | mib |  |
| 6 | E | long step right | 1 to the left | keet |  |
| 7 | F | moves right | same thing | lorp |  |
| 8 |  |  | whole scene | this |  |
| 9 |  |  |  | is |  |
| 10 |  |  |  | count |  |
| 11 | F | follows caregiver | same thing | start |  |
| 12 |  |  |  | keet | question |
| 13 |  |  |  | is | question |
| 14 |  |  |  | three | **answer** |

## Distance, view stated

The same row, counted from each end. Both answers must be right.

**Counted from one end.**

Really there: A = pim, B = dax, C = toma, D = keet, E = mib, F = lorp

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | E | jumps | same thing | mib |  |
| 2 | F | moves right | same thing | lorp |  |
| 3 | A | jumps | same thing | pim |  |
| 4 | B | moves right | same thing | dax |  |
| 5 | C | moves right | same thing | toma |  |
| 6 | D | moves right | same thing | keet |  |
| 7 | E | moves right | 1 to the left | keet |  |
| 8 |  |  | whole scene | this |  |
| 9 |  |  |  | is |  |
| 10 |  |  |  | count |  |
| 11 | F | follows caregiver | same thing | start |  |
| 12 |  |  |  | two | question |
| 13 |  |  |  | before | question |
| 14 |  |  |  | keet | question |
| 15 |  |  |  | lorp | **answer** |

**Counted from the other end.**

Really there: A = pim, B = dax, C = toma, D = keet, E = mib, F = lorp

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | E | jumps | same thing | mib |  |
| 2 | F | moves right | same thing | lorp |  |
| 3 | A | jumps | same thing | pim |  |
| 4 | B | moves right | same thing | dax |  |
| 5 | C | moves right | same thing | toma |  |
| 6 | D | moves right | same thing | keet |  |
| 7 | E | moves right | 1 to the left | keet |  |
| 8 |  |  | whole scene | this |  |
| 9 |  |  |  | is |  |
| 10 |  |  |  | count |  |
| 11 | A | follows caregiver | same thing | start |  |
| 12 |  |  |  | two | question |
| 13 |  |  |  | before | question |
| 14 |  |  |  | keet | question |
| 15 |  |  |  | dax | **answer** |

## Reversal, view shown

The same row, counted from each end. Both answers must be right.

**Counted from one end.**

Really there: A = pim, B = dax, C = toma, D = keet, E = mib, F = lorp

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | D | jumps | same thing | keet |  |
| 2 | C | moves left | same thing | toma |  |
| 3 | B | moves left | same thing | dax |  |
| 4 | A | long step left | same thing | pim |  |
| 5 | C | jumps | same thing | toma |  |
| 6 | D | moves right | 1 to the right | mib |  |
| 7 | E | moves right | 1 to the right | lorp |  |
| 8 | F | moves right | same thing | lorp |  |
| 9 | F | follows caregiver | same thing | one |  |
| 10 | E | moves left | same thing | two |  |
| 11 |  |  |  | toma | question |
| 12 |  |  |  | is | question |
| 13 |  |  |  | four | **answer** |

**Counted from the other end.**

Really there: A = pim, B = dax, C = toma, D = keet, E = mib, F = lorp

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | D | jumps | same thing | keet |  |
| 2 | C | moves left | same thing | toma |  |
| 3 | B | moves left | same thing | dax |  |
| 4 | A | long step left | same thing | pim |  |
| 5 | C | jumps | same thing | toma |  |
| 6 | D | moves right | 1 to the right | mib |  |
| 7 | E | moves right | 1 to the right | lorp |  |
| 8 | F | moves right | same thing | lorp |  |
| 9 | A | follows caregiver | same thing | one |  |
| 10 | B | long step right | same thing | two |  |
| 11 |  |  |  | toma | question |
| 12 |  |  |  | is | question |
| 13 |  |  |  | three | **answer** |

## Row spread or squeezed, view stated

The spacing changes after the count is given. No number should change.

Really there: A = pim, B = dax, C = toma, D = keet, E = mib, F = lorp

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | C | jumps | 1 to the left | dax |  |
| 2 | B | long step left | same thing | dax |  |
| 3 | A | long step left | same thing | pim |  |
| 4 | C | jumps | same thing | toma |  |
| 5 | D | moves right | 1 to the right | mib |  |
| 6 | E | long step right | 1 to the left | keet |  |
| 7 | F | moves right | same thing | lorp |  |
| 8 |  |  | whole scene | this |  |
| 9 |  |  |  | is |  |
| 10 |  |  |  | count |  |
| 11 | F | follows caregiver | same thing | start |  |
| 12 |  | (things are moved) | whole scene |  |  |
| 13 | D | jumps | same thing | keet |  |
| 14 | E | long step right | same thing | mib |  |
| 15 | F | long step right | same thing | lorp |  |
| 16 |  |  |  | toma | question |
| 17 |  |  |  | is | question |
| 18 |  |  |  | four | **answer** |

## Unasked change, view stated

An object is removed after the count is given. Nobody says that any number has changed.

Really there: A = pim, B = dax, C = toma, D = keet, E = mib, F = lorp

| Moment | Sees | Own movement | Caregiver attends to | Hears | |
|---|---|---|---|---|---|
| 1 | C | jumps | 1 to the left | dax |  |
| 2 | B | long step left | same thing | dax |  |
| 3 | A | long step left | same thing | pim |  |
| 4 | C | jumps | same thing | toma |  |
| 5 | D | moves right | 1 to the right | mib |  |
| 6 | E | long step right | 1 to the left | keet |  |
| 7 | F | moves right | same thing | lorp |  |
| 8 |  |  | whole scene | this |  |
| 9 |  |  |  | is |  |
| 10 |  |  |  | count |  |
| 11 | F | follows caregiver | same thing | start |  |
| 12 | E | (it is removed) |  |  |  |
| 13 |  |  |  | pim | question |
| 14 |  |  |  | is | question |
| 15 |  |  |  | five | **answer** |
