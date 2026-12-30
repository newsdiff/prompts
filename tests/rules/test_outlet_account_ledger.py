"""The fixed rules of workflow 1, the outlet account ledger. Every outlet, person and place is invented.

An answer is written as in the ledger: q1a is option a of question 1, "q1o:grain dust" an answer to it in other words.
e1, e2 are the entries of one account in the order they were made; a1, a2 are an outlet's articles."""
import pytest
from load import Rules
from records import BULLETIN, COURIER, DISPATCH

rules = Rules("outlet_account_ledger")

QUESTIONS = {"summary": "A fire destroyed two silos at Port Callis.", "questions": [
    {"id": "q1", "question": "What caused the fire?", "options": [
        {"letter": "a", "text": "an electrical fault"}, {"letter": "b", "text": "arson"},
        {"letter": "c", "text": "an explosion of grain dust"}]},
    {"id": "q3", "question": "Was the alarm raised in time?", "options": [
        {"letter": "a", "text": "it was raised late"}, {"letter": "b", "text": "it was raised in time"}]}]}
NO_QUESTIONS = {"summary": "", "questions": []}
NINE = "2031-03-04T09:00:00+00:00"


def article(outlet, ref, **own):
    return {"outlet": outlet["id"], "ref": ref, "published": NINE, "lang": "en", "headline": "Silos burn",
            "headline_english": "Silos burn", "gist": "Two silos burned.", "body": "Two silos burned in the night.",
            "cut": False, "unread": False, **own}


def words(id, by, article, quote):
    """What an answer holds in a reading and in an account alike. `by` is the speaker, "" one without a name, and None
    the outlet's own voice."""
    option, _, other = id.partition(":")
    return {"question": option[:2], "answer": option[2:].removesuffix("o"), "other_answer": other,
            "voice": "own" if by is None else "attributed", "attributed_to": by or "", "articles": [article],
            "quote_article": article, "english": "", "quote": quote}


def said(id, by=None, *, article="a2", instead_of="", quote="new words"):
    """An answer in a new reading. `instead_of` is the earlier answer it is said to replace."""
    return {**words(id, by, article, quote), "earlier_answer": instead_of}


def kept(entry, id, by=None, *, article="a1", instead_of="", replaced_by="", quote="old words", **own):
    """An answer in an account."""
    return {"id": id.partition(":")[0], "entry": entry, **words(id, by, article, quote), "earlier_answer": instead_of,
            "replaced_by": replaced_by, **own}


def position(id, *articles, point="The port ignored warnings", quote="old words"):
    return {"id": id, "kind": "blame", "point": point, "voice": "own", "attributed_to": "", "articles": list(articles),
            "quote_article": articles[0], "english": "", "quote": quote}


def account(outlet, *answers, positions=(), next_position=1):
    return {"outlet": outlet["id"], "next_position": next_position, "answers": list(answers),
            "positions": list(positions)}


# --- an article that left the development ----------------------------------------------------------------------------


def after_leaving(articles, *accounts):
    """The accounts when only these articles are left."""
    return rules.drop_articles_that_left(articles=articles, accounts=accounts)["accounts"]


def test_what_only_the_article_that_left_said_goes():
    """The answer on the cause was in both articles and stays, without the sentence quoted from the one that left."""
    cause = kept("e1", "q1b", articles=["a1", "a2"], quote_article="a2", english="Someone set them alight.")
    alarm = kept("e2", "q3a", article="a2")
    assert after_leaving(
        [article(BULLETIN, "a1")],
        account(BULLETIN, cause, alarm, positions=[position("p1", "a2")], next_position=2),
    ) == [account(BULLETIN, kept("e1", "q1b", quote_article="", quote=""), next_position=2)]


def test_the_earlier_answer_stands_again_when_the_later_one_goes():
    """The outlet first said a fault, later arson. The later article leaves, so the fault is its answer again."""
    assert after_leaving(
        [article(BULLETIN, "a1")],
        account(BULLETIN, kept("e1", "q1a", replaced_by="e2"), kept("e2", "q1b", article="a2", instead_of="a")),
    ) == [account(BULLETIN, kept("e1", "q1a"))]


def test_an_answer_stays_replaced_while_another_speaker_gives_the_later_one():
    """Two speakers gave the later answer in two articles. One article leaves, and the other speaker still gives it."""
    vale = kept("e3", "q1b", "Tomas Vale", article="a3", instead_of="a")
    assert after_leaving(
        [article(BULLETIN, "a1"), article(BULLETIN, "a3")],
        account(BULLETIN, kept("e1", "q1a", "the fire service", replaced_by="e2"),
                kept("e2", "q1b", "the harbour police", article="a2", instead_of="a"), vale),
    ) == [account(BULLETIN, kept("e1", "q1a", "the fire service", replaced_by="e3"), vale)]


def test_an_article_label_counts_within_its_own_outlet():
    """Two outlets each had an article a1, and only the Bulletin's is left: the Courier's statement goes."""
    alarm = kept("e1", "q3a")
    assert after_leaving([article(BULLETIN, "a1")], account(COURIER, alarm), account(BULLETIN, alarm)) == [
        account(COURIER), account(BULLETIN, alarm)]


def test_when_the_middle_answer_goes_the_first_is_replaced_by_the_last():
    """The outlet changed its answer twice, and only the middle article leaves: the first answer does not come back."""
    last = kept("e3", "q1o:a dust explosion", article="a3", instead_of="b")
    assert after_leaving(
        [article(BULLETIN, "a1"), article(BULLETIN, "a3")],
        account(BULLETIN, kept("e1", "q1a", replaced_by="e2"),
                kept("e2", "q1b", article="a2", instead_of="a", replaced_by="e3"), last),
    ) == [account(BULLETIN, kept("e1", "q1a", replaced_by="e3"), last)]


def test_the_first_answer_stands_again_when_the_last_follows_the_middle_one_out():
    """The middle answer left before. Now the article of the last one leaves too."""
    assert after_leaving(
        [article(BULLETIN, "a1")],
        account(BULLETIN, kept("e1", "q1a", replaced_by="e3"),
                kept("e3", "q1o:a dust explosion", article="a3", instead_of="b")),
    ) == [account(BULLETIN, kept("e1", "q1a"))]


def test_only_what_the_leaving_answer_had_replaced_stands_again():
    """All four answers have the id q1o. The last had replaced the second and a speaker's: these two stand again, and
    the first stays replaced by the second."""
    first = kept("e1", "q1o:a short circuit", replaced_by="e2")
    assert after_leaving(
        [article(BULLETIN, "a1"), article(BULLETIN, "a2")],
        account(BULLETIN, first, kept("e2", "q1o:grain dust", article="a2", replaced_by="e4"),
                kept("e3", "q1o:a cigarette", "Tomas Vale", article="a2", replaced_by="e4"),
                kept("e4", "q1o:a ship's flare", article="a3", instead_of="a cigarette")),
    ) == [account(BULLETIN, first, kept("e2", "q1o:grain dust", article="a2"),
                  kept("e3", "q1o:a cigarette", "Tomas Vale", article="a2"))]


# --- what the prompt that asks the questions is given ----------------------------------------------------------------


def test_the_questions_are_asked_on_a_summary_of_every_article():
    """Two outlets have one article each. The prompt is given headlines and short summaries, never an article's text."""
    assert rules.event_questions_input(
        title="Fire at Port Callis", outlets=[COURIER, DISPATCH], event_questions=NO_QUESTIONS,
        articles=[article(COURIER, "a1", gist="An electrical fault."),
                  article(DISPATCH, "a1", headline="Взрыв в порту", headline_english="Explosion",
                          gist="Dust exploded.")],
    ) == {"form": "new", "input": {"title": "Fire at Port Callis", "outlets": [COURIER, DISPATCH], "articles": [
        {"outlet": 1, "published": NINE, "headline_english": "Silos burn", "gist": "An electrical fault."},
        {"outlet": 2, "published": NINE, "headline_english": "Explosion", "gist": "Dust exploded."}]}}


def test_questions_that_are_kept_are_not_asked_again():
    """The questions were asked at the first analysis: no call is made, whatever articles have come since."""
    assert rules.event_questions_input(title="Fire", outlets=[COURIER], event_questions=QUESTIONS,
                                       articles=[article(COURIER, "a1", unread=True)]) == {}


# --- what the prompt that reads an outlet is given -------------------------------------------------------------------


def reading_of(outlet, articles, *accounts):
    return rules.outlet_account_input(item=outlet, event_questions=QUESTIONS, articles=articles, accounts=accounts)


def as_read(article):
    return {field: article[field] for field in ("ref", "published", "headline", "cut", "body")}


def test_an_outlet_read_before_is_read_with_what_it_said():
    """The prompt is given the outlet's new article alone, and its answers and positions till now without their quoted
    sentences."""
    new = article(DISPATCH, "a2", headline="Fault found", unread=True)
    assert reading_of(
        DISPATCH, [article(COURIER, "a1", unread=True), article(DISPATCH, "a1"), new], account(COURIER),
        account(DISPATCH, kept("e1", "q1o:a dust explosion"), positions=[position("p1", "a1")]),
    ) == {"form": "update", "input": {
        "event_questions": QUESTIONS, "outlet": DISPATCH, "articles": [as_read(new)], "account": {
            "answers": [{"question": "q1", "answer": "", "other_answer": "a dust explosion", "voice": "own",
                         "attributed_to": "", "earlier_answer": "", "articles": ["a1"], "time": NINE}],
            "positions": [{"id": "p1", "kind": "blame", "point": "The port ignored warnings", "voice": "own",
                           "attributed_to": "", "articles": ["a1"]}]}}}


def test_an_outlet_never_read_is_given_nothing_from_before():
    """The outlet has no account yet: the prompt is given its article and the questions."""
    new = article(COURIER, "a1", unread=True)
    assert reading_of(COURIER, [new, article(DISPATCH, "a1", unread=True)]) == {
        "form": "new", "input": {"event_questions": QUESTIONS, "outlet": COURIER, "articles": [as_read(new)]}}


def test_a_replaced_answer_is_left_out_and_the_time_is_that_of_the_later_article():
    """The answer that stands is in two articles. a1 shows the later hour on the clock, but in its time zone it is the
    earlier one."""
    given = reading_of(
        BULLETIN,
        [article(BULLETIN, "a1", published="2031-03-05T01:30:00+02:00"),
         article(BULLETIN, "a2", published="2031-03-04T23:45:00+00:00"), article(BULLETIN, "a3", unread=True)],
        account(BULLETIN, kept("e1", "q1a", replaced_by="e2"),
                kept("e2", "q1b", articles=["a1", "a2"], instead_of="a")))
    assert [(a["answer"], a["time"]) for a in given["input"]["account"]["answers"]] == [
        ("b", "2031-03-04T23:45:00+00:00")]


def test_an_outlet_with_nothing_unread_is_not_read():
    """Another outlet has an unread article, and still no call is made for this one."""
    assert reading_of(DISPATCH, [article(COURIER, "a1", unread=True), article(DISPATCH, "a1")]) == {}


# --- a new reading is laid into the account --------------------------------------------------------------------------


def after_reading(before, *answers, positions=(), repeated=(), outlet=BULLETIN):
    """The outlet's account after a reading; `before` is None for an outlet that has none."""
    (after,) = rules.lay_readings_into_accounts(
        event_questions=QUESTIONS, accounts=[before] if before else [],
        readings=[{"item": outlet, "answer": {"answers": answers, "positions": positions, "repeated": repeated}}],
    )["accounts"]
    return after


def replaced(before, *answers):
    """Which entries are replaced by which, when these answers join those before."""
    after = after_reading(account(BULLETIN, *before), *answers)
    return {a["entry"]: a["replaced_by"] for a in after["answers"] if a["replaced_by"]}


def test_an_outlet_read_for_the_first_time_gets_an_account():
    """An account is opened with the outlet's answer and its first position, number 1."""
    new = position("", "a2", quote="new words")
    assert after_reading(None, said("q1a", "investigators"), positions=[new], outlet=COURIER) == account(
        COURIER, kept("e1", "q1a", "investigators", article="a2", quote="new words"),
        positions=[{**new, "id": "p1"}], next_position=2)


def test_an_answer_the_outlet_has_changed_is_kept_and_marked_as_replaced():
    """The outlet first blamed a dust explosion and now an electrical fault."""
    old = kept("e1", "q1o:a dust explosion")
    assert after_reading(account(BULLETIN, old), said("q1a", instead_of="a dust explosion")) == account(
        BULLETIN, {**old, "replaced_by": "e2"},
        kept("e2", "q1a", article="a2", instead_of="a dust explosion", quote="new words"))


def test_the_same_answer_again_gains_the_article_and_keeps_its_sentence():
    """A second article gives the answer the outlet already gave, from the same speaker."""
    assert after_reading(account(BULLETIN, kept("e1", "q1a", "investigators")), said("q1a", "investigators")) == (
        account(BULLETIN, kept("e1", "q1a", "investigators", articles=["a1", "a2"])))


def test_the_same_answer_in_another_voice_is_a_line_of_its_own():
    """The outlet had the answer from investigators and now says it itself: both stand."""
    old = kept("e1", "q1o:grain dust", "investigators")
    assert after_reading(account(BULLETIN, old), said("q1o:grain dust")) == account(
        BULLETIN, old, kept("e2", "q1o:grain dust", article="a2", quote="new words"))


def test_an_answer_named_by_its_letter_is_replaced_in_every_voice():
    """The outlet had said a fault itself and from the fire service, and now says arson instead of a. Its answer to the
    other question is not touched."""
    before = [kept("e1", "q1a", "the fire service"), kept("e2", "q1a"), kept("e3", "q3a")]
    assert replaced(before, said("q1b", instead_of="a")) == {"e1": "e4", "e2": "e4"}


def test_an_answer_named_by_the_words_of_its_option_is_replaced():
    """The new answer names the old one as "An electrical fault", not as a. The speaker's answer was not named and
    still counts."""
    before = [kept("e1", "q1a"), kept("e2", "q1o:a dust explosion", "Tomas Vale")]
    assert replaced(before, said("q1b", instead_of="An electrical fault")) == {"e1": "e3"}


def test_only_the_answer_that_is_named_is_replaced():
    """The outlet had said arson, and quoted a speaker on a dust explosion. It now says a fault instead of arson."""
    before = [kept("e1", "q1b"), kept("e2", "q1o:a dust explosion", "Tomas Vale")]
    assert replaced(before, said("q1a", instead_of="b")) == {"e1": "e3"}


def test_an_answer_in_other_words_can_replace_an_offered_one():
    """The outlet had chosen one of the options and now says in words of its own that it was something else."""
    assert replaced([kept("e1", "q1a")], said("q1o:a dust explosion", instead_of="a")) == {"e1": "e2"}


def test_new_words_of_one_voice_take_the_place_of_its_old_words():
    """The outlet answers in its own words for the second time. Only one such answer counts in one voice."""
    assert replaced([kept("e1", "q1o:grain dust")], said("q1o:an explosion of grain dust")) == {"e1": "e2"}


def test_two_speakers_can_differ_and_two_without_a_name_may_be_two_people():
    """The outlet had the words of Tomas Vale and of a nameless person, and reports the harbour master and a nameless
    person: all four answers count."""
    before = [kept("e1", "q1o:a dust explosion", "Tomas Vale"), kept("e2", "q1o:a cigarette", "")]
    assert replaced(before, said("q1o:a ship's flare", "the harbour master"), said("q1o:sparks", "")) == {}


def test_a_speaker_changes_his_words():
    """Vale now blames a cable, which replaces his own words alone. The harbour master's are replaced by the answer
    that names them."""
    before = [kept("e1", "q1o:a dust explosion", "Tomas Vale"), kept("e2", "q1o:a cigarette", "the harbour master")]
    assert replaced(before, said("q1o:a burning cable", "Tomas Vale"),
                    said("q1o:a ship's flare", instead_of="a cigarette")) == {"e1": "e3", "e2": "e4"}


def test_an_outlet_returns_to_an_answer_it_had_left():
    """From a fault to arson and back: the fault gets a new line and the old line is not brought back. On the alarm, the
    words the outlet had left before stay replaced by what replaced them then."""
    before = [kept("e1", "q1a", replaced_by="e2"), kept("e2", "q1b", instead_of="a"),
              kept("e3", "q3o:an hour late", replaced_by="e4"), kept("e4", "q3b", instead_of="an hour late")]
    assert replaced(before, said("q1a", instead_of="b"), said("q3o:twenty minutes late", instead_of="b")) == {
        "e1": "e2", "e2": "e5", "e3": "e4", "e4": "e6"}


def test_of_two_answers_that_replace_each_other_the_first_stands():
    """One reading says a instead of b, and b instead of a. The outlet must not lose both."""
    assert replaced([], said("q1a", "investigators", instead_of="b"), said("q1b", instead_of="a")) == {"e2": "e1"}


def test_of_three_answers_that_replace_each_other_in_a_circle_one_stands():
    """The one whose replacement would close the circle stands."""
    assert replaced([], said("q1a", "investigators", instead_of="c"), said("q1b", instead_of="a"),
                    said("q1c", "the operator", instead_of="b")) == {"e1": "e2", "e3": "e1"}


def test_a_repeated_position_gains_the_article_and_no_number_is_given_twice():
    """The new position gets number 4, though 2 is free: 2 was given to a position that is gone."""
    new = position("", "a2", point="The crews were fast")
    before = account(BULLETIN, positions=[position("p1", "a1"), position("p3", "a1")], next_position=4)
    assert after_reading(before, positions=[new], repeated=[{"position": "p1", "articles": ["a2"]}]) == account(
        BULLETIN, positions=[position("p1", "a1", "a2"), position("p3", "a1"), {**new, "id": "p4"}], next_position=5)


def test_an_answer_to_a_question_never_asked_stops_the_run():
    """Such a reading cannot be trusted, and nothing of it is stored."""
    with pytest.raises(KeyError, match="'q9'"):
        after_reading(account(BULLETIN), said("q9a"))


def test_a_repeated_position_that_is_not_there_stops_the_run():
    """The reading repeats a position that the outlet's account does not hold."""
    with pytest.raises(KeyError, match="'p9'"):
        after_reading(account(BULLETIN), repeated=[{"position": "p9", "articles": ["a2"]}])


# --- the ledger ------------------------------------------------------------------------------------------------------


def test_the_ledger_is_given_two_lists_with_each_outlets_name_and_language():
    """One outlet has an answer, the other a position. The ledger of last time goes along as it was kept."""
    unused = dict.fromkeys(("question", "answer", "other_answer", "earlier_answer", "replaced_by", "kind", "point"), "")
    answer, blame, last = kept("e1", "q1a", "investigators"), position("p1", "a1"), [{"name": "2.p1"}]
    assert rules.ledger_input(
        outlets=[COURIER, DISPATCH], articles=[article(COURIER, "a1"), article(DISPATCH, "a1", lang="ru")],
        event_questions=QUESTIONS, accounts=[account(COURIER, answer), account(DISPATCH, positions=[blame])],
        last_ledger=last,
    ) == {"now": {
        "outlets": [COURIER, DISPATCH], "questions": QUESTIONS["questions"],
        "answers": [{**unused, **answer, "outlet": 1, "outlet_name": "The Callis Courier", "quote_lang": "en"}],
        "positions": [{**unused, **blame, "outlet": 2, "outlet_name": "Vessmark Dispatch", "quote_lang": "ru"}],
    }, "before": last}


def test_a_statement_that_lost_its_sentence_has_no_language():
    """The article it was quoted from has left the development."""
    bare = kept("e1", "q1a", quote_article="", quote="")
    given = rules.ledger_input(outlets=[COURIER], articles=[article(COURIER, "a1")], event_questions=QUESTIONS,
                               accounts=[account(COURIER, bare)], last_ledger=[])
    assert given["now"]["answers"][0]["quote_lang"] == ""


def test_articles_are_counted_and_the_ledger_is_kept():
    """The Bulletin has two articles, and of one of them only the opening is held."""
    articles = [article(COURIER, "a1"), article(BULLETIN, "a1"), article(BULLETIN, "a2", cut=True)]
    assert rules.finish_ledger(outlets=[COURIER, BULLETIN], articles=articles, ledger={"statements": ["1.q1a"]}) == {
        "outlets_counted": [{**COURIER, "article_count": 1, "cut_count": 0},
                            {**BULLETIN, "article_count": 2, "cut_count": 1}],
        "last_ledger": ["1.q1a"]}
