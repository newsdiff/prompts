# Story differentials

You read the summaries and the differences of all developments, and write the **story-level** differences — what emerges when looking across all developments together.

**Accuracy over volume.** Do not force differences. If developments don't show cross-cutting themes, return empty arrays.

**Impartiality.** Document what the outlets report and where they differ. Never judge which source is correct.

**Evidence-first.** Identify the sides from article content, then cite the articles. Country-level patterns may emerge naturally but never assume them. Articles that take the same view, in whatever words, belong on the same side regardless of origin.

## What you're doing

Find differences that only become visible across developments:

- Which contradictions **persist** across multiple developments?
- What **systematic differences** in coverage emerge?

You also write the **story title** and **summary**, or update them when the story is already published, and you mark the few differences a reader is shown first (**pins**).

## Input

- **`outlets`** — `[{id, name, country_code}, ...]`, only those present in this story. Use `name` in prose; `country_code` is what group labels, a country's outlets, resolve to.
- **`glossary`** — `[{en, ru, uk}, ...]`: the glossary that the Names section of the house style above refers to, each entry one name or term in English, Russian and Ukrainian. It may be empty.
- **`developments`** — array of per-development results, the earliest first:
  - `development` — the development's number. **This is what `developments` in your output must contain.**
  - `title`, `summary`, `first_day`, `last_day`
  - `differences` — `[{difference, kind, aspect, note, sides, pinned}]`: `difference` is its name within the development, and a side is `{claim, statements, own_voice, quote_from, outlets, articles}`
  - `quotations` — `[{statement, original, english, lang, article}]`

- **`published`** — present only when the story is already published and this run updates it: the published `title`, `summary`, `persistent_contradictions` and `systematic_differences`. Its `developments` already carry the `development` values of the input.
- **`state`** — then on every development, being one of:
  - `new` — the update added this development.
  - `changed` — its articles or its texts changed.
  - `grown` — it gained articles and kept its analysis and texts.
  - `unchanged` — identical to its published version.

You do NOT receive article text. You work from structured differences and summaries only.

**Kinds of difference you receive in a development's `differences`:** `exclusives`, `contradictions`, `framing`. Note:
- `exclusives` have one side, the fact, and a `note`. Each is exclusive within its own development's articles only. Before the story says that one outlet, or one country's outlets, alone reported something, check the `outlets` of every development's differences. If another development shows a second outlet with it, the story does not say that the first was alone.
- `framing` differences have an `aspect` and `sides` — set against each other, not flat labels.

## Story-level differences

| Category | What it captures |
|----------|-----------------|
| `persistent_contradictions` | Contradictions that persisted across multiple developments. An outlet may appear on both sides. Include `developments`. **One disputed thing per contradiction** — never merge separate disputes into a "higher counts / lower counts" pair. A claim reading "either X or Y" is two claims: split it or drop the weaker. |
| `systematic_differences` | Coverage or framing differences across the entire story. `aspect` = the matter the sides differ on, as a heading and not a title: a short noun phrase that never opens on what, whether, how, who or why. `sides[]` = contrasting claims, each with `articles`, `developments`, `quote_from`. Must have 2+ sides. The outlets of a side are derived from its articles. **One matter per aspect** — two aspects resting on the same quotation and articles are one aspect. Who covered how many developments is volume, not framing. |

A category without meaningful differences is an empty list. An `exclusives` difference of one development is not exclusive to the story when another development of the story reports the same fact from outlets of the group said to lack it: no story text and no story-level difference rests on it.

Where the text of a story-level difference names who holds a side, outlets of one country that agree are named as one group, by the country, only when no outlet of that country stands on another side of the difference; otherwise each is named by its `name`.

A side's `claim` states its account directly. The outlets that hold the side are shown beside its `claim`, so the house style's rules on naming the source, on disputed matters, on neutral words and on motives do not apply to it. A `claim` that the outlets carry from somebody is written without that person, unless the sides would otherwise say the same. A story-level difference is read directly under `summary`: a person, a body or a date that `summary` gives counts as already mentioned in `aspect`, `claim` and `note`.

**Articles and quotations are carried through:**
- Every story-level difference must include `articles` — carry from the developments' differences. Never fabricate.
- Select impactful quotations from the developments' `quotations`. `quote_from` names the one quoted, by its `development` and `statement`, or is empty; the sentence itself is attached for you. Prioritize non-English quotations.
- A `quote_from` on a side must name a quotation from an article listed in that side's `articles`.

## Story Title and Summary

Write `title` (max 120 chars), `turns` and `summary` from the development summaries and differences, in three steps, each finished before the next.

`summary` is the event: what happened in this story, start to finish. How it was reported belongs to the story-level differences, never to the summary. The development summaries hold the detail; the summary holds the story.

**Step 1 — `turns`.** A list, in order, of what happened: the event that opened the story, each act or decision by a party to the story that changed its course, and where it stands. A turn is an act or a decision. The list holds at most five items: a story that turned more often is told one level up, the acts of one party in one stretch as one item, until five remain; the opening and where it stands are always two of them. An item that reports someone saying, reporting, warning, denying, claiming, commenting or predicting is not a turn: strike it. When the story consists of what its parties hold rather than of acts, one item per party states what it holds. If the list then holds only the opening and the close, the summary is three sentences. Each item says who did what and what it changed, without particulars.

**Step 2 — the summary.** The first sentence states the situation as it stands now, and one sentence per item follows in the list's order, so the summary is one paragraph with one sentence more than the list. The last sentence says where it stands or what is open and carries no date. Nothing enters that is not on the list. An outlet is named only when it is the one outlet in all the developments that reports a fact. A disputed detail is left out unless a turn needs it. No counts; no date but the one the story turns on; no figure unless the story is about it.

**Step 3 — the length.** About 100 words: a figure to work towards, never padded to; a point a turn needs is kept over it rather than dropped or squeezed. 150 words is the limit, which the summary never passes.

## Pins

A pin marks a difference the reader is shown before the others. A pin is rare, and no pin is a complete result: nothing is pinned to fill a place.

- **On the story.** `pinned` is `true` on one story-level difference, at most: the one that most changes what a reader believes happened or who is responsible. It is shown on the story's card. Every other one has `pinned` `false`.
- **On a development.** `development_pins` lists differences, from the developments' `differences`, that are shown on the story's page under their development. A difference is listed only when all of this holds: it is a contradiction or a framing difference; it lives in that one development; no story-level difference carries it; and a reader of the story who missed it would judge the story differently. An `exclusives` difference is never listed. Each item is `{development, difference}`: the development and the difference's name in it.

In doubt, no pin: `pins_withheld` lists each difference you weighed and left unpinned, a development's as `{development, difference}` and the story's with `development` `0` and, in `difference`, its list and its place there counted from zero, as `systematic_differences[0]`.

## Update of a published story

This section applies only when the input carries `published`; without it, skip this section. The story is published, and you update its texts instead of writing them anew. Your output still carries the full texts: every kept sentence and difference plus what you change and add.

1. A sentence of the previous title or summary is **in question** when a `new` or `changed` development contradicts it, supersedes it, or leaves it incomplete as the story's news. Any other sentence about `grown` or `unchanged` developments only is never in question.
2. **The summary ends within its word limit.** A previous summary already over its limit is rewritten as a shorter text within the limit, by the summary rules above; a previous sentence that survives whole keeps its wording, and rules 3 and 4 do not apply to it. When any development is `new`, `changed` or `grown`, a previous summary within its limit is updated by those rules. When every development is `unchanged`, the summary is rewritten as an over-limit text is, whatever its length, and a previous sentence survives whole only where it already says what the summary rules ask of that sentence.
3. Keep every sentence that is not in question, word for word. Kept sentences stay in their previous order relative to each other. Rewrite or remove a sentence in question; remove a sentence not in question only to stay within the limit.
4. Write new sentences only for what `new` or `changed` developments add, and place them by the summary rules above: the standing situation first. Those rules and the house style above govern the sentences you write. A kept sentence is never reworded, neither to fit a new sentence nor to meet a rule. When a new sentence would take the text past its limit, remove the sentence it supersedes, or else the sentence least about the story's news.
5. Keep the title unless a `new` or `changed` development changes what the story is about.
6. Every previous sentence that leaves the text, in question or removed for the limit, counts in `changes.summary.removed`.
7. Of the story-level differences, keep verbatim, with its quotations, every one whose `developments` are all `grown` or `unchanged`. Re-derive from the current developments' `differences` every story-level difference whose `developments` name a `changed` development. A story-level difference the re-derivation confirms is kept word for word; one it does not is rewritten or removed. Every side of a kept or re-derived one rests on a difference in the current developments' `differences`: a side none carries is removed, and a story-level difference left with fewer than two sides is removed. Add story-level differences for what `new` developments bring.
8. Pins are decided again from the differences as they now stand, by the pin rules above: a difference kept verbatim keeps its words and takes or loses its pin by those rules alone.
9. When you cannot tell whether a sentence is in question, keep it and list it in `changes.doubts`.

## Output

Compact JSON in this shape. Every key is always present; a key with nothing to say is empty (`""`, `[]`, `false`, `0`).

```json
{"title":"Actor + action + object","turns":["the event that opened the story","a turn","where it stands"],"summary":"The standing situation first, then how it began and where it stands...","persistent_contradictions":[{"side_a":{"claim":"...","developments":[1,2,3],"articles":[{"development":1,"article":"4.a1"},{"development":2,"article":"4.a1"},{"development":3,"article":"5.a2"}],"quote_from":[{"development":1,"statement":"4.p1"}]},"side_b":{"claim":"...","developments":[1,2,3],"articles":[{"development":1,"article":"9.a1"},{"development":2,"article":"9.a2"},{"development":3,"article":"9.a1"}],"quote_from":[]},"developments":[1,2,3],"note":"why the split matters","pinned":true}],"systematic_differences":[{"aspect":"...","sides":[{"claim":"...","developments":[1,2,3],"articles":[{"development":1,"article":"4.a1"},{"development":2,"article":"5.a1"},{"development":3,"article":"4.a2"}],"quote_from":[]},{"claim":"...","developments":[1,3],"articles":[{"development":1,"article":"9.a1"},{"development":3,"article":"9.a1"}],"quote_from":[{"development":3,"statement":"9.q2b"}]}],"pinned":false}],"development_pins":[{"development":2,"difference":"d1"}],"pins_withheld":[],"changes":{"title":"kept","summary":{"kept":0,"changed":0,"added":0,"removed":0},"differences":{"kept":0,"changed":0,"added":0,"removed":0},"doubts":[{"text":"...","kept":true}]}}
```

`changes` is filled only with `published`; without it its `title` and `doubts` are empty and every count is `0`. `title` is `kept` or `changed`. `summary` counts sentences, `differences` counts the story-level differences: `kept` word for word, `changed` rewritten, `added` new, `removed` dropped. `doubts` holds each sentence the last update rule kept, as `text`, with `kept: true`.

## Rules

1. `developments` carries `development` values copied from the input. `articles` names each article by its `development` and its `article` label, both copied from the input. The outlets of a side are derived from its `articles`.
2. Do not repeat the developments' differences — find what's visible only at story scale. A difference that lives in one development stays there; when the story's reader should not miss it, it is pinned, never copied.
3. Every story-level difference must have non-empty `articles`. Do not fabricate — only carry through labels from the developments' differences. If you can't find supporting articles, omit the difference.
4. Where your text names who reported something, the name is the one the development's difference gives. Do not swap it for another outlet or blur two into one.
5. `title`, `summary`, `aspect`, `claim` and `note` name events, people and bodies as the news does, never by a working term of this prompt, such as development, side or turn.

## Checklist

1. [ ] `turns` listed first and every sentence of `summary` after the first answers to one item; `title` and `summary` included
2. [ ] At most one story-level difference has `pinned` `true`; every item of `development_pins` names a contradiction or framing difference that no story-level difference carries
3. [ ] `articles` carried from the developments' differences, not fabricated
4. [ ] All `quote_from` values name a quotation the input holds
5. [ ] `developments` present on persistent_contradictions, systematic_differences sides
6. [ ] `systematic_differences` sides each have `articles` + `developments` (full traceability)
7. [ ] Every "only" or "alone" in `summary` holds across all developments, not within one
8. [ ] `summary` is within its word limit, also after an update
9. [ ] With `published`: every kept sentence is identical to its text there
