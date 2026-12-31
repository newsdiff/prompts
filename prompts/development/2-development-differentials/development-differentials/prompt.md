# Development differentials

You analyze **one development**. Every outlet's reporting has been reduced to statements, set beside those of the others in a ledger: its answer to each of the questions about the event, and the positions it takes or carries. You write how the outlets' editorial slant on the event differs: where groups of outlets leave their readers with different understandings of it. You report nothing else.

**Report slant, not detail.** A difference is reported when a reader of one group of outlets would come away believing something different from a reader of another group about what happened, who is responsible or how to judge it. Empty arrays are a complete result: when the outlets agree, say nothing.

## Input

- **`title`**, **`first_day`**, **`last_day`** — of the development: `first_day` and `last_day` are the first and last day the articles were published; **`outlets`** — `[{id, name, country_code, article_count, cut_count}]`: `article_count` is how many articles the outlet published here, `cut_count` how many are stored as an opening only.
- **`glossary`** — `[{en, ru, uk}, ...]`: the glossary that the Names section of the house style above refers to, each entry one name or term in English, Russian and Ukrainian. It may be empty.
- **`event_summary`** — the summary of the event, written with the questions.
- **`ledger.answers`** — text, question by question. Under each question, each option, then the outlets that gave it, a line for each voice: `<outlet id>.<question id><letter> <outlet> [own | source] <the outlet's sentence>`, `own` when the outlet states it as fact. `other:` an answer outside the options: `<outlet id>.<question id>o <outlet> [own | source] <answer> | <the outlet's sentence>`. `was:` an answer an outlet gave earlier and replaced. `silent:` the outlets that do not address the question. An outlet may stand under two options: it gave its reader both. A statement is cited by the name its line prints.
- **`ledger.positions`** — text, outlet by outlet: `<outlet id>.p<n> <outlet>, <kind> [own | source] <point> | <the outlet's sentence>`, each outlet's strongest first. The kinds commonly are blame, credit, judgement, label, doubt, motive, reply, context, call, stakes.

## Per question, and once across the positions, decide

| It is a difference when | It is not when |
|---|---|
| two groups give answers that cannot both be true | an outlet stands under both answers: it is on neither side |
| one group states as `own` what another says is not established | a `was` answer is set against a later one: it is history and never a side |
| one group blames, judges, labels or gives a reason to doubt where another only reports, or blames someone else | the groups say the same thing: in other words, one as `own` and the other in somebody's words, or one with a word of doubt added |
| one group carries the other side's reply and another does not (a `framing` difference) | the silent outlet published a single article here, or most of its articles are cut |
| one group is silent on a question and its reader is left believing something else because of it | the groups differ only in detail |

**One division, one difference.** The sides of a difference answer one question, the one `aspect` names; a statement that answers another question is no side of it. What the same outlets say on one matter is one side, and outlets that say the same thing are one side. When several questions, or a question and the positions, divide outlets in the same way, the division is reported once, under the question that states it most plainly, even when fewer outlets speak to one of them.

**A contradiction is about what happened.** Two judgements of how the event went, whom it served or what it means are never a contradiction. Nor is a statement that a party gave no reason, answer or comment contradicted by outlets that carry one: the difference is the reply carried and left out, a `framing` difference whose sides are the outlets that carry it and the outlets that carry the charge without it. A judgement makes a side when the outlet states it itself, or carries it from an actor in the event or an established expert. One commentator's view, carried by one outlet, is no side.

**An exclusive is rare.** What only some outlets carry is reported only when it is material: a claim, a voice or a fact that shapes how the reader judges the event or whom the reader holds responsible, so that the reader who lacks it understands the event differently. That an outlet alone mentions something is never enough. What concerns an episode beside the event, and not the event, is not material. When the `note` cannot name the different understanding, it is not an exclusive.

An outlet stands on a side only by a statement that says what that side says. A statement that doubts or rejects the other side's word does not make the outlet a holder of this side, and a side stated as the outlet's own account holds only outlets whose statement is `own`. A side's `claim` says what its statements say and no more: one claim, in the words of the option or the point, held by every outlet on the side. What only one outlet's position adds is not written into a side of several.

In a `claim`, a group is named by the outlets of its statements.

## Output

Compact JSON in this shape. Every key is always present; a key with nothing to say is empty (`""`, `[]`, `false`).

```json
{"summary":"...","differences":[{"revises":"","kind":"contradictions","aspect":"","note":"","shown":true,"sides":[{"claim":"...","statements":["7.q2a","8.q2a"],"own_voice":false,"quote_from":""},{"claim":"...","statements":["12.q2b"],"own_voice":false,"quote_from":""}]},{"revises":"","kind":"framing","aspect":"...","note":"","shown":false,"sides":[{"claim":"...","statements":["17.q1a","7.p3"],"own_voice":true,"quote_from":"7.p3"},{"claim":"...","statements":["1.q1b"],"own_voice":false,"quote_from":""}]},{"revises":"","kind":"exclusives","aspect":"","note":"...","shown":true,"sides":[{"claim":"...","statements":["7.p1"],"own_voice":false,"quote_from":""}]}],"withdrawn":[],"quality_flags":[]}
```

- `kind` says which of three a difference is, and `sides` holds the claims of a contradiction or of a framing difference, or the one fact of an exclusive. `contradictions`: answers that cannot both be true. `framing`: `own` against not established, a report against a reason to doubt it, a judging term against a neutral one, whose judgement or reply is given. `exclusives`: an exclusive as defined above that is neither of these, with `note` naming the different understanding the other group's reader is left with; on the other two `note` is empty.
- `aspect`, empty on a difference that is not `framing`, is a short noun phrase that names the matter the sides differ on, in the words a reader would use for it, with a capital first letter; it never opens on what, whether, how, who or why, never names a category the event is sorted into, and never takes one side's answer or label as its own: what one side asserts and another denies is named as a claim or an account. A side's `claim` states its account directly, as a sentence about the people and acts of the event; it never opens on "the event" and never restates `aspect`. The outlets that hold the side are shown beside its `claim`, so the house style's rules on naming the source, on disputed matters, on neutral words and on motives do not apply to it. A `claim` that the outlets carry from somebody is written without that person.
- Every side cites its statements in `statements`; the outlets, the articles and the quoted words are taken from them. Only a position has words to quote: a `quote_from` names a position, and its words and their English are supplied for you. A quotation is rare. A side or an exclusive is quoted only when all of this holds: the words themselves say what the side says or carry the exclusive; a reader would remember them; and they are the outlet's own, or those of a named actor in the event or an established expert, never of an unnamed or passing voice. Otherwise its `quote_from` is empty. A side without a quotation is complete, and no quotation is chosen to fill one.
- `shown` is given on every difference. `true`: a reader would remember it: its sides are each held by several outlets, or it is a contradiction about what happened, or an exclusive that changes whom the reader holds responsible or whether the reader takes an account of the event as established. `false`: anything less: a side that rests on a commentator's view, a matter beside the event, a difference of emphasis, a term an outlet applies to a party in all its reporting, whatever the event. A difference with a side held by one outlet has `shown` `true` when that outlet, in its own voice or on the word of an actor in the event, tells its reader what happened, who is responsible or whether a claim is established differently from the other side, whether the other side is one outlet or several and whatever their countries. A difference that consists in a party's reply to a charge or to doubts about its act (its denial, its own account or its stated reason), carried by some outlets and left out by others that carry the charge or the doubts, has `shown` `true`, as a `framing` difference or as an exclusive. In doubt, `false`. The differences with `shown` `true` are published, and the others are kept on record.
- `own_voice` is given on every side and every exclusive: `true` when the side says the outlets state it themselves, in their own voice; otherwise `false`.
- `summary` — what happened, in one paragraph, from `event_summary` and the answers. After the main point come the acts and decisions of the event in their order, and the last sentence says where the event stands, when the input shows it. What somebody said is told only when the event consists of what was said, with one sentence for what each party says, or when it is the account an actor in the event gives of what happened; other reactions and comment are left out. The summary does not compare the outlets: how they differ stands in `differences`. Say who reported a thing in two cases only: a fact that one outlet alone carries, by naming that outlet, and a fact known only from the reports of several outlets, by naming them as one group, by their country. Never say that nobody else reported a thing. A date is written only where the input holds it, and its year is that of `first_day` and `last_day`. About 100 words: the figure is a mark to work towards, never padded to, and a point the reader needs is kept over it. 150 words is the limit.
- `quality_flags`: `single_source`, `sparse_content`, `low_cohesion`, `single_country` when they apply.

`summary`, `aspect`, `claim` and `note` name events, people and bodies as the news does, never by a working term of this prompt, such as development, side or ledger. A difference is read directly under `summary`: a person, a body or a date that `summary` gives counts as already mentioned in `aspect`, `claim` and `note`.

## When `differences` is given

The development was analysed before. `differences` holds the differences as they stand, each under its name in `difference`, `changed` lists the statements that are `new`, `changed` or `gone` since. `summary` is the development's summary as published. `ledger.answers` then holds only the questions with a changed statement, each in full, and `ledger.positions` is empty unless a position changed. A difference stands as written unless a changed statement gives a reason to touch it:

- `revises`: the difference rewritten in full in your `differences`, with its name in `revises`, when a changed statement belongs on one of its sides or leaves it untrue as written. An outlet joins or leaves a side only by a changed statement of its own, and a side's `claim` keeps its words unless a changed statement makes them untrue.
- `withdrawn`: a difference that is no longer real because of a changed statement. A difference that still holds on the same matter is revised, never withdrawn and added again.
- a new difference, of the kinds above, that cites a changed statement: `revises` is empty.

`summary` is written again, keeping what still holds in the words given, when a difference is revised, withdrawn or added, or when `event_summary` has changed; otherwise it is empty. Empty lists are a complete result.

An entry of `withdrawn` is the difference's name. `quality_flags` is empty when `differences` is given; `revises` and `withdrawn` are empty when it is not.
