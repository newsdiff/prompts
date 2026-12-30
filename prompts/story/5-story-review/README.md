*This page is written by `cheapshot test --write` from the files of this folder. Change those, not this page.*

# 5-story-review

Which faults stand in the story or its developments, the smallest correction for each, and the verdicts.

A development is one piece of news inside 48 hours; a story is one or more developments. The review reads
the whole draft of a story: its own texts, the texts and the differences of every development in scope, and
what the fixed checks against the articles found. A development out of scope was reviewed before and has not
changed since: it is context, and is marked "unchanged" in place of a verdict. A story of one development has
no text of its own. A text is clean when nothing in it is corrected, edited when something is, and on hold when
a fault is left for an editor to repair. A draft without a fault comes back untouched, and that is a complete
result. In the tests a difference is named d1, d2 and so on within its development, and a quotation by its
statement: 1.p1 is the first position of outlet 1.
The fixed rules are tested in [test_story_review.py](../../../tests/rules/test_story_review.py).
Every outlet, person, place and country code (XA, XB) in the tests is invented.

## 1. Correct what is wrong in the story

A model, by the prompt [story-review](story-review/).

- Reads: `outlets`, `glossary`, `story`, `developments`, `sibling_stories`, `check_findings`, `removed_developments`, `note_from_desk`
- Writes: `raw_review`

What it is given:

> The prompt is given the story's own texts without its turns; each development's texts and the number of its articles, and of one in scope also its quality flags, its shown differences and the sentences those quote; and, as they were handed in, the outlets, the spelling of names, the sibling stories, what the fixed checks found, the removed developments and the editor's note. A side is counted among those the prompt is given. A finding of the checks on a development out of scope, a difference not shown or a rejected side stops the run.

The model's answer is held to these fixed rules:

> Every finding is on a text of the story or of a development in scope and names a difference, a side or a quotation that is there; its class, its action and the stage that made the fault are ones the prompt has, and go together. Every correction can be made: it changes something, the words it replaces are found exactly once, or are one whole field of what is removed, no two corrections touch the same words, and none changes what another removes.

> The verdict of the story and of each development, clean, edited or on hold, follows from what was found in it. A finding that holds a development holds the story too, and a story says why it is on hold, and only then.

## 2. Set each correction's "before" text to the exact characters of the draft, and mark developments out of scope unchanged

A fixed rule.

- Reads: `story`, `developments`, `check_findings`, `raw_review`
- Writes: `story_verdict`, `development_verdicts`, `review_findings`

> The words a correction replaces, its "before", are set to the exact characters of the draft, and a side is counted among all the sides the difference has, also the rejected ones the prompt was not given. The verdicts are put in the order of the developments, and one that was out of scope is marked "unchanged".
