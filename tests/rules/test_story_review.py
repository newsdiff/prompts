"""The fixed rules of workflow 5, the story review. Every outlet, person and place is invented.

The review corrects a story: a ferry sank on Lake Ormen. A finding names a text and the words in it, `before`, that are
replaced by those in `after`. An action is edit, hold, none, or delink, which takes a development out of the story."""
import pytest
from load import Rules
from records import COURIER, DISPATCH, as_shown, difference, quotation, side

rules = Rules("story_review")

CAUSE = difference("d1", "contradictions", side("It struck a rock", "1.q1a"), side("It was overloaded", "3.q1a"))
BRAVE, CARELESS, UNLUCKY = (side("The crew was brave", "1.p1"), side("The crew was careless", "3.p2"),
                            side("The crew was unlucky", "5.p1"))
CREW = difference("d2", "framing", BRAVE, CARELESS, UNLUCKY, aspect="The crew")
ALARM = difference("d3", "exclusives", side("The alarm was off", "3.p1", quote="3.p1"),
                   note="Others leave it out. It was early.")
ALARM_OFF = quotation("3.p1", "Тревога была выключена", "The alarm was off")


def development(number, title, summary, *differences, in_scope=True, quotations=(), flags=()):
    return {"development": number, "in_scope": in_scope, "title": title, "summary": summary,
            "first_day": f"2031-08-1{number}", "last_day": f"2031-08-1{number}", "article_count": 3,
            "quality_flags": list(flags), "differences": list(differences), "quotations": list(quotations)}


def story(title="Ferry sinks on Lake Ormen", summary="A ferry sank. All were saved.", quotations=()):
    return {"title": title, "summary": summary, "persistent_contradictions": [], "systematic_differences": [],
            "quotations": list(quotations)}


FERRY = development(1, "Ferry “Swift” sinks", "The ferry’s crew was saved. The crew was tired.", CAUSE, CREW, ALARM,
                    quotations=[ALARM_OFF], flags=["sparse_content"])
LAKE = development(2, "Lake Ormen reopens", "The lake is open again.", in_scope=False)
STORY = story(quotations=[{"development": 1, **ALARM_OFF}])
NO_TEXT = story(title="", summary="")
DIVERS = development(3, "Divers find the ferry", "It lies at the bottom of the lake.")


def without_its_original(development):
    """In a long story the original words of a quotation can be left out."""
    return {**development, "quotations": [{**ALARM_OFF, "original": ""}]}


ALARM_CHECK = {"id": "c1", "on": "development", "development": 1, "difference": "", "side": -1, "quote_from": "3.p1",
               "field": "differential", "class": "quote_not_verbatim", "passage": "Тревога была выключена",
               "detail": "Тревога была давно выключена"}


# --- what the prompt is given ----------------------------------------------------------------------------------------


def as_given(development, *differences, **own):
    """What the prompt reads of a development: of its differences, these."""
    return {**development, "differences": [as_shown(d) for d in differences], **own}


def review_of(*developments, story=STORY, checks=(), siblings=(), note=""):
    return rules.story_review_input(
        outlets=[COURIER, DISPATCH], glossary=[], story={**story, "turns": ["A ferry sinks"]},
        developments=developments, sibling_stories=siblings, check_findings=checks, removed_developments=[],
        note_from_desk=note)


def check(development=1, difference="", side=-1):
    """What the fixed checks found, on a difference or else on the summary of a development."""
    return {"id": "c1", "on": "development", "development": development, "difference": difference, "side": side,
            "quote_from": "", "field": "differential" if difference else "summary", "class": "name_variant",
            "passage": "alarm", "detail": "The glossary spells it otherwise."}


def test_the_review_reads_the_story_and_its_developments():
    """It is given the story without its turns, and how many articles each development has, not the articles. An English
    sentence stands without a translation."""
    rock = quotation("1.q1a", "It struck a rock")
    cause = difference("d1", "contradictions", side("It struck a rock", "1.q1a", quote="1.q1a"), CAUSE["sides"][1])
    first = development(1, "Ferry sinks", "It sank.", cause, ALARM, quotations=[rock, ALARM_OFF], flags=["sparse"])
    whole = story(quotations=[{"development": 1, **rock}, {"development": 1, **ALARM_OFF}])
    siblings = [{"title": "Lake Ormen gets a bridge", "summary": "A bridge was approved.",
                 "first_day": "2031-07-01", "last_day": "2031-07-03"}]
    assert review_of(first, DIVERS, story=whole, siblings=siblings, note="It still reads like a list.") == {
        "form": "new", "input": {
            "outlets": [COURIER, DISPATCH], "glossary": [], "story": whole,
            "developments": [as_given(first, cause, ALARM), DIVERS], "sibling_stories": siblings,
            "check_findings": [], "removed_developments": [], "note_from_desk": "It still reads like a list."}}


def test_what_was_held_back_is_not_given_to_the_review():
    """Neither the difference nor the sentence that only this one quotes; and of the other difference nothing of what
    the review of the development noted."""
    tired = difference("d4", "exclusives", side("The crew was tired", "1.p2", quote="1.p2"), shown=False,
                       verdict="weak")
    first = development(1, "Ferry sinks", "It sank.", ALARM, tired,
                        quotations=[ALARM_OFF, quotation("1.p2", "The crew had not slept, a cook said")])
    assert review_of(first)["input"]["developments"] == [as_given(first, ALARM, quotations=[ALARM_OFF])]


def test_a_development_out_of_scope_is_context_only():
    """It was reviewed before and has not changed: the review is given its texts and the number of its articles."""
    before = {**FERRY, "in_scope": False}
    assert review_of(before, LAKE)["input"]["developments"][0] == {
        **before, "quality_flags": [], "differences": [], "quotations": []}


def test_a_story_of_one_development_has_no_text_of_its_own():
    """Its texts are handed in empty and stay empty."""
    given = review_of(FERRY, story=NO_TEXT)["input"]
    assert given["story"] == NO_TEXT
    assert given["developments"] == [as_given(FERRY, CAUSE, CREW, ALARM)]


CURSED = side("The lake is cursed", "3.p9", own=False, quote="3.p9")
REJECTED = development(1, "Ferry sinks", "It sank.",
                       difference("d1", "framing", CURSED, BRAVE, ALARM["sides"][0], rejected=[0]),
                       quotations=[ALARM_OFF, quotation("3.p9", "Озеро проклято", "The lake is cursed")])


def test_a_rejected_side_is_not_given_and_the_others_are_counted_without_it():
    """The first of three sides was rejected. What the fixed checks found on the third now names the second, as the
    prompt counts them. A finding on a summary is passed on as it is."""
    given = review_of(REJECTED, checks=[check(difference="d1", side=2), check()])["input"]
    assert given["developments"] == [as_given(
        REJECTED, difference("d1", "framing", BRAVE, ALARM["sides"][0]), quotations=[ALARM_OFF])]
    assert given["check_findings"] == [check(difference="d1", side=1), check()]


def test_a_check_on_the_story_or_on_a_whole_difference_is_passed_on_as_it_is():
    """Neither names a side, so there is nothing to count anew."""
    checks = [{**check(development=0), "on": "story"}, check(difference="d1")]
    assert review_of(REJECTED, checks=checks)["input"]["check_findings"] == checks


@pytest.mark.parametrize("development, found", [
    pytest.param(REJECTED, check(difference="d1", side=0), id="on a rejected side"),
    pytest.param({**REJECTED, "in_scope": False}, check(), id="on a development out of scope"),
    pytest.param({**FERRY, "differences": [{**CREW, "shown": False}]}, check(difference="d2"),
                 id="on a difference that is held back"),
])
def test_a_check_the_review_could_not_answer_stops_the_run(development, found):
    """The fixed checks found something in a place that the prompt is not given. The other development, which it is
    given, does not help."""
    with pytest.raises(ValueError, match="'c1'"):
        review_of(development, DIVERS, checks=[found])


# --- the findings of the review --------------------------------------------------------------------------------------


def finding(field="differential", before="x", after="y", *, on="development", development=1, difference="", side=-1,
            quote="", fault="misattributed", action="edit", remove=False, made_by="dev_analysis", answers=""):
    """One finding. A difference, a side of it or a quotation is named by its own argument, in place of a field."""
    return {"on": on, "development": development, "field": field, "difference": difference, "side": side,
            "quote_from": quote, "class": fault, "severity": "medium", "action": action, "reason": "r",
            "before": before, "after": after, "remove": remove, "made_by": made_by, "made_by_evidence": "e",
            "answers_check": answers}


def on_story(field, *words, development=0, **own):
    return finding(field, *words, on="story", development=development, **own)


def in_a_difference(before, after="", **named):
    return finding(before=before, after=after, **named)


def removed(before, **named):
    """What is removed is named by one of its texts, whole."""
    return finding(before=before, after="", remove=True, **named)


def taken_out(title, **own):
    """A development is taken out of the story by its title."""
    return finding("membership", title, "", **{"fault": "unrelated_development", "action": "delink", **own})


def faults(*findings, story=STORY, developments=(FERRY, LAKE), checks=()):
    """What the check says about these findings; every one is corrected in the draft, or in none."""
    return rules.edits_can_be_applied(
        input={"story": story, "check_findings": checks,
               "developments": [as_given(d, *d["differences"]) for d in developments]},
        answer={"review_findings": findings})["faults"]


def refused(heading, number=0, fault="misattributed", **blanks):
    """What the model is told about one finding, counted from 0."""
    return rules.told("a finding that cannot stand", number=number, why=rules.told(heading, **blanks),
                      **{"class": fault})


# --- a correction must stand once in the draft -----------------------------------------------------------------------


def test_every_kind_of_correction_can_be_made():
    """A title, a summary, a claim, an aspect, a note, a quotation in both languages and a side removed: each stands
    once in the draft, whether the model wrote plain or curved quotation marks."""
    assert faults(
        finding("title", 'Ferry "Swift" sinks', "Ferry sinks"), finding("summary", "ferry's crew", "crew"),
        in_a_difference("struck", "hit", difference="d1", side=0),
        in_a_difference("The crew", "The crew’s part", difference="d2"),
        in_a_difference(" It was early.", difference="d3"),
        in_a_difference("Тревога была", "Тревога [...]", quote="3.p1"),
        in_a_difference("alarm was off", "alarm had been off", quote="3.p1"),
        removed("The crew was unlucky", difference="d2", side=2)) == []


def test_words_that_stand_twice_cannot_be_corrected():
    """Nobody can say which of the two are meant."""
    assert faults(finding("summary", "crew was", "crew had been")) == [
        refused("before not found once", times=2, before="crew was")]


def test_words_that_stand_nowhere_cannot_be_corrected():
    """The summary says nothing of a captain."""
    assert faults(finding("summary", "The captain was saved.", "He was saved.")) == [
        refused("before not found once", times=0, before="The captain was saved.")]


def test_a_correction_must_change_something():
    """It puts back the very words it replaces, once with plain quotation marks where the draft has curved ones. A
    correction of the quotation marks alone does change something."""
    assert faults(
        finding("summary", "The crew was tired", "The crew was tired"),
        finding("title", 'Ferry "Swift"', "Ferry “Swift”"), finding("summary", "The ferry’s crew", "The ferry's crew"),
    ) == [refused("nothing corrected"), refused("nothing corrected", number=1)]


def test_a_quotation_of_the_story_can_be_corrected():
    """The finding names the development that the quotation comes from."""
    assert faults(on_story("differential", "Тревога была", "Тревога [...]", development=1, quote="3.p1")) == []


def test_a_quotation_left_out_of_a_long_story_is_found_through_the_check():
    """A correction that answers a finding of the fixed checks is looked up in the passage that finding holds. The
    second answers none, so its words are not found."""
    assert faults(in_a_difference("Тревога была", "Тревога была давно", quote="3.p1", answers="c1"),
                  in_a_difference("выключена", "отключена", quote="3.p1"),
                  developments=[without_its_original(FERRY), LAKE], checks=[ALARM_CHECK]) == [
        refused("before not found once", number=1, times=0, before="выключена")]


def test_what_is_removed_is_named_by_one_of_its_texts():
    """A difference is removed by its aspect, "The crew", words that also open the claim of each side; a quotation by
    its English."""
    assert faults(removed("The crew", difference="d2", fault="entry_not_a_difference"),
                  removed("The alarm was off", quote="3.p1", fault="quote_not_verbatim")) == []


# --- two corrections that cannot be made together --------------------------------------------------------------------


def test_two_corrections_cannot_share_a_word():
    """Both change the word "saved"."""
    assert faults(finding("summary", "crew was saved", "crew survived"),
                  finding("summary", "saved. The crew was tired", "saved")) == [
        rules.told("both correct the same words", first=0, second=1)]


def test_two_corrections_of_one_text_can_touch_different_words():
    """They stand side by side in one summary."""
    assert faults(finding("summary", "crew was saved", "crew survived"),
                  finding("summary", "was tired", "was weary")) == []


def test_what_is_removed_cannot_be_corrected_as_well():
    """One finding removes a difference and another corrects a claim in it. The same happens to a quotation."""
    assert faults(removed("It struck a rock", difference="d1"),
                  in_a_difference("overloaded", "too full", difference="d1", side=1),
                  removed("Тревога была выключена", quote="3.p1"),
                  in_a_difference("alarm was off", "alarm had been off", quote="3.p1")) == [
        rules.told("one removes what the other corrects", first=0, second=1),
        rules.told("one removes what the other corrects", first=2, second=3)]


def test_a_difference_is_removed_only_once():
    """Two findings remove it, each by another of its claims."""
    assert faults(removed("It struck a rock", difference="d1"), removed("It was overloaded", difference="d1")) == [
        rules.told("one removes what the other corrects", first=0, second=1)]


TWO_SIDES_GO = [removed("The crew was brave", difference="d2", side=0),
                removed("The crew was careless", difference="d2", side=1)]


def test_two_of_three_sides_can_be_removed():
    """Nothing else touches the difference, which goes with them."""
    assert faults(*TWO_SIDES_GO) == []


def test_the_side_that_is_left_alone_cannot_be_corrected():
    """With one side left the whole difference goes, and the correction with it."""
    assert faults(*TWO_SIDES_GO, in_a_difference("unlucky", "out of luck", difference="d2", side=2)) == [
        rules.told("corrects what goes", number=2)]


# --- a finding must name a place that is there -----------------------------------------------------------------------


@pytest.mark.parametrize("action", ["edit", "none", "hold"])
@pytest.mark.parametrize("named, heading, blanks", [
    pytest.param({"difference": "d9"}, "no such difference", {"difference": "d9"}, id="a difference"),
    pytest.param({"difference": "d1", "side": 4}, "no such side", {"difference": "d1", "side": 4}, id="a side"),
    pytest.param({"quote": "9.p9"}, "no such quote", {"quote": "9.p9"}, id="a quotation"),
])
def test_a_finding_names_something_that_is_there(action, named, heading, blanks):
    """Also when it corrects nothing or only asks for a hold."""
    assert faults(finding(action=action, **named)) == [refused(heading, **blanks)]


@pytest.mark.parametrize("found, heading, blanks", [
    pytest.param(in_a_difference("rock", "reef", difference="d1"), "a contradiction without a side", {},
                 id="a contradiction, without saying on which side"),
    pytest.param(removed("It struck a rock", difference="d1", side=0), "a side that cannot go", {},
                 id="a side taken off a contradiction, which would have to go whole"),
    pytest.param(on_story("differential", difference="d1"), "a difference of the story", {},
                 id="a difference of the story itself, where only quotations are corrected"),
    pytest.param(finding("title", "Swift", "", difference="d1"), "more than words in a text", {"field": "title"},
                 id="a title with a difference beside it"),
    pytest.param(in_a_difference("alarm", quote="3.p1", difference="d3"), "a quote with a difference", {},
                 id="a quotation with a difference beside it"),
])
def test_a_place_that_cannot_be_corrected(found, heading, blanks):
    """The model is told what to name in its place."""
    assert faults(found) == [refused(heading, **blanks)]


def test_a_finding_that_corrects_nothing_can_name_a_contradiction_as_a_whole():
    """Only a correction has to say on which side it stands."""
    assert faults(in_a_difference("It struck a rock", difference="d1", action="none")) == []


def test_a_title_has_no_difference_beside_it_even_when_nothing_is_corrected():
    """The finding does not say which of the two it is on."""
    assert faults(finding("title", difference="d1", action="none")) == [
        refused("more than words in a text", field="title")]


def test_membership_is_named_only_to_take_a_development_out():
    """A hold is asked for on the membership of a development."""
    assert faults(taken_out("x", action="hold")) == [
        refused("membership without delink", fault="unrelated_development")]


def test_a_development_out_of_scope_takes_no_finding():
    """Not even one that corrects nothing."""
    words = ("The lake is open again.", "The lake is open.")
    assert faults(finding("summary", *words, development=2),
                  finding("summary", *words, development=2, action="none")) == [
        refused("development not in scope", number=0, development=2),
        refused("development not in scope", number=1, development=2)]


def test_a_story_of_one_development_is_corrected_in_its_development():
    """The story has no text of its own: a correction of it and a hold on it are refused. A finding that only records
    something can stand."""
    assert faults(on_story("title"), on_story("title", action="hold"),
                  on_story("summary", "", "", fault="thin", action="none"), story=NO_TEXT, developments=[FERRY]) == [
        refused("story without a text"), refused("story without a text", number=1)]


def test_a_development_is_taken_out_by_its_title():
    """Another title does not do, and the story cannot be taken out."""
    unrelated = {"fault": "unrelated_development"}
    assert faults(taken_out('Ferry "Swift" sinks'), taken_out("Ferry sinks"),
                  taken_out("Ferry sinks on Lake Ormen", on="story", development=0)) == [
        refused("before is not the title", number=1, **unrelated),
        refused("taken out is more than a development", number=2, **unrelated)]


# --- the class of a fault, what is done about it, and who made it ----------------------------------------------------


def test_a_fault_has_one_of_the_classes_of_the_prompt():
    """The prompt has no class "dull"."""
    assert faults(finding("summary", "tired", "weary", fault="dull")) == [refused("no such class", fault="dull")]


@pytest.mark.parametrize("fault, action, allowed", [
    pytest.param("not_an_event", "edit", "none", id="a development that is no event is only recorded"),
    pytest.param("other", "edit", "none or hold", id="a fault of no named class is not corrected"),
    pytest.param("unrelated_development", "edit", "delink or none or hold", id="what does not belong is taken out"),
    pytest.param("misattributed", "delink", "edit or none or hold", id="and nothing is taken out for another reason"),
])
def test_the_action_goes_with_the_class_of_the_fault(fault, action, allowed):
    """The model is told which actions the class allows."""
    assert faults(finding("summary", "tired", "weary", fault=fault, action=action)) == [
        refused("action not of its class", fault=fault, allowed=allowed, action=action)]


@pytest.mark.parametrize("fault, action", [("lead_not_news", "none"), ("other", "hold")])
def test_a_fault_can_be_recorded_or_put_on_hold(fault, action):
    """A weak opening is only recorded, and a fault of no named class can hold the development."""
    assert faults(finding("summary", "The crew was tired.", fault=fault, action=action)) == []


def test_a_fault_was_made_at_one_of_the_stages_of_the_prompt():
    """An editor is no stage."""
    assert faults(finding("summary", "tired", "weary", made_by="editor")) == [
        refused("no such stage", made_by="editor")]


# --- the verdicts follow from the findings ---------------------------------------------------------------------------


def verdict_faults(*findings, story="clean", reason="", **developments):
    """The faults of the verdicts on the story and on its developments, d1 and d2."""
    return rules.verdicts_follow_from_findings(input={}, answer={
        "review_findings": findings, "story_verdict": {"verdict": story, "hold_reason": reason},
        "development_verdicts": [{"development": int(number[1:]), "verdict": verdict}
                                 for number, verdict in developments.items()]})["faults"]


def development_is(verdict, made):
    return rules.told("verdict of a development", development=1, verdict=verdict, made=made)


def story_is(verdict, made):
    return rules.told("verdict of the story", verdict=verdict, made=made)


EDIT, HOLD, RECORDED = (finding("summary", action=action) for action in ("edit", "hold", "none"))


def test_without_a_correction_everything_is_clean():
    """The one finding corrects nothing."""
    assert verdict_faults(RECORDED, story="clean", d1="clean") == []


def test_a_corrected_development_is_edited_and_the_story_stays_clean():
    """The other development, which has no finding, is clean too."""
    assert verdict_faults(EDIT, story="clean", d1="edited", d2="clean") == []


def test_a_development_taken_out_edits_the_story():
    """The development itself stays clean."""
    assert verdict_faults(taken_out("x"), story="edited", d1="clean") == []


def test_a_verdict_that_no_finding_makes_is_sent_back():
    """The development is called clean and carries a correction; the story is called edited and carries none."""
    assert verdict_faults(EDIT, story="edited", d1="clean") == [development_is("clean", "edited"),
                                                                story_is("edited", "clean")]


def test_a_development_on_hold_holds_the_story():
    """The story must be on hold too and say why: called clean, without a reason, it is refused for both."""
    assert verdict_faults(HOLD, story="clean", d1="hold") == [story_is("clean", "hold"),
                                                              rules.told("hold without a reason")]


def test_the_hold_of_a_story_follows_from_the_finding_not_from_the_verdict():
    """The model calls both clean though a finding holds the development. Everything is refused at once."""
    assert verdict_faults(HOLD, story="clean", d1="clean") == [
        development_is("clean", "hold"), story_is("clean", "hold"), rules.told("hold without a reason")]


def test_a_story_on_hold_says_why():
    """The verdict is right and the reason is missing."""
    assert verdict_faults(on_story("summary", action="hold"), story="hold", d1="clean") == [
        rules.told("hold without a reason")]


def test_a_story_that_is_not_on_hold_gives_no_reason_for_one():
    """The story is clean, and yet a reason is given."""
    assert verdict_faults(RECORDED, story="clean", reason="It must be read again.", d1="clean") == [
        rules.told("reason without a hold")]


def test_a_hold_that_no_finding_makes_is_sent_back():
    """Both the verdict and its reason are refused."""
    assert verdict_faults(RECORDED, story="hold", reason="It must be read again.", d1="clean") == [
        story_is("hold", "clean"), rules.told("reason without a hold")]


# --- the review is made ready to be carried out ----------------------------------------------------------------------


def finalized(*findings, developments=(FERRY, LAKE), checks=(), **verdicts):
    return rules.finalize_story_review(
        story={**STORY, "turns": []}, developments=developments, check_findings=checks,
        raw_review={"story_verdict": {"verdict": "clean", "hold_reason": ""}, "review_findings": findings,
                    "development_verdicts": [{"development": int(number[1:]), "verdict": verdict}
                                             for number, verdict in verdicts.items()]})


def test_the_words_a_correction_replaces_are_those_of_the_draft():
    """The model wrote plain quotation marks and apostrophes where the draft has curved ones. The words it puts in their
    place stay as it wrote them."""
    crew, out = finding("summary", "The ferry's crew", "The ship's crew"), taken_out('Ferry "Swift" sinks')
    assert finalized(crew, out, d1="edited")["review_findings"] == [
        {**crew, "before": "The ferry’s crew"}, {**out, "before": "Ferry “Swift” sinks"}]


def test_a_quotation_left_out_is_corrected_in_the_passage_of_the_check():
    """The original words were left out of a long story: they are taken from the finding that the correction
    answers."""
    alarm = in_a_difference("Тревога была", "Тревога была давно", quote="3.p1", answers="c1")
    assert finalized(alarm, developments=[without_its_original(FERRY), LAKE], checks=[ALARM_CHECK], d1="edited")[
        "review_findings"] == [alarm]


def test_a_finding_that_corrects_nothing_passes_as_it_is():
    """The development out of scope got no verdict from the model and is marked unchanged."""
    assert finalized(RECORDED, d1="clean") == {
        "story_verdict": {"verdict": "clean", "hold_reason": ""}, "review_findings": [RECORDED],
        "development_verdicts": [{"development": 1, "verdict": "clean"}, {"development": 2, "verdict": "unchanged"}]}


def test_the_verdicts_are_put_in_the_order_of_the_developments():
    """The model gave them in an order of its own, and the first development was out of scope."""
    three = [{**LAKE, "development": 1}, {**FERRY, "development": 2}, {**FERRY, "development": 3}]
    verdicts = finalized(developments=three, d3="edited", d2="clean")["development_verdicts"]
    assert [(v["development"], v["verdict"]) for v in verdicts] == [(1, "unchanged"), (2, "clean"), (3, "edited")]


def test_a_side_is_counted_among_all_the_sides_again():
    """The first of four sides was rejected, so the prompt was given three. It corrects the second of these, which is
    the third the difference has."""
    four = difference("d2", "framing", side("The lake is cursed", "7.p1"), BRAVE, UNLUCKY, CARELESS, rejected=[0])
    unlucky = in_a_difference("unlucky", "out of luck", difference="d2", side=1)
    ferry = {**FERRY, "differences": [CAUSE, four]}
    assert finalized(unlucky, developments=[ferry], d1="edited")["review_findings"] == [{**unlucky, "side": 2}]
