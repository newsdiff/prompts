"""The fixed rules of the story review; how a rule is called: docs/workflows.md.

The first prepares the prompt's input. The next two are checks named in the prompt's step.yaml: they read the step's
input and the model's answer, and name the faults. The fourth is the workflow's last step. One function, `locate`, finds
a correction in the draft for the checks and for the last step.
"""
from itertools import combinations
from typing import NamedTuple

from filled_texts import texts_of
from rule_tools import only, shown_sides, shown_to_readers

# Every word that a check here sends the model.
TEXTS = texts_of("prompts/story/5-story-review/story-review")

# What the prompt allows to be done about a fault of each class, and the stages it names as the maker of one.
CORRECTED = ("title_not_event", "title_disputed_fact", "title_multi_claim", "title_same_as_sibling",
             "contradicts_sibling", "exclusive_claim", "misattributed", "trivia", "scope_drift", "quote_not_verbatim",
             "outlet_country", "name_variant", "formatting", "entry_not_a_difference", "entry_not_exclusive",
             "entry_misstated", "entry_off_subject")
RECORDED = ("lead_not_news", "thin", "not_an_event", "unrelated_article")
ACTIONS = {**dict.fromkeys(CORRECTED, ("edit", "none", "hold")), **dict.fromkeys(RECORDED, ("none",)),
           "unrelated_development": ("delink", "none", "hold"), "other": ("none", "hold")}
STAGES = ("formation", "dev_analysis", "synthesis", "story_formation", "unknown")


def story_review_input(outlets, glossary, story, developments, sibling_stories, check_findings, removed_developments,
                       note_from_desk):
    """The prompt is given the story's own texts without its turns; each development's texts and the number of its
    articles, and of one in scope also its quality flags, its shown differences and the sentences those quote; and, as
    they were handed in, the outlets, the spelling of names, the sibling stories, what the fixed checks found, the
    removed developments and the editor's note. A side is counted among those the prompt is given. A finding of the
    checks on a development out of scope, a difference not shown or a rejected side stops the run."""
    return {"form": "new", "input": {
        "outlets": outlets, "glossary": glossary,
        "story": only(story, "title", "summary", "persistent_contradictions", "systematic_differences", "quotations"),
        "developments": [as_the_review_reads(d) for d in developments], "sibling_stories": sibling_stories,
        "check_findings": [with_side_as_shown(c, developments) for c in check_findings],
        "removed_developments": removed_developments, "note_from_desk": note_from_desk}}


def as_the_review_reads(development):
    given = only(development, "development", "in_scope", "title", "summary", "first_day", "last_day", "article_count")
    if not development["in_scope"]:
        return {**given, "quality_flags": [], "differences": [], "quotations": []}
    return {**given, "quality_flags": development["quality_flags"], **shown_to_readers(development)}


def with_side_as_shown(check, developments):
    if check["on"] == "story":
        return check
    if not any(d["in_scope"] for d in developments if d["development"] == check["development"]):
        raise ValueError(f"a finding of the checks is on no development in scope: {check['id']!r}")
    if not check["difference"]:
        return check
    difference = stored_difference(check, developments)
    if not difference["shown"]:
        raise ValueError(f"a finding of the checks is on a difference that is not shown: {check['id']!r}")
    if check["side"] == -1:
        return check
    places = shown_sides(difference)
    if check["side"] not in places:
        raise ValueError(f"a finding of the checks is on a rejected side: {check['id']!r}")
    return {**check, "side": places.index(check["side"])}


def stored_difference(finding, developments):
    """The difference a finding names, with every side it has."""
    for development in developments:
        for difference in development["differences"] if development["development"] == finding["development"] else []:
            if difference["difference"] == finding["difference"]:
                return difference
    raise ValueError(f"development {finding['development']} has no difference {finding['difference']!r}")


def edits_can_be_applied(input, answer):
    """Every finding is on a text of the story or of a development in scope and names a difference, a side or a quotation
    that is there; its class, its action and the stage that made the fault are ones the prompt has, and go together.
    Every correction can be made: it changes something, the words it replaces are found exactly once, or are one whole
    field of what is removed, no two corrections touch the same words, and none changes what another removes."""
    faults, places = [], []
    for number, finding in enumerate(answer["review_findings"]):
        try:
            class_action_and_stage_go_together(finding)
            place = locate(finding, draft_of(finding, input["story"], input["developments"]), input["check_findings"])
            if place:
                places.append((number, place))
        except CannotBeApplied as why:
            faults.append(TEXTS["a finding that cannot stand"].format(number=number, why=why, **finding))
    return {"faults": faults + collisions(places)}


def verdicts_follow_from_findings(input, answer):
    """The verdict of the story and of each development, clean, edited or on hold, follows from what was found in it. A
    finding that holds a development holds the story too, and a story says why it is on hold, and only then."""
    findings, story, faults = answer["review_findings"], answer["story_verdict"], []
    for given in answer["development_verdicts"]:
        made = made_by_actions(f["action"] for f in findings
                               if f["on"] == "development" and f["development"] == given["development"])
        if given["verdict"] != made:
            faults.append(TEXTS["verdict of a development"].format(**given, made=made))
    actions = [f["action"] for f in findings if f["on"] == "story" or f["action"] == "hold"]
    actions += ["edit" for f in findings if f["action"] == "delink"]
    made = made_by_actions(actions)
    if story["verdict"] != made:
        faults.append(TEXTS["verdict of the story"].format(verdict=story["verdict"], made=made))
    if made == "hold" and not story["hold_reason"].strip():
        faults.append(TEXTS["hold without a reason"])
    if made != "hold" and story["hold_reason"].strip():
        faults.append(TEXTS["reason without a hold"])
    return {"faults": faults}


def finalize_story_review(story, developments, check_findings, raw_review):
    """The words a correction replaces, its "before", are set to the exact characters of the draft, and a side is
    counted among all the sides the difference has, also the rejected ones the prompt was not given. The verdicts are
    put in the order of the developments, and one that was out of scope is marked "unchanged"."""
    given = [as_the_review_reads(d) for d in developments]
    for finding in raw_review["review_findings"]:
        place = locate(finding, draft_of(finding, story, given), check_findings)
        if place:
            finding["before"] = place.passage
        if finding["side"] != -1:
            finding["side"] = shown_sides(stored_difference(finding, developments))[finding["side"]]
    verdicts = {v["development"]: v["verdict"] for v in raw_review["development_verdicts"]}
    return {"story_verdict": raw_review["story_verdict"],
            "development_verdicts": [{"development": d["development"],
                                      "verdict": verdicts[d["development"]] if d["in_scope"] else "unchanged"}
                                     for d in developments],
            "review_findings": raw_review["review_findings"]}


def made_by_actions(actions):
    actions = set(actions)
    return "hold" if "hold" in actions else "edited" if "edit" in actions else "clean"


# --- where a correction stands in the draft ------------------------------------------------------------------------


class CannotBeApplied(Exception):
    """Holds the text under a heading of texts.md, its blanks filled."""

    def __init__(self, heading, **blanks):
        super().__init__(TEXTS[heading].format(**blanks))


class Place(NamedTuple):
    address: tuple          # what is corrected, from the outside in: ("development", 2, "d1", "side", 0)
    passage: str            # the exact characters of the draft
    start: int
    end: int
    removes: bool = False
    sides: int = 0          # how many sides the difference has that loses one


def class_action_and_stage_go_together(finding):
    allowed = ACTIONS.get(finding["class"])
    if allowed is None:
        raise CannotBeApplied("no such class")
    if finding["action"] not in allowed:
        either = f" {TEXTS['between two actions']} ".join(allowed)
        raise CannotBeApplied("action not of its class", allowed=either, action=finding["action"])
    if finding["made_by"] not in STAGES:
        raise CannotBeApplied("no such stage", made_by=finding["made_by"])


def draft_of(finding, story, developments):
    """The story or the development a finding is on. A story of one development has no text to correct or to hold; what
    is only recorded of it can stand."""
    if finding["on"] == "story":
        if not story["title"] and finding["action"] != "none":
            raise CannotBeApplied("story without a text")
        return story
    for development in developments:
        if development["development"] == finding["development"] and development["in_scope"]:
            return development
    raise CannotBeApplied("development not in scope", development=finding["development"])


def locate(finding, draft, check_findings):
    """The one place in the draft that a correction speaks of; none for a finding that corrects nothing, though what it
    names must be there."""
    whole = ("story",) if finding["on"] == "story" else ("development", finding["development"])
    field, named = finding["field"], finding["difference"] or finding["quote_from"] or finding["side"] != -1
    corrects = finding["action"] in ("edit", "delink")
    if finding["action"] == "delink":
        if whole == ("story",) or field != "membership" or named or finding["remove"]:
            raise CannotBeApplied("taken out is more than a development")
        if alike(finding["before"]) != alike(draft["title"]):
            raise CannotBeApplied("before is not the title")
        return Place(whole + ("membership",), draft["title"], 0, len(draft["title"]))
    if field == "membership":
        raise CannotBeApplied("membership without delink")
    if field in ("title", "summary"):
        if named or finding["remove"]:
            raise CannotBeApplied("more than words in a text", field=field)
        texts, sides = [(whole + (field,), draft[field])], 0
    elif finding["quote_from"]:
        texts, sides = in_a_quotation(finding, draft, check_findings, whole), 0
    elif named or corrects:
        texts, sides = in_a_difference(finding, draft, whole)
    return one_place(finding, texts, sides) if corrects else None


def in_a_quotation(finding, draft, check_findings, whole):
    """The texts a correction of a quotation can stand in: the original words, or else the English of them; both when it
    is removed. In a long story the original was left out: the passage of the check finding that is answered stands for
    it."""
    if finding["difference"] or finding["side"] != -1:
        raise CannotBeApplied("a quote with a difference")
    for quotation in draft["quotations"]:
        if quotation["statement"] == finding["quote_from"] and quotation.get("development") in (None, finding["development"]):
            break
    else:
        raise CannotBeApplied("no such quote", quote=finding["quote_from"])
    original = quotation["original"] or next(
        (c["passage"] for c in check_findings if c["id"] == finding["answers_check"]), "")
    address = whole + ("quote", finding["development"], finding["quote_from"])
    if finding["remove"]:
        return [(address, original), (address, quotation["english"])]
    in_english = not spans(original, finding["before"]) and spans(quotation["english"], finding["before"])
    return [(address + ("english",), quotation["english"]) if in_english else (address + ("original",), original)]


def in_a_difference(finding, draft, whole):
    """The texts a correction of a difference can stand in, and how many sides the difference has when one is named:
    the claim of that side, the aspect of a framing or the note of an exclusive; every text of a difference removed
    whole."""
    if whole == ("story",):
        raise CannotBeApplied("a difference of the story")
    difference = next((d for d in draft["differences"] if d["difference"] == finding["difference"]), None)
    if difference is None:
        raise CannotBeApplied("no such difference", difference=finding["difference"])
    address, side, sides = whole + (difference["difference"],), finding["side"], difference["sides"]
    if side != -1:
        if not 0 <= side < len(sides):
            raise CannotBeApplied("no such side", difference=difference["difference"], side=side)
        if finding["remove"] and difference["kind"] != "framing":
            raise CannotBeApplied("a side that cannot go")
        return [(address + ("side", side), sides[side]["claim"])], len(sides)
    if finding["remove"]:
        return [(address, text) for text in (difference["aspect"], difference["note"], *(s["claim"] for s in sides))], 0
    field = {"framing": "aspect", "exclusives": "note"}.get(difference["kind"])
    if field is None and finding["action"] == "edit":
        raise CannotBeApplied("a contradiction without a side")
    return [(address + (field,), difference[field])] if field else [], 0


def one_place(finding, texts, sides):
    """Where the words a correction replaces stand. What is removed is named by one of its fields, whole: that field is
    meant, though its words may stand inside another too."""
    if finding["remove"]:
        for address, text in texts:
            if text and alike(text) == alike(finding["before"]):
                return Place(address, text, 0, len(text), True, sides)
    found = [Place(address, text[start:end], start, end, finding["remove"], sides)
             for address, text in texts for start, end in spans(text, finding["before"])]
    if len(found) != 1:
        raise CannotBeApplied("before not found once", times=len(found), before=finding["before"])
    if not finding["remove"] and finding["after"] in (finding["before"], found[0].passage):
        raise CannotBeApplied("nothing corrected")
    return found[0]


MARKS = str.maketrans("’ʼ‘“”„«»", "'''\"\"\"\"\"")


def alike(text):
    """Quotation marks and apostrophes made alike, one character for one."""
    return text.translate(MARKS)


def spans(text, passage):
    """Where the passage begins and ends, each time it stands in the text."""
    text, passage = alike(text), alike(passage)
    return [(at, at + len(passage)) for at in range(len(text)) if passage and text.startswith(passage, at)]


def collisions(places):
    """Corrections that cannot be made together."""
    faults = []
    for (m, a), (n, b) in combinations(places, 2):
        if (a.removes and inside(b, a.address)) or (b.removes and inside(a, b.address)):
            faults.append(TEXTS["one removes what the other corrects"].format(first=m, second=n))
        elif a.address == b.address and a.start < b.end and b.start < a.end:
            faults.append(TEXTS["both correct the same words"].format(first=m, second=n))
    lost = {}               # the sides each framing difference loses
    for _, place in places:
        if place.removes and place.sides:
            lost.setdefault(place.address[:-2], {})[place.address] = place.sides
    for difference, gone in lost.items():
        if max(gone.values()) - len(gone) < 2:
            faults += [TEXTS["corrects what goes"].format(number=n) for n, place in places
                       if not place.removes and inside(place, difference) and place.address not in gone]
    return faults


def inside(place, address):
    return place.address[:len(address)] == address
