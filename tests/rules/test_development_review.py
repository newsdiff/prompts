"""The fixed rules of workflow 3, the development review. Every outlet, person and place is invented.

The review judges the differences found between the outlets that report a fire at Port Callis: whether each is sound,
and whether one of its sides has to be rejected."""
import pytest
from load import Rules
from records import BULLETIN, COURIER, DISPATCH, difference, quotation, side

rules = Rules("development_review")

FAULT = side("An electrical fault started it", "1.q1a", own=False)
ARSON = side("The silos were set alight", "3.q1b", quote="3.q1b")
LATE, WARNED, CREWS = (side("The alarm came late", "1.q3a"), side("The port ignored warnings", "2.p1"),
                       side("The crews saved the port", "3.p1"))
CAUSE = difference("d1", "contradictions", FAULT, ARSON, verdict="", reason="")
PORT = difference("d2", "framing", LATE, WARNED, CREWS, aspect="How the port is judged", verdict="", reason="")


def line(name, by=None, *, article="a1", quote="", english="", lang="en"):
    """A statement of the ledger. `by` is the speaker, "" one without a name, and None the outlet's own voice."""
    return {"name": name, "outlet": int(name[0]), "voice": "own" if by is None else "attributed",
            "attributed_to": by or "", "articles": [article], "quote_article": article, "quote": quote,
            "english": english, "quote_lang": lang}


INVESTIGATORS = line("1.q1a", "investigators", quote="A fault started it, investigators said")
BULLETIN_ITSELF = line("3.q1b", quote="The two silos were set alight")
VALE = line("3.q1b", "Tomas Vale", article="a2", quote="This was arson")
FOR_YEARS = line("2.p1", quote="Порт годами не замечал предупреждений", lang="ru",
                 english="For years the port did not notice the warnings.")


# --- what the prompt that judges is given ----------------------------------------------------------------------------


def review_of(*differences):
    return rules.review_input(title="Fire at Port Callis", summary="A fire destroyed two silos.",
                              outlets=[COURIER, BULLETIN], ledger={"statements": [INVESTIGATORS, FOR_YEARS,
                                                                                  BULLETIN_ITSELF, VALE]},
                              differences=differences)


def test_only_a_shown_difference_without_a_verdict_is_judged():
    """The one on the cause is new, one was judged before and one is not shown. The prompt is given who says each side
    of the new one and in which words."""
    judged, held_back = {**PORT, "verdict": "sound"}, {**PORT, "shown": False}

    def who_and_words(line):
        return {field: line[field] for field in ("name", "outlet", "voice", "attributed_to", "quote", "english")}

    assert review_of(judged, CAUSE, held_back) == {"form": "new", "input": {
        "title": "Fire at Port Callis", "summary": "A fire destroyed two silos.", "outlets": [COURIER, BULLETIN],
        "differences": [{"difference": "d1", "kind": "contradictions", "aspect": "", "note": "", "sides": [
            {"claim": "An electrical fault started it", "own_voice": False,
             "statements": [who_and_words(INVESTIGATORS)]},
            {"claim": "The silos were set alight", "own_voice": True,
             "statements": [who_and_words(BULLETIN_ITSELF), who_and_words(VALE)]}]}]}}


def test_with_nothing_to_judge_no_call_is_made():
    """Every shown difference has a verdict, and the one without is not shown."""
    assert review_of({**PORT, "verdict": "sound"}, {**CAUSE, "shown": False}) == {}


# --- which sides a review can reject ---------------------------------------------------------------------------------


def judged(id, verdict, *rejected, **own):
    """A verdict of the model. `rejected` holds the places of the sides it rejects, counted from 0."""
    return {"difference": id, "verdict": verdict, "class": "", "reason": "As the review sees it.",
            "rejected_sides": [{"side": place, "class": "single_voice"} for place in rejected], **own}


def faults(difference, *rejected, verdict="sound"):
    return rules.rejected_sides_can_go(input={"differences": [difference]}, answer={"verdicts": [
        judged(difference["difference"], verdict, *rejected)]})["faults"]


def test_one_of_three_sides_can_be_rejected():
    """Two sides are left."""
    assert faults(PORT, 2) == []


def test_a_sound_contradiction_is_kept_whole():
    """The review rejects nothing on it."""
    assert faults(CAUSE) == []


THREE_CAUSES = {**PORT, "kind": "contradictions"}
CANNOT_GO = pytest.mark.parametrize("difference, rejected", [
    pytest.param(THREE_CAUSES, [0], id="a side of a contradiction, where the outlets differ on what happened"),
    pytest.param(PORT, [3], id="a fourth side where there are three"),
    pytest.param(PORT, [2, 2], id="one side named twice"),
    pytest.param(PORT, [0, 1], id="two sides of three, and one alone is no difference"),
])


@CANNOT_GO
def test_a_rejection_that_cannot_be_carried_out_is_sent_back(difference, rejected):
    """The model is told that these sides of a sound difference cannot go."""
    assert faults(difference, *rejected) == [rules.told("rejected sides cannot go", difference="d2")]


def test_on_a_wrong_difference_a_rejected_side_is_no_fault():
    """The difference is held back whole, so nothing is lost by it."""
    assert faults(CAUSE, 1, verdict="wrong") == []


# --- the verdicts are recorded ---------------------------------------------------------------------------------------


def recorded(verdict, *differences):
    return rules.record_verdicts(review={"verdicts": [verdict]}, differences=differences)["differences"]


def test_a_sound_difference_is_shown_and_its_rejected_side_stays_on_record():
    """The third side is named as rejected. A difference the review was not asked about is untouched."""
    before = {**CAUSE, "verdict": "sound"}
    assert recorded(judged("d2", "sound", 2), before, PORT) == [
        before, {**PORT, "verdict": "sound", "reason": "As the review sees it.",
                 "rejected_sides": [{"side": 2, "class": "single_voice"}]}]


def test_a_weak_difference_is_held_back_with_the_reason():
    """It stays on record and is not shown."""
    assert recorded(judged("d1", "weak"), CAUSE) == [
        {**CAUSE, "shown": False, "verdict": "weak", "reason": "As the review sees it."}]


def test_a_wrong_difference_is_held_back_whole_with_what_was_rejected():
    """It has two sides and one is rejected: both stay, and the rejection is recorded as it was given."""
    assert recorded(judged("d1", "wrong", 1, **{"class": "single_voice"}), CAUSE) == [
        {**CAUSE, "shown": False, "verdict": "wrong", "class": "single_voice", "reason": "As the review sees it.",
         "rejected_sides": [{"side": 1, "class": "single_voice"}]}]


def test_a_verdict_on_a_difference_that_is_not_there_stops_the_run():
    """Such an answer cannot be trusted, and nothing of it is stored."""
    with pytest.raises(KeyError, match="'d9'"):
        recorded(judged("d9", "weak"), CAUSE)


@CANNOT_GO
def test_a_rejection_that_cannot_be_carried_out_stops_the_run(difference, rejected):
    """If the model repeats it although it was sent back, nothing is stored."""
    with pytest.raises(ValueError, match="'d2'"):
        recorded(judged("d2", "sound", *rejected), difference)


# --- each side gets its outlets, its articles and its quotation ------------------------------------------------------


def resolved(*sides, lines, outlets=(COURIER, BULLETIN), **own):
    """The sides of one difference and the quotations, when the ledger has these lines."""
    bare = [{**side, "outlets": [], "articles": []} for side in sides]
    after = rules.resolve_differences(outlets=outlets, ledger={"statements": lines},
                                      differences=[difference("d1", "framing", *bare, **own)])
    return after["differences"][0]["sides"], after["quotations"], after["single_country"]


def test_a_side_is_quoted_from_the_outlets_own_voice():
    """The Bulletin says it twice, in the words of Tomas Vale and in its own. The side is given the outlet once and both
    articles."""
    assert resolved(FAULT, ARSON, lines=[VALE, BULLETIN_ITSELF, INVESTIGATORS]) == (
        [FAULT, {**ARSON, "articles": ["3.a2", "3.a1"]}],
        [quotation("3.q1b", "The two silos were set alight")], False)


def test_a_named_speaker_is_quoted_when_the_outlets_own_sentence_is_missing():
    """The own sentence was not found in the article. Both sides quote the speaker, also the one that is worded as the
    outlets' own account."""
    arson = {**ARSON, "articles": ["3.a1", "3.a2"]}
    vale_says = {**arson, "claim": "It was arson, Tomas Vale says", "own_voice": False}
    assert resolved(arson, vale_says, lines=[line("3.q1b"), VALE]) == (
        [arson, vale_says], [quotation("3.q1b", "This was arson", article="3.a2")], False)


def test_a_foreign_sentence_without_its_english_is_not_shown():
    """No other speaker's words are put in its place under the outlet's name. A sentence with its English is quoted
    once, though two sides quote it."""
    fault = side("A fault", "2.q1a", quote="2.q1a", articles=["2.a2", "2.a1"])
    warnings, neglect = side("Warnings", "2.p1", quote="2.p1"), side("Neglect", "2.p1", quote="2.p1")
    lines = [line("2.q1a", article="a2", quote="Пожар начался из-за конвейера", lang="ru"),
             line("2.q1a", "Tomas Vale", quote="Виноват конвейер", english="The conveyor is to blame.", lang="ru"),
             FOR_YEARS]
    assert resolved(fault, warnings, neglect, lines=lines) == (
        [{**fault, "quote_from": ""}, warnings, neglect],
        [quotation("2.p1", FOR_YEARS["quote"], FOR_YEARS["english"])], False)


def test_a_speaker_without_a_name_is_never_quoted():
    """The outlet's own sentence was not found and the speaker has no name: the side stands without a quotation. Both
    outlets are of one country, and that is noted."""
    nameless = line("3.q1b", "", article="a2", quote="This was arson")
    assert resolved(ARSON, lines=[line("3.q1b"), nameless], outlets=[DISPATCH, BULLETIN]) == (
        [{**ARSON, "quote_from": "", "articles": ["3.a1", "3.a2"]}], [], True)


def test_a_rejected_side_is_filled_in_like_the_others():
    """An editor who restores it finds it whole. The second side names a sentence it does not rest on, and is not quoted
    from it."""
    warned = {**WARNED, "quote_from": "2.p1"}
    assert resolved(ARSON, {**FAULT, "quote_from": "2.p1"}, warned, lines=[BULLETIN_ITSELF, INVESTIGATORS, FOR_YEARS],
                    rejected=[2]) == (
        [ARSON, FAULT, warned], [quotation("3.q1b", "The two silos were set alight"),
                                 quotation("2.p1", FOR_YEARS["quote"], FOR_YEARS["english"])], False)


def test_an_english_sentence_is_not_given_twice():
    """The reading wrote an English version beside a sentence that is in English already: it is left out."""
    twice = {**BULLETIN_ITSELF, "english": "Two silos were set on fire"}
    assert resolved(ARSON, lines=[twice])[1] == [quotation("3.q1b", "The two silos were set alight")]
