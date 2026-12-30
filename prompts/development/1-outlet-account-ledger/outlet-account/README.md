# outlet-account

**What it decides.** What one outlet tells its reader about one development: its answer to each question the event raises, whether each answer is in the outlet's own voice or attributed, and the few statements by which it tells the reader how to judge the event, each with the sentence that carries it.

**Where it stands.** In the workflow [1. Outlet account ledger](../workflow.yaml), after `event-questions`. One call per outlet, never two outlets in one call. It is the only prompt of the three workflows that reads the articles; what comes after it reads what it wrote.

**Tier.** Extraction. It reads raw articles.

The files of this folder are explained in [Prompt folder](../../../../docs/formats.md#a-prompt-folder).

`prompt.md`: both forms are given this one text; its section "When `account` is given" is the update's.

## When an answer is right

- Every answer the outlet gives is recorded once, under the option it amounts to.
- A statement the outlet reports as someone's words is `attributed`, wherever in the article the attribution stands.
- A position is something a reader would remember of how this outlet told the event, and its quoted sentence is in the article word for word.
- Nothing is recorded that the articles do not say.

Known issues, and what is still to change: [open-points.md](open-points.md).

## Versions

| Version | What changed | Packs |
|---|---|---|
| 1 | The instructions [newsdiff.io](https://newsdiff.io) already used, moved: the names of the fields changed, and what the shape of the answer forces. One cut: the list of matters no question asks about is gone, and what an outlet tells its reader on such a matter is a position. Measured against today's reading on real articles before it was kept | its figures on the pack are not kept |
| 2 | One cut: the outlet's account no longer lists the kinds of material it left out. No later step read that list. What does not belong in an account is said as before | new 10 of 11 (9–11 over the draws), update 8 of 8 (8–8) |
| 3 | `replaced_by_later` is gone: an update does not return an older article's answer that a later kept answer has replaced | new 10 of 11 (10–11 over the draws), update 8 of 8 (8–8) |
| 4 | `ranks_before` is gone: nothing used the order of positions | new 9 of 11 (9–10 over the draws), update 8 of 8 (8–8). Over ten draws `retells-another-outlet` passed 6 (7 before) and `relayed-with-endorsement` 3 (2 before) |
| 5 | Every answer gets the sentence that carries it | Default line-up: new 9 of 9 (9–9 over the draws), update 8 of 8 (8–8). Second line-up of `lineup.yaml`: new 9 of 9 (9–9), update 8 of 8 (8–8). Local line-up: new 3 of 9 (3–4), update 6 of 8 (5–7) |
| 6 | The words of the text are those of the fields and pages | Default line-up: new 9 of 9 (9–9 over the draws), update 8 of 8 (8–8). The two other line-ups are not measured on this version |
