# The outlet-account step: what its instructions leave open

Each point is a place where [`prompt.md`](prompt.md) allows two right
answers. None is fixed yet: every point is a candidate for a measured improvement, one change per measurement. Changes
that are already decided are below, under "Still to change". The step has a [page of its own](README.md).

The step's pack, in [`tests/prompts/outlet-account/`](../../../../tests/prompts/outlet-account), holds 17 cases: 9 of a first reading (`new/`), 8 of an update (`update/`). The four cases that rest
on open points 1, 12 and 19 of a first reading wait in [`tests/open-points/outlet-account/`](../../../../tests/open-points/outlet-account). Where a row of a
key in the pack comes near an open point, the tables say what the row accepts or which sentence decides it.

## A first reading

| # | Open | What the pack does |
|---|---|---|
| 1 | A claim stated flat in a headline or a sentence, with its source named next: "`own` … whether or not it also reports it from a source" gives `own`, "An attribution may stand once for the whole article" gives `attributed` | attributed cases carry no flat headline; the two cases with the source named in the next sentence wait for a decision. A case with the claim flat in the headline alone is not written before the ruling |
| 2 | A signed column with a byline and no note that the views are its author's | the column case carries such a note at its top |
| 3 | An outlet that agrees with a quoted claim and does not restate it | no case of the pack; in the waiting case [`new/relayed-with-endorsement`](../../../../tests/open-points/outlet-account/new/relayed-with-endorsement) the outlet restates the claim flat |
| 4 | A retold outlet that names its own source: which of the two is `attributed_to` | the retelling case has no inner source |
| 5 | The language of `attributed_to` | keys accept English and the article's language |
| 6 | Whether a replaced answer also keeps an entry of its own | `new/later-article-replaces` takes one entry on the question, with the replaced answer in `earlier_answer`, and refuses a second: "Write where the outlet ended up" is read so. The text does not say it outright |
| 7 | Irony at a relayed claim: `doubt` or `judgement` | the key does not test `kind` |
| 8 | Whether the article that says a thing "most plainly" was put first: the vocabulary has no test of order in a list | the key tests that both articles are cited |
| 9 | `earlier_answer` is "the earlier letter or words": whether words may stand when the earlier answer is an option | the keys of `new/later-article-replaces` and `update/later-article-changes-answer` accept the letter and the words |
| 10 | Whether a claim of fact that no question asks about is a position. "As a judgement or as a claim of fact" says yes; "where a fact only tells what happened", "an outlet that only reports has none" and, among what is left out, "A quotation that reports a fact and takes no position" say no | no case yet: a case of plain reporting that takes no side, and an added article with a new fact no question asks about, are owed |
| 11 | Whether an outlet that vouches for its source, by naming the source's experience or independence, takes a position in its own voice | `new/outside-expert` accepts both: its row refuses only an own-voice position that quotes the expert's explanation |
| 12 | Whether a claim an outlet reports and itself rejects is one of the answers it "gives its reader". "`attributed` when it reports it as said by someone" says yes; "reporting that something was said, proposed or done is not saying how to judge it" can be read against it. Models part on it, and one model parts from draw to draw | no row of the pack: the case [`new/relayed-with-endorsement`](../../../../tests/open-points/outlet-account/new/relayed-with-endorsement) waits for it |
| 13 | Does a question the outlet's articles do not answer get an entry that says nothing? "A question no article addresses has none" says no; "Every key is always present; a key with nothing to say is empty", in the section on the output, can be read as "write the empty entry" | `new/body-cut-short` and `new/no-option-fits` each hold such a question. What real stories gave stands under "Known issues" |
| 14 | Which field holds an answer that is none of the options? "When none of the options is its answer, `other_answer`: the answer in a few English words" names a field, and can be read as the value to write into `answer` | `new/no-option-fits` holds such an answer |
| 19 | Whose voice is a flat sentence in, when the article has named its source once, before any claim, and retells it from there? "An attribution may stand once for the whole article" gives `attributed`; "`own` when the outlet states it as fact in its own words, whether or not it also reports it from a source" gives `own` | the key of the waiting case [`new/retells-another-outlet`](../../../../tests/open-points/outlet-account/new/retells-another-outlet) takes `attributed`. A wording that says so stands [below](#a-source-named-once-and-then-retold) |

## The checks and the second try

| # | Open | What stands now |
|---|---|---|
| 15 | How is an entry caught that cites an article and says only that the outlet did not report the matter? | No check catches it: a letter or some words are there, and an article is cited. A quoted sentence not found in its article is recorded and the answer kept |
| 16 | Should an answer that is sent back be told which entry is at fault, and that an entry with nothing to say may be left out? The point holds for all six prompts, which share [`retry.md`](../../../../shared/retry.md) | The model is told the names of the checks that failed, and to answer again "with each fault put right and nothing else changed". Only a check that is a rule can say more, as the one on the summary's length in `development-differentials` does |
| 17 | What becomes of an entry whose question was never asked? | The answer is sent back. When the entry is blank as well, that one entry fails five checks at once, and none of the five names says that the entry has to go (point 16) |
| 18 | Is an answer that stands inside a Markdown code fence read, or sent back? | It is sent back as not readable. The section on the output shows the shape inside such a fence and does not say that the answer comes without one |

## An update

| # | Open |
|---|---|
| 1 | An answer kept in the outlet's own voice that an added article only reports from a source |
| 2 | Whether a new position may cite a kept article: "the added articles alone" is said of answers only, and the step's stated check allows it |
| 3 | What "add nothing" means: no new answer, or no new article cited. `update/retells-a-kept-article` keeps its row that the retold answer is returned, on the more specific sentence: "An answer the account already holds is returned the same way" |
| 4 | A later article that changes an answer: a replacement, or a second answer beside the first |
| 5 | How a kept answer given in other words is named when an added article repeats it |
| 7 | A repeat that says more than the kept statement |

## Waiting for a decision

Whole cases, with the same files as those of the pack. A case goes back to the pack when its point is ruled
and the instructions say the ruling; if the ruling on point 1 is `own`, the voice row and the two answers written beside each of its cases change with it.

| Case | Waits for | What its key tests once the point is ruled |
|---|---|---|
| `new/relayed-with-endorsement` | open point 12 of a first reading | that the operator's excuse, which the outlet reports and rejects, is recorded as the operator's words; beside it, that an explanation the outlet quotes and then states itself is recorded once, in its own voice (that row falls with change 3 if both voices are to be kept) |
| `new/attributed-in-next-sentence` | open point 1 of a first reading | whose voice a cause is in when the article opens with it flat and names its source in the next sentence; beside it, an order and a reply attributed in their own sentence |
| `update/silent-question-attributed-in-next-sentence` | open point 1 of a first reading | the same call in an update, on a question the account was silent on |
| `new/retells-another-outlet` | open point 19 of a first reading | that what an outlet retells from another outlet's investigation, named once at the start, is recorded as that outlet's finding; beside it, a reply attributed in the second article |

While the second waits, `update/answer-to-a-silent-question` tests that an added article's answer to a question the
account was silent on is returned; its source stands in the claim's own sentence, so point 1 is not touched.

### A source named once and then retold

In `new/retells-another-outlet` the article opens by naming the other outlet's investigation, before any claim, and
closes by announcing its second part; the flat sentences between them are the retelling. In open point 1 the claim is
stated before any source is named, so a ruling on point 1 does not decide this case.

A wording that would decide it, not measured yet, in the section on the voice of an answer:

| | |
|---|---|
| Now | "An attribution may stand once for the whole article." |
| Candidate | "An article that names its source once and then retells what that source found or said reports all of it as said by that source: each claim it retells is `attributed`, though its own sentence names nobody." |

- **What trial runs show.** On the present text the default line-up records the retold claims as `attributed` in 3 draws of 3, the second and the local line-up in none of 3, and the local one with its model's thinking limited in the one draw it has. On two earlier versions of the text the default line-up did so in 6 and in 7 draws of 10. Of the two [referees](../../../../scoring/README.md#the-referees), given the case's wrong answer, one names the fault and one finds none.
- **What must hold when it is measured.** `new/outside-expert` and `new/signed-opinion-column` rest on the present sentence and stay `attributed`: there the article says in words that what follows is the source's.

## Not proved

No native reader has checked the Russian and the Ukrainian. An accepted `attributed_to` is a list of likely words, so a
right wording nobody foresaw fails its row and is read by hand when it does.

## Known issues

- Whose voice a statement is in is the call that goes wrong most often. The pack's cases are built on it: a signed opinion column, an outside expert's account, a statement relayed with criticism. Four more wait, because the instructions leave their call open: one relayed with endorsement, two where the source is named only in the sentence after the claim, and one that retells another outlet's article.
- What an outlet retells from another outlet's article is given as its own: the waiting case [`new/retells-another-outlet`](../../../../tests/open-points/outlet-account/new/retells-another-outlet), where the source is named before the claims (point 19).
- **An entry is written for a question the outlet does not answer (point 13).** In trial runs on real stories one line-up, with its model's thinking switched off, had 45 first answers refused; the two other line-ups met the same situations without one.
  - All 45 hold an entry for every question. In 44 the refused entry is on a question the articles do not answer: 108 blank entries, 23 with "not mentioned" or the like as the answer in other words and no article, 8 with a sentence quoted and no answer named.
  - Over the developments it finished, that line-up left out 5% of the pairs of an outlet and a question; the two others left out 46% and 48%.
  - On the pack, the same model with its thinking limited instead of switched off left the unanswered question out in 2 of 2 cases, and none of its 19 first answers was sent back; with the thinking off it was 0 of 6 and 8 of 57. On real stories the limit did not cure this, but a second try put the fault right more often.
- **`other_answer` is written as a value (point 14).** In 3 entries of that line-up `answer` holds the text `other_answer` in place of a letter.
- **Filler that cites an article passes (point 15).** At least 8 such entries of that line-up stand in finished results, from second answers that were accepted: they say the outlet did not report the matter and cite a sentence about something else, and one quotes a sentence that is not in the outlet's article. The checks that did send answers back were right each time, and none is to be loosened.
- **A second try repeats the first (point 16).** Of the 45 answers sent back, 40 were refused again at the same questions, 32 of them with the faulty entries word for word the same. In the developments that line-up finished, 14 more first answers were sent back and their second answers accepted.

## Still to change

Each is a change of its own, measured before it is kept, in this order.

1. The sentence on answers that lets a claim be dropped when the outlet reports it and itself rejects it is tightened: "reporting that something was said, proposed or done is not saying how to judge it" stands against "`attributed` when it reports it as said by someone". The waiting case `new/relayed-with-endorsement` enters the pack with it (open point 12 of a first reading).
2. The sentence that makes a claim of fact a position is reconciled with the three it stands against (open point 10 of a first reading), what detail stays out is said again, and the pack gains two cases: an added article that brings a new fact no question asks about, and plain reporting that takes no side.
3. An outlet that says a thing itself and also reports it from a source gets the same record on both forms. A first reading makes one entry of it, `own`, "whether or not it also reports it from a source"; after an update two entries stand, the kept attributed one and the new one in the outlet's own voice. [`ledger-layout.md`](../../../../docs/ledger-layout.md) and the text of `development-review` say that such an outlet has both.
4. The update is measured on real articles, together with the sentences on answers.
5. The step as it then stands is measured whole, once, on real articles.
