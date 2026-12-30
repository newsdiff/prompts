"""The fixed rules of the outlet account ledger; how a rule is called: docs/workflows.md."""
from datetime import datetime

from rule_tools import NO_CALL, only


def drop_articles_that_left(articles, accounts):
    """When an article no longer belongs to the development, what only it said is taken out. If that was an answer that
    had replaced an earlier one, the earlier one stands again, unless the outlet has changed its answer once more or
    still gives the later one in another article: then it is that answer the earlier one is replaced by, and it stands
    again when that one leaves too. A statement other articles also carry stays, without the sentence quoted from the
    article that left."""
    for account in accounts:
        held = {a["ref"] for a in articles if a["outlet"] == account["outlet"]}
        for statement in account["answers"] + account["positions"]:
            statement["articles"] = [ref for ref in statement["articles"] if ref in held]
            if statement["quote_article"] not in held:
                statement.update(quote_article="", quote="", english="")
        account["positions"] = [p for p in account["positions"] if p["articles"]]
        for gone in [a for a in account["answers"] if not a["articles"]]:
            account["answers"].remove(gone)
            still_given = next((a["entry"] for a in account["answers"] if stands(a) and same_answer(a, gone)), "")
            for old in account["answers"]:
                if old["replaced_by"] == gone["entry"]:
                    old["replaced_by"] = gone["replaced_by"] or still_given
    return {"accounts": accounts}


def event_questions_input(title, outlets, articles, event_questions):
    """While no questions are kept, the prompt that asks them is given a short summary of every article, never the
    article."""
    if event_questions["questions"]:
        return NO_CALL
    return {"form": "new", "input": {
        "title": title, "outlets": outlets,
        "articles": [only(a, "outlet", "published", "headline_english", "gist") for a in articles]}}


def outlet_account_input(item, event_questions, articles, accounts):
    """The prompt that reads an outlet is given the questions, the outlet's unread articles and, if it was read before,
    what it said till now."""
    mine = [a for a in articles if a["outlet"] == item["id"]]
    unread = [a for a in mine if a["unread"]]
    if not unread:
        return NO_CALL
    given = {"event_questions": event_questions, "outlet": item,
             "articles": [only(a, "ref", "published", "headline", "cut", "body") for a in unread]}
    account = next((a for a in accounts if a["outlet"] == item["id"]), None)
    if account is None:
        return {"form": "new", "input": given}
    published = {a["ref"]: a["published"] for a in mine}
    given["account"] = {
        "answers": [{**only(a, "question", "answer", "other_answer", "voice", "attributed_to", "earlier_answer",
                            "articles"),
                     # An update is given the unread articles only, and articles are numbered in the order of reading,
                     # not of publication: without the time the model could not tell whether a late article is older
                     # than a kept answer.
                     "time": max((published[ref] for ref in a["articles"]), key=datetime.fromisoformat)}
                    for a in account["answers"] if stands(a)],
        "positions": [only(p, "id", "kind", "point", "voice", "attributed_to", "articles")
                      for p in account["positions"]]}
    return {"form": "update", "input": given}


def lay_readings_into_accounts(event_questions, accounts, readings):
    """What an outlet newly says is added to its account, and an answer it has since changed is marked as replaced."""
    options = {q["id"]: {o["letter"]: o["text"] for o in q["options"]} for q in event_questions["questions"]}
    for reading in readings:
        account = account_of(reading["item"]["id"], accounts)
        added = [(new, add_or_join_answer(account, new)) for new in reading["answer"]["answers"]]
        for new, entry in added:               # only now that every answer of the reading is in
            mark_replaced_answers(account, new, entry, options[new["question"]])
        positions = {p["id"]: p for p in account["positions"]}
        for repeated in reading["answer"]["repeated"]:
            join_articles(positions[repeated["position"]], repeated)
        for new in reading["answer"]["positions"]:
            add_position(account, new)
    return {"accounts": accounts}


SENTENCE = ("articles", "quote_article", "english", "quote")
SAME_ANSWER = ("question", "answer", "other_answer", "voice", "attributed_to")


def account_of(outlet, accounts):
    """The outlet's account; an empty one is opened when it has none."""
    for account in accounts:
        if account["outlet"] == outlet:
            return account
    accounts.append({"outlet": outlet, "next_position": 1, "answers": [], "positions": []})
    return accounts[-1]


def add_or_join_answer(account, new):
    """An answer the account already holds, in the same voice, only gains the articles; any other is added."""
    for old in account["answers"]:
        if stands(old) and only(old, *SAME_ANSWER) == only(new, *SAME_ANSWER):
            join_articles(old, new)
            return old
    # An id can stand on several answers, two speakers' or two in the outlet's own words, so what replaces what is kept
    # by a label of its own.
    label = f"e{1 + max((int(a['entry'][1:]) for a in account['answers']), default=0)}"
    account["answers"].append({"id": new["question"] + (new["answer"] or "o"), "entry": label,
                               **only(new, *SAME_ANSWER, "earlier_answer", *SENTENCE), "replaced_by": ""})
    return account["answers"][-1]


def mark_replaced_answers(account, new, entry, options):
    """An answer that takes the place of earlier ones to its question marks them, whoever the outlet had say them. It
    marks none that already took its own place, directly or through others: of answers that replace each other in a
    circle one must stand."""
    for old in account["answers"]:
        if (stands(old) and old["question"] == new["question"] and replaces(new, old, options)
                and old["entry"] != last_in_its_place(account, entry)):
            old["replaced_by"] = entry["entry"]


def last_in_its_place(account, answer):
    """The entry of the answer that stands where this one stood; its own when no other took its place."""
    by_entry = {a["entry"]: a for a in account["answers"]}
    while not stands(answer):
        answer = by_entry[answer["replaced_by"]]
    return answer["entry"]


def replaces(new, old, options):
    """Whether the new answer takes the place of the old one, both being answers to one question: it names the old one,
    by its letter or by its words, or both are in the outlet's own words and in the same voice."""
    if same_answer(new, old):
        return False
    names = [old["answer"], options.get(old["answer"], ""), old["other_answer"]]
    named = new["earlier_answer"].strip().casefold()
    if named and named in [name.strip().casefold() for name in names]:
        return True
    return bool(new["other_answer"] and old["other_answer"]) and same_voice(new, old)


def same_answer(one, other):
    """Whether two answers say the same, whoever says it."""
    return only(one, "question", "answer", "other_answer") == only(other, "question", "answer", "other_answer")


def same_voice(one, other):
    """Whether both are the outlet's own, or of one named speaker. Two speakers without a name may be two people."""
    return only(one, "voice", "attributed_to") == only(other, "voice", "attributed_to") and (
        one["voice"] == "own" or one["attributed_to"] != "")


def add_position(account, new):
    """A new position gets the outlet's next number, which is never given twice."""
    account["positions"].append({"id": f"p{account['next_position']}",
                                 **only(new, "kind", "point", "voice", "attributed_to", *SENTENCE)})
    account["next_position"] += 1


def join_articles(statement, more):
    """The statement gains the articles it does not have yet."""
    statement["articles"] += [ref for ref in more["articles"] if ref not in statement["articles"]]


def stands(answer):
    """Whether no later answer has taken its place."""
    return answer["replaced_by"] == ""


# last_ledger is one list of both kinds, and every item of a record has every key (docs/answer-shape-rules.md)
UNUSED = dict.fromkeys(("question", "answer", "other_answer", "earlier_answer", "replaced_by", "kind", "point"), "")


def ledger_input(outlets, articles, event_questions, accounts, last_ledger):
    """The answers and the positions of all outlets are put in two lists, each line with its outlet's name and the
    language of its quoted sentence. The ledger of last time goes with them, to show what has changed."""
    names = {o["id"]: o["name"] for o in outlets}
    lang = {(a["outlet"], a["ref"]): a["lang"] for a in articles}
    lists = {kind: [{**UNUSED, **s, "outlet": account["outlet"], "outlet_name": names[account["outlet"]],
                     "quote_lang": lang.get((account["outlet"], s["quote_article"]), "")}
                    for account in accounts for s in account[kind]] for kind in ("answers", "positions")}
    return {"now": {"outlets": outlets, "questions": event_questions["questions"], **lists}, "before": last_ledger}


def finish_ledger(outlets, articles, ledger):
    """For each outlet its articles are counted, and also those of which only the opening is held; the ledger's
    statements are kept for the next run."""
    counted = []
    for outlet in outlets:
        cut = [a["cut"] for a in articles if a["outlet"] == outlet["id"]]
        counted.append({**outlet, "article_count": len(cut), "cut_count": sum(cut)})
    return {"outlets_counted": counted, "last_ledger": ledger["statements"]}
