"""The fixed rules of workflow 2, the development differentials. Every outlet, person and place is invented.

One development runs through the tests: a fire destroyed two silos at Port Callis. Three differences are kept of it, on
the cause, on how the port is judged, and on a warning that only one outlet reports."""
import pytest
from load import Rules
from records import BULLETIN, COURIER, difference, side

rules = Rules("development_differentials")

CAUSE = difference("d1", "contradictions", side("An electrical fault started it", "1.q1a", own=False),
                   side("The silos were set alight", "3.q1b", quote="3.q1b"))
PORT = difference("d2", "framing", side("The alarm came late", "1.q3a", "3.q3a"),
                  side("The port ignored warnings", "2.p1", quote="2.p1"), aspect="How the port is judged")
WARNING = difference("d3", "exclusives", side("The port had been warned", "2.p1", quote="2.p1"),
                     note="Only one outlet reports warnings.")
SUMMARY = "On 4 March a fire destroyed two silos."


def written(side):
    """A side as the prompt reads and writes it: its outlets and articles are filled in by the next workflow."""
    return {field: side[field] for field in ("claim", "statements", "own_voice", "quote_from")}


def found(kind, *sides, revises="", aspect="", note="", shown=True):
    """A difference in the model's answer; `revises` names the kept one that it rewords."""
    return {"revises": revises, "kind": kind, "aspect": aspect, "note": note, "shown": shown,
            "sides": [written(side) for side in sides]}


# --- what an editor decided by hand ----------------------------------------------------------------------------------


def test_an_editors_decisions_are_carried_out():
    """The editor removed the difference on the warning and held back the one on the port. The one on the cause is
    untouched."""
    decisions = [{"difference": "d3", "decision": "removed"}, {"difference": "d2", "decision": "withheld"}]
    assert rules.apply_editor_decisions(differences=[CAUSE, PORT, WARNING], decided_by_hand=decisions) == {
        "differences": [CAUSE, {**PORT, "shown": False}]}


def test_a_decision_already_carried_out_changes_nothing():
    """The decision is handed in again at every update, and the difference it removed is long gone."""
    decisions = [{"difference": "d3", "decision": "removed"}]
    assert rules.apply_editor_decisions(differences=[CAUSE], decided_by_hand=decisions) == {"differences": [CAUSE]}


# --- what the prompt that compares the outlets is given --------------------------------------------------------------

GLOSSARY = [{"en": "Port Callis", "ru": "порт Каллис", "uk": "порт Калліс"}]
COUNTED = [{**COURIER, "article_count": 1, "cut_count": 0}, {**BULLETIN, "article_count": 2, "cut_count": 1}]
ALWAYS_GIVEN = {"title": "Fire at Port Callis", "first_day": "2031-03-04", "last_day": "2031-03-05",
                "event_summary": "A fire destroyed two silos at Port Callis.", "outlets": COUNTED, "glossary": GLOSSARY}


def comparison_of(*differences, summary=SUMMARY, **since):
    """What the prompt is given; `since` names the statements that are new, changed or gone since the last time."""
    return rules.comparison_input(
        title="Fire at Port Callis", first_day="2031-03-04", last_day="2031-03-05", glossary=GLOSSARY,
        event_questions={"summary": "A fire destroyed two silos at Port Callis.", "questions": []},
        outlets_counted=COUNTED, summary=summary, differences=differences,
        ledger={"texts": {"answers": "(every answer)", "positions": "(every position)"},
                "update_texts": {"answers": "(the answers that changed)", "positions": ""}, "statements": [],
                "new": [], "changed": [], "gone": [], **since})


def test_a_first_comparison_is_given_everything_the_outlets_say():
    """No comparison was made before: the prompt is given the whole ledger, and nothing of what changed in it."""
    assert comparison_of(summary="", new=["2.q1a"], gone=["2.q1o"]) == {"form": "new", "input": {
        **ALWAYS_GIVEN, "ledger": {"answers": "(every answer)", "positions": "(every position)"}}}


def test_a_later_comparison_is_given_what_changed_and_the_differences_so_far():
    """An outlet changed its answer. The prompt is given only the part of the ledger that changed, the summary, and the
    differences without the review's verdicts; the one that names the gone answer is for the prompt to put right."""
    assert comparison_of(CAUSE, new=["3.q1o"], gone=["3.q1b"]) == {"form": "update", "input": {
        **ALWAYS_GIVEN, "ledger": {"answers": "(the answers that changed)", "positions": ""},
        "changed": {"new": ["3.q1o"], "changed": [], "gone": ["3.q1b"]}, "summary": SUMMARY,
        "differences": [{"difference": "d1", "kind": "contradictions", "aspect": "", "note": "", "shown": True,
                         "sides": [written(side) for side in CAUSE["sides"]]}]}}


@pytest.mark.parametrize("since", [
    pytest.param({"new": ["1.q1a"]}, id="one statement is new"),
    pytest.param({"changed": ["1.q1a"]}, id="one statement has changed"),
    pytest.param({"gone": ["3.q1b"]}, id="a statement is gone that a difference rests on"),
])
def test_one_change_in_the_ledger_is_enough_for_a_comparison(since):
    """Nothing else has changed, and the call is made."""
    given = comparison_of(CAUSE, **since)
    assert given["form"] == "update"
    assert given["input"]["changed"] == {"new": [], "changed": [], "gone": [], **since}


def test_a_comparison_that_found_no_difference_was_still_made():
    """There is a summary and no difference: a complete result, so the next comparison is an update and not a first
    one."""
    assert comparison_of(new=["1.q1a"])["form"] == "update"


def test_a_gone_statement_that_no_difference_rests_on_needs_no_comparison():
    """Nothing is new or changed either, so no call is made."""
    assert comparison_of(CAUSE, gone=["3.q3a"]) == {}


def test_the_comparison_is_given_a_side_that_no_reader_is_shown():
    """The review rejected the third side. Were it left out here, a reworded difference would lose it."""
    three = difference("d2", "framing", *PORT["sides"], side("Dust exploded", "2.q1o"), rejected=[2])
    given = comparison_of(three, new=["1.q1a"])["input"]["differences"]
    assert given[0]["sides"] == [written(side) for side in three["sides"]]


# --- checks of the model's answer ------------------------------------------------------------------------------------

LEDGER = {"answers": """q1 What caused the fire?
  a an electrical fault
    1.q1a The Callis Courier [own] «Faulty wiring caused the fire.»
  b arson
    3.q1b Harrow Quay Bulletin [own] «Arsonists set fire to the terminal.»
  other: 2.q1o Vessmark Dispatch [own] an explosion of dust | «Grain dust exploded in the second silo.»
  was: 1 The Callis Courier: b
""", "positions": "2.p1 Vessmark Dispatch, blame [own] The port ignored the warnings | «It did not notice.»\n"}


def faults_of_sides(*differences, **given):
    return rules.sides_rest_on_what_was_given(input={"ledger": LEDGER, **given},
                                              answer={"differences": differences})["faults"]


def no_statement(side, difference, name):
    return rules.told("a statement not given", side=side, difference=difference, name=name)


def test_a_side_can_rest_on_every_kind_of_line():
    """An answer the outlet picked, an answer in other words and a position: the ledger prints all three."""
    assert faults_of_sides(found("contradictions", side("Faulty wiring", "1.q1a"), side("Dust exploded", "2.q1o")),
                           found("exclusives", side("The port had been warned", "2.p1"))) == []


def test_a_side_cannot_rest_on_a_statement_the_ledger_does_not_name():
    """1.q1b is an answer the Courier has replaced: the ledger mentions it and does not name it. 2.p2 nobody gave."""
    assert faults_of_sides(found("contradictions", side("Faulty wiring", "1.q1a"), side("It was arson", "1.q1b")),
                           found("exclusives", side("The port had been warned", "2.p2"))) == [
        no_statement(side=1, difference=0, name="1.q1b"), no_statement(side=0, difference=1, name="2.p2")]


def test_on_an_update_a_side_can_rest_on_what_its_difference_rested_on():
    """Only the part of the ledger that changed is printed. The reworded difference keeps two statements that are not in
    it."""
    before = found("framing", side("The alarm came late", "1.q3b"), side("It came in time", "2.q3a", "3.q3a"))
    after = found("framing", side("The alarm came late", "1.q3b"), side("It rang at once", "2.q3a"), revises="d1")
    assert faults_of_sides(after, differences=[before], changed={"gone": ["3.q3a"]}) == []


def test_a_side_cannot_rest_on_a_statement_that_is_gone():
    """The outlet no longer says it, and the side would be dropped with it."""
    alarm = found("framing", side("The alarm came late", "1.q3b"), side("It came in time", "3.q3a"))
    assert faults_of_sides(alarm, differences=[alarm], changed={"gone": ["3.q3a"]}) == [
        no_statement(side=1, difference=0, name="3.q3a")]


def test_two_differences_can_be_withdrawn():
    """Each is named once."""
    assert rules.each_is_withdrawn_once(input={}, answer={"withdrawn": ["d1", "d3"]}) == {"faults": []}


def test_a_difference_is_withdrawn_only_once():
    """d1 is named twice among those withdrawn."""
    assert rules.each_is_withdrawn_once(input={}, answer={"withdrawn": ["d1", "d3", "d1"]}) == {
        "faults": ["'d1' is withdrawn twice"]}


def test_a_summary_may_be_twice_as_long_as_asked():
    """It has 200 words. A point the reader needs goes before the count."""
    assert rules.summary_has_not_run_away(input={}, answer={"summary": "word " * 200}) == {"faults": []}


def test_a_summary_that_has_run_away_is_sent_back():
    """One word more, and the model is told the figure and the limit."""
    assert rules.summary_has_not_run_away(input={}, answer={"summary": "word " * 201}) == {
        "faults": [rules.told("summary too long", words=201)]}


# --- the comparison is laid over the kept differences ----------------------------------------------------------------


def after_comparison(kept, *answered, withdrawn=(), summary="", flags=(), next_difference=6, kept_summary=SUMMARY,
                     kept_flags=(), by_hand=(), own=(), speakers=(), changed=(), gone=()):
    """What is kept after a comparison. `own` and `speakers` name the ledger's statements by whose voice they are in."""
    return rules.lay_comparison_over_kept_differences(
        comparison={"summary": summary, "differences": answered, "withdrawn": withdrawn, "quality_flags": flags},
        ledger={"statements": [{"name": name, "voice": "own"} for name in own]
                + [{"name": name, "voice": "attributed"} for name in speakers], "changed": changed, "gone": gone},
        differences=kept, decided_by_hand=by_hand, next_difference=next_difference, summary=kept_summary,
        quality_flags=kept_flags)


def waiting(difference):
    """The difference without a verdict: it waits for the review."""
    return {**difference, "verdict": "", "class": "", "reason": "", "rejected_sides": []}


def as_found(id, found):
    """A difference of the model's answer as it is stored: it waits for the review, which also fills its sides."""
    return difference(id, found["kind"], *({**side, "outlets": [], "articles": []} for side in found["sides"]),
                      aspect=found["aspect"], note=found["note"], shown=found["shown"], verdict="", reason="")


def test_a_comparison_rewords_withdraws_and_adds():
    """The difference on the cause is reworded and the one on the warning withdrawn. A new one gets the next number, and
    the one on the port, which is not mentioned, stays word for word."""
    cause = found("contradictions", side("A fault in the conveyor started it", "1.q1a", own=False), CAUSE["sides"][1],
                  revises="d1")
    alarm = found("contradictions", side("The alarm came late", "1.q3a"), side("It came in time", "2.q3b", own=False))
    assert after_comparison([CAUSE, PORT, WARNING], cause, alarm, withdrawn=["d3"], next_difference=4) == {
        "differences": [as_found("d1", cause), PORT, as_found("d4", alarm)], "next_difference": 5,
        "summary": SUMMARY, "quality_flags": []}


def test_a_first_comparison_writes_the_summary_and_number_one():
    """Every date in the new text is turned day first, but not inside a quotation."""
    assert after_comparison(
        [], found("framing", side("Warned on March 2: “the March 2 letter”", "2.p1"), side("No warning", "1.p1"),
                  aspect="The warning of March 2", note="Known since March 3."),
        summary="On March 4, 2031 a fire destroyed two silos.", flags=["sparse_content"], next_difference=1,
        kept_summary="",
    ) == {"differences": [as_found("d1", found(
              "framing", side("Warned on 2 March: “the March 2 letter”", "2.p1"), side("No warning", "1.p1"),
              aspect="The warning of 2 March", note="Known since 3 March."))],
          "next_difference": 2, "summary": "On 4 March 2031 a fire destroyed two silos.",
          "quality_flags": ["sparse_content"]}


def test_a_comparison_with_nothing_to_change_leaves_everything():
    """A wording that an editor corrected stays as the editor wrote it, date and all, and so do the summary and its
    flags."""
    by_editor = difference("d1", "contradictions", side("A fault started it on March 4, the editor wrote", "1.q1a"),
                           CAUSE["sides"][1])
    assert after_comparison([by_editor], kept_flags=["sparse_content"]) == {
        "differences": [by_editor], "next_difference": 6, "summary": SUMMARY, "quality_flags": ["sparse_content"]}


def test_a_summary_of_nothing_but_spaces_does_not_replace_the_published_one():
    """The model sent back a summary with nothing in it."""
    assert after_comparison([WARNING], summary="  ")["summary"] == SUMMARY


def test_a_difference_held_back_by_hand_stays_held_back_when_it_is_reworded():
    """The comparison would show it again: it gets its new words and is not shown."""
    cause = found("contradictions", side("A fault in the conveyor started it", "1.q1a"), CAUSE["sides"][1],
                  revises="d1")
    assert after_comparison([{**CAUSE, "shown": False}], cause,
                            by_hand=[{"difference": "d1", "decision": "withheld"}])["differences"] == [
        {**as_found("d1", cause), "shown": False}]


def test_rewording_a_difference_that_is_not_there_stops_the_run():
    """Such an answer cannot be trusted, and nothing of it is stored."""
    with pytest.raises(KeyError, match="'d9'"):
        after_comparison([WARNING], found("exclusives", side("It was warned", "2.p1"), revises="d9"))


# --- the outlets no longer say what a difference rests on ------------------------------------------------------------


def test_a_difference_that_loses_a_statement_but_no_side_keeps_its_verdict():
    """The side on the alarm still rests on the Courier, also in its own voice."""
    late, ignored = PORT["sides"]
    assert after_comparison([PORT], own=["1.q3a", "2.p1"], gone=["3.q3a"])["differences"] == [
        {**PORT, "sides": [{**late, "statements": ["1.q3a"]}, ignored]}]


@pytest.mark.parametrize("kind", ["contradictions", "framing"])
def test_a_difference_between_outlets_goes_when_one_side_is_left(kind):
    """There is nothing left to set against it."""
    assert after_comparison([{**CAUSE, "kind": kind}], speakers=["1.q1a"], gone=["3.q1b"])["differences"] == []


def test_what_one_outlet_alone_reports_stands_on_one_statement():
    """Its one side rested on two statements and one is gone: a reader is shown what was judged, and the verdict
    stays."""
    warned = side("The port had been warned", "2.p1", "2.p2", quote="2.p1")
    assert after_comparison([{**WARNING, "sides": [warned]}], own=["2.p1"], gone=["2.p2"])["differences"] == [WARNING]


def test_what_one_outlet_alone_reported_goes_with_its_last_statement():
    """The outlet no longer says it."""
    assert after_comparison([WARNING], gone=["2.p1"])["differences"] == []


def test_a_side_is_no_longer_the_outlets_own_account_when_only_speakers_say_it():
    """The Bulletin's own sentence on the cause left, and a speaker's is left under the same name; its statement on the
    alarm is gone, and the quotation with it. Both differences wait for a new verdict. A third was held back as weak:
    it loses the mark too and keeps its verdict."""
    late, ignored = side("The alarm came late", "1.q3a", "3.q3a", quote="3.q3a"), PORT["sides"][1]
    port = {**PORT, "sides": [late, ignored]}
    weak = {**port, "difference": "d3", "shown": False, "verdict": "weak"}
    late_now = {**late, "statements": ["1.q3a"], "own_voice": False, "quote_from": ""}
    assert after_comparison([CAUSE, port, weak], own=["2.p1"], speakers=["1.q1a", "1.q3a", "3.q1b"],
                            changed=["3.q1b"], gone=["3.q3a"])["differences"] == [
        waiting({**CAUSE, "sides": [CAUSE["sides"][0], {**CAUSE["sides"][1], "own_voice": False}]}),
        waiting({**port, "sides": [late_now, ignored]}), {**weak, "sides": [late_now, ignored]}]


def test_a_difference_is_judged_again_only_when_it_loses_a_side_that_readers_saw():
    """The first loses a side that was shown and waits for a new verdict. The second loses one the review had rejected:
    its verdict stands, and the other rejected side is named by its new place."""
    late, warned, asleep = side("The alarm came late", "1.q3a"), side("Warned", "2.p1"), side("Asleep", "3.p1")
    dust, crews = side("Dust exploded", "2.q1o"), side("The crews saved the port", "1.p1")
    assert after_comparison(
        [difference("d2", "framing", late, warned, asleep),
         difference("d4", "framing", dust, late, warned, crews, rejected=[0, 3])],
        own=["1.q3a", "2.p1", "1.p1"], gone=["3.p1", "2.q1o"],
    )["differences"] == [waiting(difference("d2", "framing", late, warned)),
                         difference("d4", "framing", late, warned, crews, rejected=[2])]
