# The event-questions step: what its instructions leave open

Each point is a place where [`prompt.md`](prompt.md) allows two right answers, or where a rule cannot be tested. None is fixed yet. A change of the [step](README.md) is named by its number under "Still to change" below.

The pack, in [`tests/prompts/event-questions/`](../../../../tests/prompts/event-questions), holds 7 cases. Four more wait in [`tests/open-points/event-questions/`](../../../../tests/open-points/event-questions). No row of a key in the pack rests on points 1 to 4; where one comes near, the table says what the pack does.

## What the instructions leave open

| # | Open | What the pack does |
|---|---|---|
| 1 | "It is not established" as an option. The questions ask "whether its central claim is established", and "no option says that an outlet ... leaves the matter open". An outlet that insists nothing is proven gives its reader an answer; the text does not say whether it counts as one | the waiting case [`new/not-established-as-an-option`](../../../../tests/open-points/event-questions/new/not-established-as-an-option). `new/option-that-gives-no-answer` has an outlet that takes no side at all, and its key lets "not proven" pass |
| 2 | Two questions that ask one thing. Nothing forbids them; "keep the list short" is the nearest | the waiting case [`new/one-matter-asked-twice`](../../../../tests/open-points/event-questions/new/one-matter-asked-twice) |
| 3 | "Two outlets *could* answer it differently" for a first set, "outlets shown *already* answer it differently" for an added question. A first set may therefore ask what no summary answers | the waiting case [`new/reply-that-no-article-holds`](../../../../tests/open-points/event-questions/new/reply-that-no-article-holds) rests on "take them from the gists", which rules out the options and so the question, but not in so many words; no gist of it says that the accused was asked or was silent, which would be an answer to take. A question with one answer in the gists and its plain alternative is right in every key |
| 4 | "How the other side answered" stands in the list of what a question asks, without "where a gist holds an answer". The same case stands against it | as 3 |
| 8 | The language of the answer is not said. All input is English, and so was every answer read | no key tests it |
| 10 | Must a question have two options at least, and what becomes of one for which only one answer is found? The text says "add the plain alternative when the gists show only one side" and never gives the number | no key tests it. A check sends a question with a single option back |
| 11 | "As the gists together tell it", of the summary: what all of them agree on, or what they hold between them | the second, which the words say: a right answer tells each outlet's account as an account, in a few sentences. No key reads the summary |

## What the vocabulary cannot test

| # | Rule | What is missing |
|---|---|---|
| 9 | "The options of a question exclude one another" | Nothing for a case: a test may now count inside an item (`count: item.options[]`), and the waiting case [`new/options-that-do-not-exclude`](../../../../tests/open-points/event-questions/new/options-that-do-not-exclude) parts its two answers with it. For a check on every answer, a test by meaning, that two options could both be true, which no operation can give: it needs a reader or a judging call. The text gets the test instead (change 3) |

## Waiting

| Case | Waits for |
|---|---|
| `new/options-that-do-not-exclude` | change 3, which puts the test into the text. The key is written and parts the two answers; the case enters the pack with the change |
| `new/one-matter-asked-twice` | point 2: a sentence in the instructions. The key is written and parts the two answers |
| `new/not-established-as-an-option` | a ruling on point 1. The key is written for "it is an answer"; under the other ruling the two answers change places |
| `new/reply-that-no-article-holds` | points 3 and 4: a sentence that says whether a question is asked when no gist holds an answer to it. The key is written for "it is not" |

## Known issues

- The check on two claims goes by wording. "And" also stands inside single claims, so most options it records are sound: it is a count, not a verdict, and nothing can act on it.
- The keys of the first form look for words in questions and options that the model writes freely. A right answer in words nobody foresaw fails its row and is read by hand.
- **A question with a single option (point 10).** With one line-up, its model's thinking switched off, 2 of 30 first answers on the pack held one and were sent back; on real stories the same refusal stopped two developments. The same model with its thinking limited gave no such question in its 6 answers on real stories, and none of the 6 was sent back.
- **Questions of detail.** On real stories that line-up's questions asked about details, which the text excludes: "A question whose answers would differ only in detail is not a question". Most outlets do not address a detail, and `outlet-account` then meets questions with no answer (point 13 of [its open points](../outlet-account/open-points.md)).

## Still to change

Each is a change of its own, measured before it is kept, in this order.

1. The step is no longer called when articles are added later: the questions are asked once, and the update form is gone. What remains is the paragraph of `prompt.md` on an update: it speaks of `event_questions` and `unread`, which the input no longer has, and is sent with every call. It goes. Owed beside it is a measurement: one development read in two parts, the questions asked at the first part only, against the same development read at once, and the gap set against that of two first readings.
2. The check on "and" and a semicolon, on which nothing acts, goes.
3. The text says when two options do not exclude one another: when one outlet could hold both true at once. A case for it enters the pack with the sentence.
