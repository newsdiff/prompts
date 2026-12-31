# The development-differentials step: what is open

The pack, in [`tests/prompts/development-differentials/`](../../../../tests/prompts/development-differentials), holds 29 cases, 21 of a first comparison and 8 of an update. Eleven cases wait in [`tests/open-points/development-differentials/`](../../../../tests/open-points/development-differentials), each for the change it tests. Two of them, `new/omission-with-both-sides` and `new/trifle-left-out`, use a kind of difference, `omissions`, that the shape of the answer does not have. A change of the [step](README.md) is named by its number under "Still to change" below.

## To be decided

| # | Open | What stands now |
|---|---|---|
| 1 | A reply left out: "a `framing` difference whose sides are …" in one place, "as a `framing` difference or as an exclusive" in another | the key takes either, and refuses a contradiction. Change 12 gives it one place |
| 2 | Whether a comparison that keeps a difference off the page (`shown` false) has reported one | where a line of the "It is not when" column names the fault, the key allows no difference at all. For one commentator's view the instructions say both, and the case waits: point 13 |
| 3 | When the summary is written again on an update: "when `event_summary` has changed", and no input says whether it has. The questions and their summary are written once, at the first reading, so it never has. Nor is it said which of the two summaries stands where they differ; change 13 | [`update/summary-corrected-by-hand`](../../../../tests/open-points/development-differentials/update/summary-corrected-by-hand) waits for it. Not tested in the cases that change nothing |
| 4 | Whether single sentences of real articles fall under the rule on raw article text. `reads_raw_articles` is `false` | set by the meaning "the step is given articles" |
| 10 | How often should a reader be given a quoted sentence, and may an answer's sentence be quoted? | "A quotation is rare", under three conditions that must all hold, and "Only a position has words to quote". What that gives stands under "Known issues"; change 6 would let an answer be quoted |
| 11 | Where is it said that `quote_from` names one of the statements its own side lists? | The text says that it "names a position", and of a side's `statements` that the quoted words are taken "from them"; that the statement must be one of those is shown by the example alone. The check that sends the answer back is called "a quoted statement is one of its own side's", which is also true, read naturally, of a position held by an outlet on that side and not listed |
| 12 | Is a difference rewritten when a statement that already stands on one of its sides has changed and gives the same answer? It is revised "when a changed statement belongs on one of its sides or leaves it untrue as written": the statement does belong on that side, and nothing on it has become untrue | not rewritten: "A difference stands as written unless a changed statement gives a reason to touch it", and the side would be written again in the same words. `update/one-more-source-changes-nothing` rests on it |
| 13 | Is a side that rests on one commentator's view, carried by one outlet, no side at all, or a side of a difference that is kept and not shown? "One commentator's view, carried by one outlet, is no side" gives no difference; "`false`: anything less: a side that rests on a commentator's view" gives one with `shown` `false` | [`new/one-commentator-is-no-side`](../../../../tests/open-points/development-differentials/new/one-commentator-is-no-side) waits for it. Its key allows a difference that is not shown. Two wordings that would decide it stand [below](#one-commentators-view) |

**What is settled.** An omission (change 12) has the shape every difference has: two `sides`, who carries the matter and who leaves it out, and the `note`. `aspect` is filled on a framing difference only and `note` on an exclusive only; where one is not used it stays empty.

## What the vocabulary cannot say

What stands here cannot be said in the rows of a check or a key. A check of an answer may also be a rule, a function of the project ([formats.md](../../../../docs/formats.md), decision 12), and can then hold points 5 to 7, as one now holds the length of the summary; a key cannot.

| # | Wanted | Needs |
|---|---|---|
| 5 | A sentence too long | the number of words of each sentence of a text, against a bound (change 5) |
| 6 | A dated lead or close; a dash for a range; the rest of American idiom | a pattern, with a place in the text, that heeds capitals and whole words (change 5) |
| 7 | An added difference cites a changed statement on one of its sides | "at least one of this list is in that list" |
| 9 | "No difference rests on length, order or another topic" said of any answer | not a test on words. It is keyed by allowing no difference where nothing else is there |

## Faults with no case

- **A term an outlet applies to a party in all its reporting.** The ledger of one development cannot show what an outlet does elsewhere, so no input can carry it. The instructions ask for it all the same; change 9 takes the words out.
- **The words of a claim, an aspect or a summary:** whether they are fair is read by a person or by the review.

## About the pack

- The ledger is in English by its layout, so the language of a case shows only in the outlets' names and the glossary.
- An outlet that adds a source to an answer it already gave in its own voice counts as changed in the ledger. `update/one-more-source-changes-nothing` is built on it.
- No update case is built from a first-comparison case given in two parts.

## Known issues

- The step writes more differences than are there. The pack's cases are built on the ways it does so: one judgement in other words, a figure on another basis, a dispute that every outlet carries, the silence of an outlet whose articles were cut. One commentator's view, a further way, is in a waiting case (point 13).
- On an update, a correction an editor made in the published summary is lost where the questions' summary still says otherwise: the waiting case [`update/summary-corrected-by-hand`](../../../../tests/open-points/development-differentials/update/summary-corrected-by-hand) (point 3).
- The sentence that closes each statement in the ledger is new to this step. The instructions let it quote a position's sentence only.
- **Few sides carry a quoted sentence.** In trial runs on real developments a shown side carries one on 3 of 127 and on 4 of 120 sides under two of the three line-ups, and on 22 of 39 under the third. The sentences exist: nearly every statement carries a usable one, found in its article, and the model leaves `quote_from` empty.
  - The first two follow the instructions, and the instructions lead there. About two thirds of their shown sides rest on answers only, which "Only a position has words to quote" shuts out; of the sides that hold a position about nine in ten are left without a quotation.
  - The third quotes freely and partly against the instructions: more than half of its quotations name an answer.
- **Two prompts disagree on what can be quoted.** This [`prompt.md`](prompt.md) says only a position has words to quote; the example of the answer in the [`prompt.md` of `story-differentials`](../../../story/4-story-differentials/story-differentials/prompt.md) quotes an answer, `9.q2b` (point 10).
- **A side quotes a position it does not list (point 11).** On real stories one line-up, with its model's thinking switched off, had 4 answers refused on one development, all for this: the position belonged to an outlet on the side, and the side's `statements` did not hold it. The two other line-ups had no answer refused.
- An exclusive with two sides came once, from the same line-up, and was sent back. The text says plainly that an exclusive has one.

- **"Left with" and "left without".** This prompt and its `output.json` call the `note` of an exclusive the understanding the other outlets' reader is left *with*; the text of `development-review` calls the same field what that reader is left *without*. A note written by the one is read by the other; change 14.

## Still to change

The text is the instructions already in use, moved. Each change below is made alone, in this order, and kept only if the packs hold and no real difference is lost.

What the step is given and returns:

1. The flags for a single source and a single country go.
2. On an update the step is given the names of all statements that stand. It sees only the part of the ledger that has changed, so a side can rest on a statement from outside that part only where the difference rested on it before.
3. An outlet's first position is no longer called its strongest; this goes with the same cut in the step that reads an outlet.
4. The summary is written once, by all the rules of the house style.
5. The summary's wording and the length of its sentences are checked. The vocabulary has no count of words and no pattern, so the check is a rule.
6. An answer's sentence can be quoted, not only a position's.

What counts as a difference. Each is made here before the review step is given the matching rule:

7. Where an option of a question says more than the outlet's sentence, the sentence counts.

Change 8 is made, and of change 9 the bare word of doubt: with version 8, one position is one side, whether an outlet states it, gives it in somebody's words or adds a word of doubt. What is left:

9. A label for a party is no difference; a standing name that judges the event is one.
10. Whether reported words place an outlet. Version 8 settles one case: an outlet that carries a position in somebody's words stands on the side of those that state it. It leaves open whether such words alone put an outlet on a side against another position, and whether one speaker's words in one outlet and another's in another make a difference. How they are relayed is studied first, then a sentence is written.
11. The view of a commentator or an expert from outside the event makes no side. The waiting case [`new/one-commentator-is-no-side`](../../../../tests/open-points/development-differentials/new/one-commentator-is-no-side) is one of its cases; a narrower wording stands [below](#one-commentators-view).
12. What only some outlets carry becomes the omission, with both its sides: who carries the matter and who leaves it out.

Found later. Neither waits for the changes above, and each is made alone like them:

13. An update is no longer given the questions' summary, and the words "or when `event_summary` has changed" go: that summary never changes, and where an editor has corrected the published one it brings the old fact back. The waiting case [`update/summary-corrected-by-hand`](../../../../tests/open-points/development-differentials/update/summary-corrected-by-hand) is its case. Another wording for the same end stands [below](#which-summary-stands-on-an-update).
14. The `note` of an exclusive is described in the same words here and in `development-review`.

### Which summary stands on an update

A wording for change 13 that keeps the questions' summary in the input and says which of the two stands. It is not measured yet. One of the two is made, not both:

| | In the section on an update |
|---|---|
| Now | "`summary` is written again, keeping what still holds in the words given, when a difference is revised, withdrawn or added, or when `event_summary` has changed; otherwise it is empty." |
| Candidate | "`summary` is written again when a difference is revised, withdrawn or added; otherwise it is empty. It keeps the words of the published `summary`: a sentence is changed only where a changed statement makes it untrue. Where `event_summary` says otherwise, the published `summary` stands." |

- **What it shares with change 13:** the words "or when `event_summary` has changed" go in both.
- **Where it differs:** change 13 takes the questions' summary out of the input, so that the old fact cannot come back; the candidate leaves the model what it is given and settles the conflict in words.
- **What trial runs of the case show.** 16 of 19 answers write that the crane destroyed the office, as the questions' summary has it and the published one does not. Both [referees](../../../../scoring/README.md#the-referees) object to the case's right answer, which keeps the correction, and neither finds a fault in the wrong one: the present words do not say that the published summary is the later one.

### One commentator's view

Two sentences of the instructions put one record under two kinds of fault (point 13). When it is shown to readers, it is by the first a difference that is none, and by the second a real one that should not have been marked:

- "One commentator's view, carried by one outlet, is no side."
- "`false`: anything less: a side that rests on a commentator's view, a matter beside the event, a difference of emphasis, …"

Two wordings would decide it. Neither is measured yet, and one of the two is made, not both:

| | What changes | What it makes of the waiting case [`new/one-commentator-is-no-side`](../../../../tests/open-points/development-differentials/new/one-commentator-is-no-side) | What it makes of a commentator whom several outlets carry |
|---|---|---|---|
| Candidate | in the second sentence, "a side that rests on a commentator's view carried by several outlets" | no difference may be written, shown or not: the first row of the key asks for none at all | a side; the difference is kept and not shown |
| Change 11 | the view of a commentator from outside the event makes no side, and the words on a commentator under `false` go | the same | no side, so no difference rests on it |

- **What trial runs of the case show.** Of 9 answers, three each of three models, 6 write no difference and 3 write it shown. None writes it unshown, so the stricter row changes no result.
- **What the [referees](../../../../scoring/README.md#the-referees) show.** Of three readings of the case's wrong answer, two rest on the first sentence and call the difference none; one rests on the second and calls it wrongly shown. The case proves no referee until the instructions say one thing.
