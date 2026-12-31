# The story-differentials step: what is open

Each point has a default, and the instructions stand on it. A change of the [step](README.md) is named by its number under "Still to change" below.

| # | Open | What each way does | Default |
|---|---|---|---|
| 1 | **A published story in which nothing has changed is run again.** The instructions have its summary written anew. The rule for every other update is that a sentence no new or changed development puts in question is kept word for word | Written anew: a weak summary can be mended by a second run. Kept: a reader never sees a text change without news | Written anew; change 8 keeps it |
| 3 | **A pin on a difference that is not there,** or on a fact only one outlet reports | Sent back once, and a second failure stops the run: no wrong pin passes, and the story waits. Or the pin is dropped: the story goes on with a pin fewer | Sent back |
| 4 | **A published sentence to which the model adds a clause.** An editor may have written its date month first on purpose | It counts as a new sentence, and its date is turned day first. Or the old part is left alone, and one sentence may hold dates in two forms | A new sentence |
| 5 | **May two judgements of one act, held through several developments, stand as a persistent contradiction?** The text asks there for "contradictions that persisted" and under `systematic_differences` for "coverage or framing differences"; that two judgements are never a contradiction is said only in the text of `development-differentials` | Allowed: one split is written in either list, or in both. Not allowed: it follows the kind it has in its developments, a framing difference | Not allowed: `new/one-judgement-through-the-story` and `new/outlets-of-one-country` refuse it |
| 6 | **When does a new development change what a story is about?** "Keep the title unless a `new` or `changed` development changes what the story is about" does not say | Only when another event takes the place of the one the title names: a reader keeps a familiar title, which may name what is over. Or also when the matter of the title has ended: the title follows the news, and changes more often | Not decided; the right answers of the pack keep the title when a matter ends. A wording stands [below](#when-a-title-changes) |

The pack is in [`tests/prompts/story-differentials/`](../../../../tests/prompts/story-differentials). One case waits in [`tests/open-points/story-differentials/`](../../../../tests/open-points/story-differentials): `update/the-story-is-about-something-else`, for point 6.

## Known issues

- The text asks for the turns to be listed first, while the answer opens on the title.
- It tells the model to take the sides from article content, and a few lines later that it is given none.
- Two inputs are not explained: the developments an update removed, and whether a development's difference is pinned as things stand.
- No check reads the words of a text.
- A `claim` is to be written without the person who said it, "unless the sides would otherwise say the same". Two sides that say the same once the speaker is left out are one position in two voices, which `development-differentials` no longer reports; the words that allow the pair here stand until a case for it is written and the change is measured.
- The example of the answer quotes an answer's sentence, `9.q2b`, while the text of `development-differentials`, which chooses the sentences this step can quote, says only a position has words to quote. Whether an answer may be quoted is point 10 of [its open points](../../../development/2-development-differentials/development-differentials/open-points.md).

## Still to change

The text is the one already in use, moved. Each change below is made alone, in this order, and kept only if the packs hold and no real difference is lost.

1. The turns are written before the title and the summary: the text asks for it, and the shape of the answer opens on the title.
2. The summary's wording and length are checked.
3. The line on evidence says what the step reads: no article is given, and the text still asks for the sides from article content.
4. The removed developments are explained.
5. A development's difference comes without its present pin, which the text does not explain.
6. The example shows form only.
7. The checklist goes; it repeats the rules.
8. A story whose developments are all unchanged is not rewritten.
9. The counts of an update are worked out by a rule.
10. The story's sides and differences have names.
11. A kept sentence is named by its number and not copied.
12. The concrete numbers that are no bound on the length of a text go: how many turns the list may hold follows from what a turn is, not from a count.
13. The sentence of an English article is given once, with its `english` empty, as every record holds it. The rule that prepares the input writes it a second time: `"english": q["english"] or q["original"]`, in `as_the_writer_reads` of [`story_differentials.py`](../../../../rules/story_differentials.py). It does so because the prompt was measured on such inputs; to leave it out changes what the model is given.

## When a title changes

The five cases of an update start from one published title, "Merrowland detains an Estvar tanker off Cape Tarrick". The last column counts, of 19 answers to each case in trial runs over both versions of the text, those that change it:

| Case | What is new | The title in the right answer | Answers that change it |
|---|---|---|---|
| [`update/the-story-is-about-something-else`](../../../../tests/open-points/story-differentials/update/the-story-is-about-something-else), which waits | the ship breaks up, and its oil covers the coast | changed | 19 |
| `update/new-act-ends-the-standing-situation` | a court releases the ship | kept | 17 |
| `update/published-difference-no-longer-there` | the owner gives up its account | kept | 7 |
| `update/published-difference-untouched` | talks open | kept | 7 |
| `update/one-more-article` | one more article | kept | 2 |

**To be decided first:** whether a development that ends the matter changes the title. The right answer to the release keeps it, and 17 of 19 trial answers change it; the key of that case has no row on the title.

A wording that would decide point 6, not measured yet. It takes the way of the pack's right answers:

| | In the section on an update |
|---|---|
| Now | "Keep the title unless a `new` or `changed` development changes what the story is about." |
| Candidate | "Keep the title unless a `new` or `changed` development brings another event than the one the title names, and the summary now opens on it. A further step in the same matter, one that ends it too, changes no title." |

If the end of a matter is to change the title, the second sentence of the candidate says so instead, and the right answer of `update/new-act-ends-the-standing-situation` gets a new title.

**Why the case waits.** On the oil every trial answer changes the title, as the key asks. The [referees](../../../../scoring/README.md#the-referees) do not see the fault: none of three readings of its wrong answer, which keeps the title, names the title as a fault. The present words do not show that the instruction is broken.
