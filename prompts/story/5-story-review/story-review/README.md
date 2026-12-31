# story-review

**What it decides.** Which faults stand in the draft of a story or of its developments, the smallest correction for each, and a verdict on the story and on each development in scope: `clean`, `edited` or `hold`.

**Where it stands.** The one prompt of the workflow [5. Story review](../workflow.yaml), which follows the story differentials. One call for a story, also for a story of one development, whose own texts are empty. It writes no new text: it corrects a passage, removes one, removes a difference, a side or a quotation, or takes a development out of the story.

**Tier.** Judgement. It reads no article. It is given the texts, the differences with their quoted sentences, the other stories of the same story line, and what the fixed checks against the articles found.

The files of this folder are explained in [Prompt folder](../../../../docs/formats.md#a-prompt-folder).

The prompt is given [newsdiff.io](https://newsdiff.io)'s [house style](https://github.com/newsdiff/skills/blob/newsdiff-writing--v1.0.0/skills/house-style/SKILL.md), then `prompt.md`, because a correction follows the house style.

There is one form. A story reviewed before differs only in which developments are in scope.

## How a passage is named

| `field` | `difference` | `side` | `quote_from` | What is corrected |
|---|---|---|---|---|
| `title`, `summary` | empty | -1 | empty | the text |
| `differential` | `d1` | 0, 1, … | empty | the claim of that side; with `remove`, the side |
| `differential` | `d1` | -1 | empty | the aspect of a framing difference; with `remove`, the whole difference |
| `differential` | empty | -1 | `1.p1` | the quoted sentence or its English; with `remove`, the quotation |
| `membership` | empty | -1 | empty | the development leaves the story |

`before` must stand exactly once in that text. Quotation marks and apostrophes count as alike, and the workflow's rule then sets `before` to the draft's own characters. Where a long story leaves the original sentence out, the passage of the check finding that is answered stands for it.

## When an answer is right

- A sound text comes back untouched. An answer without a finding is a complete result.
- No difference is asked for. The prompt still has a story without one recorded as `thin`, with the action `none`: nothing is corrected, and the verdict does not change.
- A difference that is none is removed; a subtle one that is real stays.
- Every check finding is answered once: with a correction, or with the reason the check was wrong.
- A development out of scope is read and never corrected.

Known issues, and what is still to change: [open-points.md](open-points.md).

## Versions

| Version | What changed | Packs |
|---|---|---|
| 1 | The instructions already in use, moved | Default line-up: 15 of 16 (15–15 over the draws). Second line-up of `lineup.yaml`: 15 of 16 (14–15). Local line-up: 4 of 16 (4–6) |
| 2 | The sentence on international English that stood before the house style is gone: the house style says it | Default line-up: 17 of 17 (17–17 over the draws). The two others are measured on the 16 cases the pack held before. Second line-up of `lineup.yaml`: 16 of 16 (16–16). Local line-up: 7 of 16 (5–7) |
| 3 | The words of the text are those of the fields and pages. The [house style](https://github.com/newsdiff/skills/blob/newsdiff-writing--v1.0.0/skills/house-style/SKILL.md) is that of `newsdiff-writing` 1.0.0, which holds only rules for any news text; what holds for this prompt alone stands in its own text. `trivia` is a detail that is no part of the event, its causes, its effects or the response to it | Default line-up: 24 of 24 (24–24 over the draws). The two other line-ups are not measured on this version |
| 4 | Two kinds of a development's difference are judged | Default line-up: 24 of 24 (24–24 over the draws). The two other line-ups are not measured on this version |
