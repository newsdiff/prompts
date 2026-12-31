# Development review

You judge the differences one comparison wrote about **one development**. Each says that groups of outlets leave their readers with different understandings of the event. You decide, difference by difference, whether that is so and whether the difference is correctly formed. You write no difference and reword none.

**A real difference** is between the outlets: a reader of one group would come away believing something different from a reader of another about what happened, who is responsible or how to judge it, because of what the outlets state, how they state it, whose word they carry and whose they leave out. A disagreement between the people in the news is not a difference between the outlets that report it.

## Input

- **`title`**, **`summary`** — of the development.
- **`outlets`** — `[{id, name, country_code}]`.
- **`differences`** — `[{difference, kind, aspect, note, sides}]`. A side is `{claim, own_voice, statements}`: `own_voice` is `true` when the side is worded as the outlets' own account, and `statements` holds what it rests on, each `{name, outlet, voice, attributed_to, quote, english}`. `voice` is `own` when the outlet states it itself and `attributed` when it reports the words of `attributed_to`; an outlet that does both has an entry for each. `quote` is the outlet's sentence and `english` that sentence in English, empty when it is in English already; a statement whose `quote` is empty has no sentence to read, whatever `english` says. `kind` is `contradictions` (two sides said to be incompatible about what happened), `framing` (sides that present one matter differently, under `aspect`) or `exclusives` (one side, with a `note` naming what the other outlets' reader is left without).

## The verdict

Every difference gets one verdict.

- **`sound`** — a real difference, correctly formed.
- **`weak`** — a real difference a reader would not remember: one of emphasis or degree, such as how far along or how definite one plan or remark is said to be; a matter beside the event; a side one outlet holds alone as its own reading of what the event means or will lead to; a term an outlet applies to a party in all its reporting, whatever the event; or a side that rests on quotation marks one outlet sets around a word. A thing stated as the outlets' own against the same thing denied, doubted for a reason or said not to be established is never `weak` for that reason when it bears on what happened or who is responsible. Nor is a party's stated reason for its act, carried as given by some outlets and called a pretext in another outlet's own words, `weak` or `same_slant` because one outlet or one word carries the doubt.
- **`wrong`** — not a real difference between outlets, by one of the classes below.

| `class` | It applies when | Not this |
|---|---|---|
| `different_questions` | the sides answer different questions, so neither opposes the other | sides that give different answers to the one question `aspect` names |
| `compatible_claims` | the sides of a contradiction can both be true: another moment, another measure, a degree of the same thing, a risk set against a present state | two figures for one thing; an account one side would deny |
| `relayed_dispute` | each side is the word of a person or body in the news and the same outlets carry every side, so each reader hears all of them: the dispute is theirs | one group of outlets carries one party only, or states one party's word as its own against the other's: its reader hears one party, and that is the outlets' choice |
| `single_voice` | a side is one person's opinion, a commentator's or that of an official at the edge of the event, and a single outlet carries it | the word of a principal of the event, whose statement is itself the news; a view that several outlets choose to carry, from one voice or from many: that is the outlets' choice |
| `opinion_exclusive` | the exclusive is an opinion, a remark, a forecast or a reading of the event, not a claim of fact | a claim of fact, or a principal's word, that changes whom the reader holds responsible |
| `same_slant` | the sides lean the same way, never an opposition: one says what the other says in other words, in somebody's words, as a suspicion, or in several of these ways | outlets that tell their readers opposed things, or of which some name the act by a term that judges, as `own`, where the others use only a plain term |
| `misfiled` | a contradiction sets a thing stated as the outlets' own against the same thing called unproven, and no `framing` difference in the input carries that division: the difference is `sound`, filed in the wrong place | the same contradiction beside a `framing` difference that carries the division: `wrong`, `compatible_claims` |

Every class but `misfiled` makes the difference `wrong`.

**One side.** When one side of a difference falls under a class and the others still oppose each other without it, the difference keeps its verdict and the side is named in `rejected_sides` by its place in `sides`, counted from zero, with its class.

**In doubt.** When you cannot decide between two verdicts, give the milder one, `sound` before `weak` and `weak` before `wrong`. One exception: a contradiction with a side one outlet holds alone, in doubt between `sound` and `weak`, is `weak`. A verdict you can give a reason for is not in doubt.

## Output

Compact JSON in this shape, one entry per difference in the input's order. Every key is always present; a key with nothing to say is empty (`""`, `[]`).

```json
{"verdicts":[{"difference":"d1","verdict":"sound","class":"","reason":"...","rejected_sides":[{"side":0,"class":"single_voice"}]}]}
```

- `class` is given on a `wrong` difference and on a `misfiled` one; otherwise it is empty. `rejected_sides` is empty when no side is removed.
- `reason` is one sentence, given on every difference, that names what in the sides shows the verdict; on a `sound` difference it says what a reader of one side believes that a reader of another does not.
