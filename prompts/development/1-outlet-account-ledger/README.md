*This page is written by `cheapshot test --write` from the files of this folder. Change those, not this page.*

# 1-outlet-account-ledger

What questions the event raises, what each outlet tells its reader, and all accounts side by side.

A development is one piece of news inside 48 hours as several outlets report it.
What the model writes from one outlet's unread articles is a reading; that outlet's
account holds all its readings put together. A statement is either an answer to one of the
questions, or a position, which tells the reader how to judge the news. An answer is one of
the options offered with the question, or is given in other words. The ledger is the
statements of all outlets, set side by side.
In the tests q1a is option a of question 1, q1o an answer to it in other words, p1 an
outlet's first position and a1 its first article.
The fixed rules are tested in [test_outlet_account_ledger.py](../../../tests/rules/test_outlet_account_ledger.py).
Every outlet, person, place and country code (XA, XB) in the tests is invented.

## 1. Take out what was said only in articles that no longer belong to this news

A fixed rule.

- Reads: `articles`, `accounts`
- Writes: `accounts`

> When an article no longer belongs to the development, what only it said is taken out. If that was an answer that had replaced an earlier one, the earlier one stands again, unless the outlet has changed its answer once more or still gives the later one in another article: then it is that answer the earlier one is replaced by, and it stands again when that one leaves too. A statement other articles also carry stays, without the sentence quoted from the article that left.

## 2. List the questions the news raises

A model, by the prompt [event-questions](event-questions/), only when no event questions are kept yet.

- Reads: `title`, `outlets`, `articles`, `event_questions`
- Writes: `event_questions`

What it is given:

> While no questions are kept, the prompt that asks them is given a short summary of every article, never the article.

## 3. Record what each outlet tells its reader

A model, by the prompt [outlet-account](outlet-account/), only when the outlet has an unread article.

- Reads: `event_questions`, `articles`, `accounts`, `outlets`
- Writes: `readings`

What it is given:

> The prompt that reads an outlet is given the questions, the outlet's unread articles and, if it was read before, what it said till now.

## 4. Add what each outlet newly says to its account, and mark the answers it has changed

A fixed rule.

- Reads: `event_questions`, `accounts`, `readings`
- Writes: `accounts`

> What an outlet newly says is added to its account, and an answer it has since changed is marked as replaced.

## 5. Lay all outlets' statements side by side and note what is new, changed or gone

Printed by the layout [ledger-layout.yaml](ledger-layout.yaml).

- Reads: `outlets`, `articles`, `event_questions`, `accounts`, `last_ledger`
- Writes: `ledger`

What it is given:

> The answers and the positions of all outlets are put in two lists, each line with its outlet's name and the language of its quoted sentence. The ledger of last time goes with them, to show what has changed.

## 6. Count each outlet's articles, and keep the ledger to compare with next time

A fixed rule.

- Reads: `outlets`, `articles`, `ledger`
- Writes: `outlets_counted`, `last_ledger`

> For each outlet its articles are counted, and also those of which only the opening is held; the ledger's statements are kept for the next run.
