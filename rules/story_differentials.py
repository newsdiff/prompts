"""The fixed rules of the story differentials; how a rule is called: docs/workflows.md."""
import re

from filled_texts import texts_of
from house_style import day_first
from rule_tools import only, shown_to_readers

# Every word that a check here sends the model.
TEXTS = texts_of("prompts/story/4-story-differentials/story-differentials")

SENTENCE_END = re.compile(r"((?<=[.!?])\s+|(?<=[.!?][\"”’»])\s+)")


def story_differentials_input(outlets, glossary, developments, published, removed_developments):
    """The prompt is given the outlets, the spelling of names and the story's developments, each with its shown
    differences, whether each is pinned, and the sentences those quote, always with their English; for a published story
    also its published texts, what has changed in each development, and which were removed. A story of fewer than two
    developments is refused, and so is a pin on a difference that is not shown."""
    if len(developments) < 2:
        raise ValueError("a story of fewer than two developments is that development: 'developments'")
    given = {"outlets": outlets, "glossary": glossary}
    if not published["title"].strip():
        return {"form": "new", "input": {**given, "developments": [as_the_writer_reads(d) for d in developments]}}
    return {"form": "update", "input": {
        **given, "developments": [as_the_writer_reads(d, "state") for d in developments],
        "published": only(published, "title", "summary", "persistent_contradictions", "systematic_differences"),
        "removed_developments": removed_developments}}


def as_the_writer_reads(development, *also):
    shown = shown_to_readers(development)
    names = [d["difference"] for d in shown["differences"]]
    for pin in development["pins"]:
        if pin not in names:
            raise ValueError(f"development {development['development']} shows no difference for its pin {pin!r}")
    return {**only(development, "development", *also, "title", "summary", "first_day", "last_day"),
            "differences": [{**d, "pinned": d["difference"] in development["pins"]} for d in shown["differences"]],
            # the prompt was measured on English sentences given twice
            "quotations": [{**q, "english": q["english"] or q["original"]} for q in shown["quotations"]]}


def sentences_are_of_their_sides(input, answer):
    """The sentence a side quotes is one the development shows now, from an article the side names. One that only the
    published story still quotes is sent back."""
    article = {(d["development"], q["statement"]): q["article"] for d in input["developments"] for q in d["quotations"]}
    faults = []
    for side in (side for difference in differences_of(answer) for side in sides_of(difference)):
        named = [(a["development"], a["article"]) for a in side["articles"]]
        for cited in side["quote_from"]:
            source = article.get((cited["development"], cited["statement"]))
            if source is None:
                faults.append(TEXTS["no such sentence"].format(**cited, claim=side["claim"]))
            elif (cited["development"], source) not in named:
                faults.append(TEXTS["from an article its side does not name"].format(
                    **cited, article=source, claim=side["claim"]))
    return {"faults": faults}


def finish_story_differentials(developments, published, draft):
    """Published text that stands unchanged stays word for word, dates in new text are written day first, and each
    quoted sentence is attached: that of a side kept with its words and its quotation as it was published, with any
    correction made to it, every other from its development. One its development no longer shows stops the run."""
    story = only(draft, "title", "turns", "summary", "persistent_contradictions", "systematic_differences")
    story["title"] = date_new_text(story["title"], [published["title"]])
    story["summary"] = date_new_text(story["summary"], [published["summary"]])
    published_words = [holder[field] for holder, field in texts_of_differences(published)]
    for holder, field in texts_of_differences(story):
        holder[field] = date_new_text(holder[field], published_words)
    story["quotations"] = quoted_sentences(developments, published, story)
    return {"story": story, **only(draft, "development_pins", "pins_withheld", "changes")}


def date_new_text(text, published):
    """Sentence by sentence: one that was published as it stands is left alone, any other has its dates day first."""
    kept = {sentence for whole in published for sentence in SENTENCE_END.split(whole)}
    pairs = zip(SENTENCE_END.split(text), SENTENCE_END.split(day_first(text)), strict=True)
    return "".join(sentence if sentence in kept else dated for sentence, dated in pairs)


def quoted_sentences(developments, published, story):
    current = {(d["development"], q["statement"]): {"development": d["development"], **q}
               for d in developments for q in shown_to_readers(d)["quotations"]}
    as_published = {(q["development"], q["statement"]): q for q in published["quotations"]}
    published_sides = [words_and_quotations(side) for d in differences_of(published) for side in sides_of(d)]
    sides = [words_and_quotations(side) for d in differences_of(story) for side in sides_of(d)]
    kept = {name for side in sides if side in published_sides for name in side[1]}
    quoted = {}
    for name in (name for _, names in sides for name in names):
        if name not in current:
            raise ValueError(f"development {name[0]} shows no quoted sentence of the statement {name[1]!r}")
        # a correction was made to one sentence: it is not carried over to another the statement is quoted by since
        stays = name in kept and name in as_published and as_published[name]["article"] == current[name]["article"]
        quoted[name] = as_published[name] if stays else current[name]
    return list(quoted.values())


def words_and_quotations(side):
    """What must be the same for a published side to count as kept; its articles may change."""
    return side["claim"], [(cited["development"], cited["statement"]) for cited in side["quote_from"]]


def texts_of_differences(story):
    """Where a story-level difference holds words for a reader: its note or aspect, and each side's claim."""
    for difference in differences_of(story):
        yield difference, words_field(difference)
        for side in sides_of(difference):
            yield side, "claim"


def differences_of(story):
    return story["persistent_contradictions"] + story["systematic_differences"]


def words_field(difference):
    return "note" if "note" in difference else "aspect"


def sides_of(difference):
    return difference["sides"] if "sides" in difference else [difference["side_a"], difference["side_b"]]
