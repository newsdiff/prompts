"""The fixed rules of workflow 4, the story differentials. Every outlet, person and place is invented.

A story is written from its developments. Here it is a fire at Port Callis and what came after it. An article or a
statement of a development is written with the development's number before it: 1:2.p1 is statement 2.p1 of the first."""
import pytest
from load import Rules
from records import COURIER, DISPATCH, as_shown, difference, quotation, side

rules = Rules("story_differentials")

FAULT = side("An electrical fault started the fire", "1.q1a", quote="1.q1a")
ARSON = side("The silos were set alight", "2.q1b", quote="2.p1")
CAUSE = difference("d1", "contradictions", FAULT, ARSON)
GUARD = difference("d2", "framing", side("The night guard was asleep", "1.p1", own=False, quote="1.p1"),
                   side("The night guard did his duty", "2.p3"), aspect="The night guard", shown=False, verdict="weak")
CABLE = quotation("1.q1a", "The cable had been smoking for a week.")
FLAME = quotation("2.p1", "В порту знают, кто поднёс огонь.", "The port knows who held the flame.")
ASLEEP = quotation("1.p1", "The night guard was asleep, a docker said.")


def development(number, *differences, quotations=(), state="new", pins=()):
    return {"development": number, "state": state, "pins": list(pins), "title": f"Development {number}",
            "first_day": f"2031-03-0{number}", "last_day": f"2031-03-0{number}",
            "summary": f"What happened on day {number}.", "differences": list(differences),
            "quotations": list(quotations)}


def story(title="Fire at Port Callis", summary="A fire destroyed two silos.", contradictions=(), systematic=(),
          quotations=()):
    return {"title": title, "summary": summary, "persistent_contradictions": list(contradictions),
            "systematic_differences": list(systematic), "quotations": list(quotations)}


NOT_PUBLISHED = story(title="", summary="")


# --- what the prompt that writes the story is given ------------------------------------------------------------------


def writing_of(*developments, published=NOT_PUBLISHED, removed=()):
    return rules.story_differentials_input(outlets=[COURIER, DISPATCH], glossary=[], developments=developments,
                                           published=published, removed_developments=removed)


def as_given(development, *also, differences=(), quotations=()):
    """What the prompt is given of a development, with these differences and quotations."""
    fields = ("development", *also, "title", "summary", "first_day", "last_day")
    return {**{field: development[field] for field in fields}, "differences": list(differences),
            "quotations": list(quotations)}


def in_english_too(quotation):
    """The prompt is given every sentence with its English; that of an English sentence is the sentence itself."""
    return {**quotation, "english": quotation["english"] or quotation["original"]}


def test_a_story_never_published_is_written_new():
    """The prompt is given the outlets, the spelling of names and the developments, without the mark that says what has
    changed in each."""
    assert writing_of(development(1), development(2)) == {"form": "new", "input": {
        "outlets": [COURIER, DISPATCH], "glossary": [],
        "developments": [as_given(development(1)), as_given(development(2))]}}


def test_a_published_story_is_updated():
    """The prompt is also given the published texts, what has changed in each development, and those removed. The
    published quotations are kept for the last step."""
    first, removed = development(1, state="unchanged"), [{"title": "Port reopens a gate", "first_day": "2031-03-02",
                                                          "last_day": "2031-03-02"}]
    assert writing_of(first, development(2), removed=removed,
                      published=story(quotations=[{"development": 1, **FLAME}])) == {"form": "update", "input": {
        "outlets": [COURIER, DISPATCH], "glossary": [],
        "developments": [as_given(first, "state"), as_given(development(2), "state")],
        "published": {"title": "Fire at Port Callis", "summary": "A fire destroyed two silos.",
                      "persistent_contradictions": [], "systematic_differences": []},
        "removed_developments": removed}}


def test_a_story_of_one_development_is_not_written():
    """It is that development, and the run stops."""
    with pytest.raises(ValueError, match="'developments'"):
        writing_of(development(1))


def test_what_was_held_back_is_not_given_to_the_prompt():
    """Of a difference held back it is given nothing, not even the sentence that only this one quotes; of the other,
    nothing of what the review noted. Every sentence comes with its English."""
    first = development(1, CAUSE, GUARD, quotations=[CABLE, FLAME, ASLEEP])
    assert writing_of(first, development(2))["input"]["developments"][0] == as_given(
        first, differences=[as_shown(CAUSE, pinned=False)], quotations=[in_english_too(CABLE), FLAME])


def test_an_english_sentence_is_its_own_english():
    """One quoted sentence is English and is kept without a translation, the other is Russian."""
    given = writing_of(development(1, CAUSE, quotations=[CABLE, FLAME]), development(2))
    assert [q["english"] for q in given["input"]["developments"][0]["quotations"]] == [
        "The cable had been smoking for a week.", "The port knows who held the flame."]


def test_a_rejected_side_is_not_given_to_the_prompt():
    """The review found the difference sound and rejected its third side: neither the side is given nor the sentence
    that only this side quotes."""
    warned = side("The port ignored warnings", "2.p2", quote="2.p2")
    years = quotation("2.p2", "Порт годами не замечал предупреждений", "For years the port did not notice.")
    first = development(1, difference("d1", "framing", FAULT, ARSON, warned, rejected=[2]),
                        quotations=[CABLE, FLAME, years])
    assert writing_of(first, development(2))["input"]["developments"][0] == as_given(
        first, differences=[as_shown(difference("d1", "framing", FAULT, ARSON), pinned=False)],
        quotations=[in_english_too(CABLE), FLAME])


def test_a_pinned_difference_is_marked():
    """A reader of the published story sees this difference first, and the prompt is told so."""
    first = development(1, CAUSE, GUARD, pins=["d1"], quotations=[CABLE, FLAME, ASLEEP])
    given = writing_of(first, development(2), published=story())
    assert given["input"]["developments"][0]["differences"] == [as_shown(CAUSE, pinned=True)]


def test_a_pin_on_a_difference_that_is_not_shown_stops_the_run():
    """The second pinned difference is held back by now. An editor may have set the pin, so it is not dropped in
    silence."""
    with pytest.raises(ValueError, match="'d2'"):
        writing_of(development(1, CAUSE, GUARD, pins=["d1", "d2"]), development(2), published=story())


def test_a_weak_difference_that_an_editor_shows_again_comes_back_whole():
    """The review had also rejected one of its sides, but it held the difference back whole: the prompt is given both
    sides, their sentence and the pin."""
    guard = difference("d2", "framing", side("The guard was asleep", "1.p1", quote="1.p1"), side("He rang", "2.p1"),
                       verdict="weak", rejected=[0])
    first = development(1, CAUSE, guard, pins=["d1", "d2"], quotations=[CABLE, FLAME, ASLEEP])
    given = writing_of(first, development(2), published=story())["input"]["developments"][0]
    assert given["differences"] == [as_shown(CAUSE, pinned=True), as_shown(guard, pinned=True)]
    assert given["quotations"] == [in_english_too(CABLE), FLAME, in_english_too(ASLEEP)]


# --- the differences of a story --------------------------------------------------------------------------------------


def told_by(claim, *articles, quote=None):
    """A side of a story's difference."""
    def placed(name, field):
        number, _, of_development = name.partition(":")
        return {"development": int(number), field: of_development}

    named = [placed(article, "article") for article in articles]
    return {"claim": claim, "developments": sorted({a["development"] for a in named}), "articles": named,
            "quote_from": [placed(quote, "statement")] if quote else []}


def contradiction(side_a, side_b, note="An accident or a crime.", pinned=False):
    return {"side_a": side_a, "side_b": side_b, "developments": [1, 2], "note": note, "pinned": pinned}


def systematic(aspect, *sides):
    return {"aspect": aspect, "sides": list(sides), "pinned": False}


# --- checks of the model's answer ------------------------------------------------------------------------------------


def faults(side):
    burst = "The line burst by itself."
    first, second = quotation("4.q1b", burst), quotation("4.p2", burst, article="4.a3")
    return rules.sentences_are_of_their_sides(
        input={"developments": [{"development": 1, "quotations": [first]}, {"development": 2, "quotations": [second]}]},
        answer=story(contradictions=[contradiction(told_by("A drone hit it", "1:1.a1", "2:1.a2"), side)]))["faults"]


def test_a_side_can_quote_a_sentence_from_an_article_it_names():
    """The sentence and the article are both of the first development."""
    assert faults(told_by("The line failed by itself", "1:4.a1", "2:4.a3", quote="1:4.q1b")) == []


def test_a_side_cannot_quote_a_sentence_from_an_article_it_does_not_name():
    """Of the first development it names another outlet's article: a reader would be sent to one without the
    sentence."""
    assert faults(told_by("The line failed by itself", "1:5.a1", "2:4.a3", quote="1:4.q1b")) == [
        rules.told("from an article its side does not name", statement="4.q1b", development=1, article="4.a1",
                   claim="The line failed by itself")]


def test_a_side_cannot_quote_what_only_the_published_story_still_has():
    """The development no longer shows the sentence, so the prompt was not given it."""
    assert faults(told_by("The line failed by itself", "1:4.a1", quote="1:4.p7")) == [
        rules.told("no such sentence", development=1, statement="4.p7", claim="The line failed by itself")]


# --- the story is finished -------------------------------------------------------------------------------------------


def finished(draft, published=NOT_PUBLISHED, developments=(development(1), development(2)), **own):
    """The story and what is handed on with it."""
    written = {field: draft[field] for field in draft if field != "quotations"}         # the rule attaches them
    return rules.finish_story_differentials(developments=developments, published=published, draft={
        **written, "turns": ["A fire breaks out"], "development_pins": [], "pins_withheld": [], "changes": {}, **own})


def finished_story(draft, published=NOT_PUBLISHED):
    after = finished(draft, published)["story"]
    return {field: after[field] for field in after if field != "turns"}


def test_dates_in_a_new_story_are_written_day_first():
    """In the title, in every sentence of the summary, and in the differences."""
    assert finished_story(story(
        "Port closed on March 6", "The port closed on March 6, 2031. It reopens on March 9.",
        systematic=[systematic("The closure since March 6", told_by("It began on March 6", "1:1.a1"),
                               told_by("It began earlier", "1:2.a1"))])) == story(
        "Port closed on 6 March", "The port closed on 6 March 2031. It reopens on 9 March.",
        systematic=[systematic("The closure since 6 March", told_by("It began on 6 March", "1:1.a1"),
                               told_by("It began earlier", "1:2.a1"))])


def test_published_sentences_stay_word_for_word():
    """The title and the first sentence were published as they stand and keep their dates. The second sentence is new,
    and its date is turned."""
    assert finished_story(story("Port closed on March 6", "The port closed on March 6. It reopens on March 9."),
                          published=story("Port closed on March 6", "The port closed on March 6.")) == story(
        "Port closed on March 6", "The port closed on March 6. It reopens on 9 March.")


def test_a_published_difference_stays_word_for_word():
    """The dates of the second difference, which is new, are turned."""
    old = contradiction(told_by("The fire began on March 4", "1:1.a1"), told_by("It began before", "1:2.a1"),
                        note="Known since March 6.")

    def gate(claim, note):
        return contradiction(told_by(claim, "2:1.a2"), told_by("It never shut", "2:2.a2"), note)

    assert finished_story(story(contradictions=[old, gate("The gate shut on March 7", "Known since March 8.")]),
                          published=story(contradictions=[old])) == story(
        contradictions=[old, gate("The gate shut on 7 March", "Known since 8 March.")])


def test_a_published_text_that_was_shortened_is_new():
    """What is left stands inside a published text but was never published as it stands, so its date is turned. The
    first sentence of the note was published whole and stays."""
    def fire(claim, note):
        return contradiction(told_by(claim, "1:1.a1"), told_by("It began before", "1:2.a1"), note)

    assert finished_story(
        story("Port closed on March 6", "The port closed on March 6.",
              [fire("The fire began on March 4", "Known since March 6. The police say no more.")]),
        published=story("Port closed on March 6, 2031", "The port closed on March 6, 2031, after a fire.",
                        [fire("The fire began on March 4, 2031", "Known since March 6. The port says no more.")]),
    ) == story("Port closed on 6 March", "The port closed on 6 March.",
               [fire("The fire began on 4 March", "Known since March 6. The police say no more.")])


def test_turns_pins_counts_and_doubts_are_handed_on_as_they_were_given():
    """The draft also says what turned the story, which differences are pinned or were left without a pin, how much the
    update changed, and which sentences it kept in doubt."""
    given = {"development_pins": [{"development": 2, "difference": "d1"}],
             "pins_withheld": [{"development": 0, "difference": "systematic_differences[0]"}],
             "changes": {"title": "kept", "doubts": [{"text": "A fire destroyed two silos.", "kept": True}]}}
    assert finished(story(), published=story(), **given) == {
        "story": {**story(), "turns": ["A fire breaks out"]}, **given}


# --- the quoted sentences are attached -------------------------------------------------------------------------------

SMOKE = quotation("1.q1a", "The cable had been smoking for a week.", article="1.a2")
FIRST = development(1, difference("d1", "contradictions", side("It is known who did it", "2.p1", quote="2.p1"),
                                  side("Nobody knows who did it", "1.p3")),
                    quotations=[FLAME])
SECOND = development(2, difference("d1", "contradictions", side("The cable smoked", "1.q1a", quote="1.q1a"),
                                   side("The cable was sound", "2.q1b")),
                     quotations=[SMOKE])
SET_ALIGHT = told_by("The silos were set alight", "1:2.a1", quote="1:2.p1")
FAILED = told_by("A cable failed", "2:1.a2")
FAILED_AND_QUOTED = told_by("A cable failed", "2:1.a2", quote="2:1.q1a")
FLAME_CORRECTED = {**FLAME, "english": "At the port they know who set the fire."}
SMOKE_SHORTENED = {**SMOKE, "original": "The cable had been smoking [...]"}


def attached(draft, published=NOT_PUBLISHED, developments=(FIRST, SECOND)):
    """The quotations of the finished story, each with the number of its development."""
    quotations = finished(draft, published, developments)["story"]["quotations"]
    return [(q.pop("development"), q) for q in quotations]


def published_with(*quotations, **differences):
    return story(quotations=[{"development": number, **q} for number, q in quotations], **differences)


def test_a_sentence_that_two_sides_quote_is_attached_once():
    """It is attached in the article's words and in English. The sentence of the second development, which nobody
    quotes, is not."""
    assert attached(story(contradictions=[contradiction(SET_ALIGHT, FAILED)],
                          systematic=[systematic("Who did it", SET_ALIGHT, FAILED)])) == [(1, FLAME)]


def test_every_quoted_sentence_is_attached():
    """One of the two is English: it has no English beside it, which would only repeat it."""
    assert attached(story(contradictions=[contradiction(SET_ALIGHT, FAILED)],
                          systematic=[systematic("The cable", SET_ALIGHT, FAILED_AND_QUOTED)])) == [
        (1, FLAME), (2, SMOKE)]


def test_a_sentence_named_in_the_wrong_development_stops_the_run():
    """The first development holds the sentence, and a side names it in the second."""
    with pytest.raises(ValueError, match="'2.p1'"):
        attached(story(contradictions=[contradiction(told_by("One", "2:2.a1", quote="2:2.p1"), FAILED)]))


def test_a_quotation_that_an_editor_corrected_stays():
    """The first difference keeps its words and its quotation, gains an article and loses its pin: the corrected
    quotation stays. A side of the second is reworded, so its quotation is taken from the development again."""
    published = published_with(
        (1, FLAME_CORRECTED), (2, SMOKE_SHORTENED), contradictions=[contradiction(SET_ALIGHT, FAILED, pinned=True)],
        systematic=[systematic("The cable", told_by("It smoked", "2:1.a2", quote="2:1.q1a"), FAILED)])
    more_articles = told_by("The silos were set alight", "1:2.a1", "1:3.a1", quote="1:2.p1")
    assert attached(story(
        contradictions=[contradiction(more_articles, FAILED)],
        systematic=[systematic("The cable", told_by("It had smoked for a week", "2:1.a2", quote="2:1.q1a"), FAILED)],
    ), published) == [(1, FLAME_CORRECTED), (2, SMOKE)]


def test_only_the_quotation_of_the_reworded_side_is_taken_again():
    """An editor had corrected the quotations of both sides. The side that is kept as it was keeps the correction,
    though the difference is no longer the same."""
    published = published_with((1, FLAME_CORRECTED), (2, SMOKE_SHORTENED),
                               contradictions=[contradiction(SET_ALIGHT, FAILED_AND_QUOTED)])
    reworded = told_by("The silos were set alight by someone the port knows", "1:2.a1", quote="1:2.p1")
    assert attached(story(contradictions=[contradiction(reworded, FAILED_AND_QUOTED)]), published) == [
        (1, FLAME), (2, SMOKE_SHORTENED)]


def test_a_correction_is_not_carried_over_to_another_sentence():
    """The development now quotes the same statement from another article. The difference keeps its words, but the
    corrected sentence is no longer quoted: the development's is attached."""
    now = quotation("2.p1", "Имя поджигателя в порту не тайна.", "The arsonist's name is no secret.", article="2.a2")
    kept = [contradiction(SET_ALIGHT, FAILED)]
    assert attached(story(contradictions=kept), published_with((1, FLAME_CORRECTED), contradictions=kept),
                    [{**FIRST, "quotations": [now]}, SECOND]) == [(1, now)]


def test_a_quotation_that_was_held_back_since_stops_the_run():
    """The development has held back the difference that quotes the sentence, and the draft still quotes it, as the
    published story does. What readers are no longer shown is not attached again."""
    kept = [contradiction(SET_ALIGHT, FAILED)]
    held_back = {**FIRST, "differences": [{**FIRST["differences"][0], "shown": False, "verdict": "weak"}]}
    with pytest.raises(ValueError, match="'2.p1'"):
        attached(story(contradictions=kept), published_with((1, FLAME_CORRECTED), contradictions=kept),
                 [held_back, SECOND])
