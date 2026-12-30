*This page is written by `cheapshot test --write` from the files of this folder. Change those, not this page.*

# 2-development-differentials

The summary of the development, and where the outlets leave their readers with different understandings of it.

The comparison reads the ledger, where every outlet's statements stand side by side, and never an article.
In the tests 3.q1a is outlet 3's answer a to question 1, and 3.p1 its first position.
A difference has sides: each is what one group of outlets says, and names the statements it rests on.
A difference is named d1, d2 and so on for the life of the development. A kept one that the comparison
neither revises nor withdraws stays word for word.
The fixed rules are tested in [test_development_differentials.py](../../../tests/rules/test_development_differentials.py).
Every outlet, person, place and country code (XA, XB) in the tests is invented.

## 1. Carry out what an editor removed or held back by hand

A fixed rule.

- Reads: `differences`, `decided_by_hand`
- Writes: `differences`

> What an editor removed by hand stays removed, and what an editor held back stays held back.

## 2. Find where the outlets differ

A model, by the prompt [development-differentials](development-differentials/), only when there is no summary yet, or a statement is new, changed, or gone from a kept difference.

- Reads: `title`, `first_day`, `last_day`, `event_questions`, `outlets_counted`, `glossary`, `ledger`, `summary`, `differences`
- Writes: `comparison`

What it is given:

> The prompt that compares outlets is given all they say or, later on, what changed and the differences so far, also one that is held back and a side the review rejected.

The model's answer is held to these fixed rules:

> Every statement a side rests on is a line of the ledger the prompt was given or, on an update, one that a difference it was given rests on; none is one the outlets no longer make.

> No difference is named twice among those withdrawn.

> A summary is about 100 words and may be longer for a point the reader needs. Only one of more than 200 is sent back.

## 3. Bring the summary and the list of differences up to date

A fixed rule.

- Reads: `comparison`, `ledger`, `differences`, `decided_by_hand`, `next_difference`, `summary`, `quality_flags`
- Writes: `differences`, `next_difference`, `summary`, `quality_flags`

> New differences are added, revised ones are reworded and withdrawn ones go. A difference the comparison does not mention stays word for word, unless the outlets no longer say what it rests on; when that costs it a side readers were shown, or the outlets' own voice on one, it is judged again. Dates in new text are written day first.
