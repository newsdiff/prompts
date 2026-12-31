# story-differentials

**What it decides.** The text of a story of two or more developments: its title, its turns, its summary; the differences between outlets that run across its developments; and the pins, the few differences a reader is shown first.

**Where it stands.** The one prompt of the workflow [4. Story differentials](../workflow.yaml). One call for a story. It is given its developments' titles, summaries, shown differences and the sentences those quote, and no article. When the story is already published it is also given the published texts and what the update did to each development.

**Tier.** Judgement. It reads no raw article.

The files of this folder are explained in [Prompt folder](../../../../docs/formats.md#a-prompt-folder).

`prompt.md`: the section "Update of a published story" says what an update keeps and what it changes.

Both forms are given the same text: [newsdiff.io](https://newsdiff.io)'s [house style](https://github.com/newsdiff/skills/blob/newsdiff-writing--v1.0.0/skills/house-style/SKILL.md), then `prompt.md`.

## When an answer is right

- **An answer with no difference and no pin is a complete answer.** No check asks for either.
- A story-level difference runs through several developments. One that lives in a single development stays there; when a reader of the story should not miss it, it is pinned, never copied.
- How much a group of outlets covers is no difference. Neither is a detail one outlet has in one development and others have in the next.
- A turn is an act or a decision. A development in which people only speak adds none.
- On an update, a published title, sentence or difference that no new or changed development puts in question stands word for word.
- The summary tells the event. How it was reported is told by the differences.

Known issues, and what is still to change: [open-points.md](open-points.md).

## Versions

| Version | What changed | Packs |
|---|---|---|
| 1 | The instructions already in use, moved: the names of the fields changed, and what the shape of the answer forces | Default line-up: new 10 of 10 (10–10 over the draws), update 5 of 5 (5–5). Second line-up of `lineup.yaml`: new 10 of 10 (10–10), update 5 of 5 (5–5). Local line-up: new 4 of 10 (3–4), update 1 of 5 (1–1) |
| 2 | The sentence on international English that stood before the house style is gone: the house style says it | Default line-up: new 10 of 10 (10–10 over the draws), update 4 of 4 (4–4). Second line-up of `lineup.yaml`: new 10 of 10 (9–10), update 4 of 4 (4–4). Local line-up: new 2 of 10 (1–2), update 0 of 4 (0–0) |
| 3 | The words of the text are those of the fields and pages. The [house style](https://github.com/newsdiff/skills/blob/newsdiff-writing--v1.0.0/skills/house-style/SKILL.md) is that of `newsdiff-writing` 1.0.0, which holds only rules for any news text; what holds for this prompt alone stands in its own text: how a claim, an aspect and a note are worded, when the summary names an outlet, and how long it may be | Default line-up: new 10 of 10 (10–10 over the draws), update 4 of 4 (4–4). The two other line-ups are not measured on this version |
| 4 | A development comes with two kinds of difference | Default line-up: new 8 of 8 (8–8 over the draws), update 4 of 4 (4–4). The two other line-ups are not measured on this version |
