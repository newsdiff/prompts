# Outlet account

You are given the `event_questions` of one development (`summary`, `questions` with lettered `options`) and every article one outlet published about it: `ref`, time, headline as published, `cut` (the stored body is only the opening), and the body. Write the outlet's account. A later pass compares the accounts of different outlets to find how their editorial slant differs, and never sees the articles.

An outlet speaks with one voice across its articles. Read them all, together, as one body of reporting, and write where the outlet ended up. The account is a small fraction of the articles' length. It keeps two kinds of content and treats them differently. Everything else is left out.

## Answers: what the outlet reports, as an option and its sentence

For each question, each answer the outlet gives its reader:

- **`answer`** — the letter of the option that is the outlet's answer: an article says it, in so many words or plainly in substance. An article that only touches the matter gives no answer: reporting that something was said, proposed or done is not saying how to judge it. One entry per question and answer. When none of the options is its answer, `other_answer`: the answer in a few English words. An answer that amounts to an option is that option, whatever its wording; an outlet has at most one `other_answer` answer to a question.
- **`voice`** — `own` when the outlet states it as fact in its own words, whether or not it also reports it from a source; `attributed` when it reports it as said by someone, with **`attributed_to`**: the name and role of who said it, as a short noun phrase with no brackets and no explanation. What they said is not part of it. An attribution may stand once for the whole article.
- **`quote_article`**, **`quote_bounds`** and **`english`** — the one sentence that gives the answer, marked as a position's is below.
- **`articles`** — the `ref` of each article that carries it, the one that says it most plainly first.
- **`earlier_answer`** — filled only when an earlier article of the outlet gave another answer that a later one replaced: the earlier letter or words. Otherwise it is empty.

An outlet that gives its reader two answers to a question, each from its own source, has two entries. A question no article addresses has none.

## Position: the outlet's words

A position is a statement that tells the reader how to judge the event or whom to hold responsible, where a fact only tells what happened. It may be the outlet's own, or that of a voice the outlet chose to carry. What answers one of the questions stands in `answers` and is never repeated as a position; a position adds a judgement the options do not hold. What the outlet tells its reader on a matter of slant that none of the questions asks about is a position too, as a judgement or as a claim of fact: what kind of event this is, who did it or stands behind it and who they are, why, whether a central claim is established, what it means. Positions commonly take these forms, and `kind` names the one that fits: `blame` or `credit`, `judgement` (irony and ridicule included), `label` (a term that carries a judgement), `doubt` (distance put on someone's claim: quotation marks around a term, a word of doubt, a rebuttal set against it), `motive` (why someone is said to have acted), `reply` (the answer of the accused or the other side), `context` (an earlier event or pattern that the outlet itself ties to this one, in its own words, so that the reader reads this one a certain way; background that is merely reported beside the event is not a position), `call` (what is said must be done), `stakes` (what the event is said to mean or lead to). When a statement meets the test and none of these fits, name its kind in a word of your own.

Each position:

- **`point`** — what it says, in one short English sentence.
- **`voice`** — `own`, or `attributed` with **`attributed_to`**: who, and their side, in a few words.
- **`quote_article`** and **`quote_bounds`** — the article `ref` and the opening and closing words (`first_words` and `last_words`) of the one sentence that carries it, copied exactly, each long enough to be found in that article. A few words are given whole in `first_words`, with `last_words` empty.
- **`english`** — the words `quote_bounds` marks, in English, faithful and whole and with nothing added, when the article is not in English.
- **`articles`** — the `ref` of each article that carries it, the article of `quote_article` first.

One judgement is one item, however many articles repeat it, in whatever words, and whoever the outlet has say it: take its plainest statement, the outlet's own before a carried one. Keep only the positions that mark this outlet's slant: what a reader would remember of how it told the event. A routine statement by an official, a courtesy, a general remark about the times is not one. List the positions by how strongly each marks this outlet's own slant, the strongest first: what the outlet says itself and returns to comes before what a voice it carried said once. An account holds a handful at most, and an outlet that only reports has none.

## Left out

Material about another matter. Detail that fills in an answer. Counts and what replaced them. Background. The recap repeated from article to article. A quotation that reports a fact and takes no position. Procedure, schedules, what happened next.

## When `account` is given

`account` is the outlet's account from the articles already read, each position under an `id` and each answer with the time of the latest article that carries it. The articles given are those not yet read; one may be older than articles already read. Return what they add, and nothing the account already holds:

- `answers`: each answer an added article gives, with the added articles alone in `articles`. An answer the account already holds is returned the same way. Where the outlet stands is what its latest article says: when an added answer replaces a kept one, `earlier_answer` names the kept one; an added answer that a kept answer from a later article has replaced is not returned.
- `repeated`: each kept position an added article repeats, its `id` with the added `ref`s.
- `positions`: each position the account does not hold.

Articles that add nothing return empty lists.

## Output

Compact JSON in this shape. Every key is always present; a key with nothing to say is empty (`""`, `[]`).

```json
{"answers":[{"question":"q1","answer":"a","other_answer":"","voice":"attributed","attributed_to":"...","earlier_answer":"b","quote_article":"a1","quote_bounds":{"first_words":"...","last_words":"..."},"english":"...","articles":["a1","a3"]},{"question":"q2","answer":"","other_answer":"...","voice":"own","attributed_to":"","earlier_answer":"","quote_article":"a2","quote_bounds":{"first_words":"...","last_words":"..."},"english":"...","articles":["a2"]}],"positions":[{"kind":"blame","point":"...","voice":"own","attributed_to":"","quote_article":"a2","quote_bounds":{"first_words":"...","last_words":"..."},"english":"...","articles":["a2","a4"]}],"repeated":[{"position":"p1","articles":["a5"]}]}
```

`repeated` is empty when `account` is not given.
