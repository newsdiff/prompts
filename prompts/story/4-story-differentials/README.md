*This page is written by `cheapshot test --write` from the files of this folder. Change those, not this page.*

# 4-story-differentials

The story's title, turns, summary, the differences that run across developments, and the pins.

A development is one piece of news inside 48 hours; a story is the developments of one
event, in their order. This workflow is only for a story of two or more.
A turn is an act or a decision that changed the story's course. The story is written from its
developments' summaries and shown differences, never from an article. A pin marks the few
differences a reader is shown first; no pin is a complete result, and so is no difference.
When a published story gains or changes a development, what the change does not touch stays
word for word. In the tests a quoted sentence is named by its development and its
statement: 4.p1 is the first position of outlet 4.
The fixed rules are tested in [test_story_differentials.py](../../../tests/rules/test_story_differentials.py).
Every outlet, person, place and country code (XA, XB) in the tests is invented.

## 1. Write the story and its differences

A model, by the prompt [story-differentials](story-differentials/).

- Reads: `outlets`, `glossary`, `developments`, `published`, `removed_developments`
- Writes: `draft`

What it is given:

> The prompt is given the outlets, the spelling of names and the story's developments, each with its shown differences, whether each is pinned, and the sentences those quote, always with their English; for a published story also its published texts, what has changed in each development, and which were removed. A story of fewer than two developments is refused, and so is a pin on a difference that is not shown.

The model's answer is held to these fixed rules:

> The sentence a side quotes is one the development shows now, from an article the side names. One that only the published story still quotes is sent back.

## 2. Keep unchanged published text word for word, write new dates day first, attach the quoted sentences

A fixed rule.

- Reads: `developments`, `published`, `draft`
- Writes: `story`, `development_pins`, `pins_withheld`, `changes`

> Published text that stands unchanged stays word for word, dates in new text are written day first, and each quoted sentence is attached: that of a side kept with its words and its quotation as it was published, with any correction made to it, every other from its development. One its development no longer shows stops the run.
