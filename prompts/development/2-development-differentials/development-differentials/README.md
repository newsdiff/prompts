# development-differentials

**What it decides.** Where the outlets that report one development leave their readers with different understandings of what happened, who is responsible or how to judge it; and the development's summary.

**Where it stands.** The one prompt of the workflow [2. Development differentials](../workflow.yaml), which follows the ledger. One call for a development, on all its outlets together. It is given no article: it reads the [ledger](../../../../docs/ledger-layout.md), where every outlet's answers and positions stand side by side, each with the sentence that carries it. On an update it is given the part of the ledger that changed, the differences as they stand and the summary as published.

**Tier.** Judgement. It reads no raw article.

The files of this folder are explained in [Prompt folder](../../../../docs/formats.md#a-prompt-folder).

`prompt.md`: the last section says what an update is given and what it returns.

Both forms are given the same text: [newsdiff.io](https://newsdiff.io)'s [house style](https://github.com/newsdiff/skills/blob/newsdiff-writing--v1.0.0/skills/house-style/SKILL.md), which stands once for every step that writes for a reader, then `prompt.md`. The answer has two kinds of difference: answers that cannot both be true (`contradictions`), and one matter told so that readers judge it differently (`framing`).

## When an answer is right

What a real difference is stands in this prompt and in [`development-review`](../../3-development-review/development-review/README.md), each in its own words, because each model is given one prompt alone. A change to what counts as a difference is made in both, here first.

- **An answer with no difference is a complete answer.** Most cases of the pack ask for exactly that.
- A difference is one between outlets, not between the people in the news whom every outlet quotes.
- Each side rests on statements that the ledger holds and that say what the side says.
- The groups are whichever outlets tell it alike. Two outlets of one country that disagree are a difference like any other.
- On an update, a difference stands as it is unless a changed statement gives a reason to touch it.

Known issues, and what is still to change: [open-points.md](open-points.md).

## Versions

| Version | What changed | Packs |
|---|---|---|
| 1 | The first text in this project | new 11 of 11 (11–11 over the draws), update 6 of 6 (6–6) |
| 2 | The reasons for each change on an update are gone, and withdrawn differences are a list of names | new 11 of 11 (11–11 over the draws), update 6 of 6 (6–6) |
| 3 | The list of questions on which all agree is gone: nothing used it | new 11 of 11 (11–11 over the draws), update 6 of 6 (6–6) |
| 4 | An update is given the summary as published, and keeps its words where they still hold | new 11 of 11 (10–11 over the draws), update 6 of 7 (6–6); the case that fails is new with this version |
| 5 | The questions are read from the ledger alone, and the statements that are new, changed or gone stand in one object | Default line-up: new 11 of 11 (11–11 over the draws), update 6 of 7 (6–6); the same case fails. Second line-up of `lineup.yaml`: new 11 of 11 (10–11), update 6 of 7 (6–6). Local line-up: new 4 of 11 (4–5), update 1 of 7 (0–2) |
| 6 | The sentence on international English that stood before the house style is gone: the house style says it | Default line-up: new 10 of 10 (9–10 over the draws), update 6 of 6 (6–6). Second line-up of `lineup.yaml`: new 9 of 10 (9–10), update 6 of 6 (6–6); `silent-outlet-given-a-side` passed 1 draw of 3 (2 before). Local line-up: new 4 of 10 (3–5), update 3 of 6 (2–3) |
| 7 | The words of the text are those of the fields and pages. The [house style](https://github.com/newsdiff/skills/blob/newsdiff-writing--v1.0.0/skills/house-style/SKILL.md) is that of `newsdiff-writing` 1.0.0, which holds only rules for any news text; what holds for this prompt alone stands in its own text: how a claim, an aspect and a note are worded, and whom the summary names | Default line-up: new 10 of 10 (10–10 over the draws), update 6 of 6 (6–6). The two other line-ups are not measured on this version |
| 8 | One position is one side, whether an outlet states it, gives it in somebody's words or adds a word of doubt. A thing stated as fact is a difference against what others say is not established or give a reason to doubt | Default line-up: new 21 of 21 (21–21 over the draws), update 8 of 8 (8–8). The two other line-ups are not measured on this version |
| 9 | There are two kinds of difference. A matter that only some outlets carry is not a difference by that alone | Default line-up: new 24 of 24 (24–24 over the draws), update 8 of 8 (8–8). The two other line-ups are not measured on this version |
| 10 | That groups which differ only in detail are no difference stands in the row on groups that say the same thing | Default line-up: new 24 of 24 (24–24 over the draws), update 8 of 8 (8–8). The two other line-ups are not measured on this version |
