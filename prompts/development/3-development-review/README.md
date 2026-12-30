*This page is written by `cheapshot test --write` from the files of this folder. Change those, not this page.*

# 3-development-review

Whether each shown difference not yet judged is sound, weak or wrong.

A difference is sound when it is real and correctly formed. It is weak when it is real, but not one
a reader would remember. It is wrong when it is no difference between the outlets.
A sound difference stays shown to readers; a weak or wrong one is held back and kept on record
with the reason. A side the review rejects stays on record in its difference and is not shown.
A verdict stands until the comparison revises the difference.
The fixed rules are tested in [test_development_review.py](../../../tests/rules/test_development_review.py).
Every outlet, person, place and country code (XA, XB) in the tests is invented.

## 1. Judge if each difference is real

A model, by the prompt [development-review](development-review/), only when at least one shown difference has no verdict.

- Reads: `title`, `summary`, `outlets`, `ledger`, `differences`
- Writes: `review`

What it is given:

> The prompt that judges is given each shown difference not yet judged, with who says each side and in which words.

The model's answer is held to these fixed rules:

> A side is rejected on a sound difference only where the outlets tell one matter differently, and only when it is there, is named once and leaves two. On a difference that is not sound, which is held back whole, what is rejected is recorded and not looked at.

## 2. Record the verdicts, hold back what was not judged sound and the rejected sides

A fixed rule.

- Reads: `review`, `differences`
- Writes: `differences`

> A difference the review does not find sound is held back whole. A side it rejects on a sound one is held back alone: it stays in the difference, named in rejected_sides, and is shown again when it is taken out of that list.

## 3. Give each side its outlets, its articles and any quoted sentence, and note if all outlets are of one country

A fixed rule.

- Reads: `outlets`, `ledger`, `differences`
- Writes: `differences`, `quotations`, `single_country`

> Each side gets its outlets, its articles and, where one of its own statements has a sentence to show a reader, its quoted sentence. So does a side that is not shown, a rejected one too, so that nothing is missing when an editor restores it. It is noted if all outlets are of one country.
