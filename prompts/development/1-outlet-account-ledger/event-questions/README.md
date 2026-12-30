# event-questions

**What it decides.** On which questions the slant of the outlets shows in one development, and which distinct answers an outlet could give to each, under letters. With them it writes what happened, in a few plain sentences.

**Where it stands.** The first prompt of the workflow [1. Outlet account ledger](../workflow.yaml). `outlet-account` then reads every outlet's articles against these questions: an answer that is not among the options can only be recorded in other words, and a matter no question asks has no answer to stand beside another outlet's.

**Tier.** Judgement. It reads no article: it is given headlines and short summaries, both in English whatever the article's language.

The files of this folder are explained in [Prompt folder](../../../../docs/formats.md#a-prompt-folder).

There is one form, `new`: a first set of questions, from the summary of every article of each outlet.

## When an answer is right

- Every question is one that two outlets could answer differently, leaving their readers judging the event differently. A count, an hour, a place is none.
- A question is put in words that no side would refuse.
- Every distinct answer in the summaries is an option, each makes one claim, and the options of one question exclude one another.
- An option is what a reader is told. That an outlet says nothing, or says it on somebody's word, is no option.

Known issues, and what is still to change: [open-points.md](open-points.md).

## Versions

| Version | What changed | Packs |
|---|---|---|
| 1 | The first text in this project | new 8 of 8 (8–8 over the draws), update 4 of 4 (4–4) |
| 2 | The paragraph on a retry for options that may hold two claims is gone: nothing sends such a retry | new 8 of 8 (8–8 over the draws), update 4 of 4 (4–4) |
| 3 | A first set of questions is given every article of each outlet, not a sample | new 8 of 8 (8–8 over the draws), update 4 of 4 (4–4) |
| 4 | The articles stand in one list, each naming its outlet by number | new 8 of 8 (8–8 over the draws), update 4 of 4 (4–4) |
| 5 | No second call after the outlets are read: what they said outside the questions, and its filing, are gone | Default line-up: 7 of 7 (7–7 over the draws). Second line-up of `lineup.yaml`: 7 of 7 (6–7). Local line-up: 5 of 7 (5–5) |
| 6 | The words of the text are those of the fields and pages | Default line-up: 7 of 7 (7–7 over the draws). The two other line-ups are not measured on this version |
