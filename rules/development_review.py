"""The fixed rules of the development review; how a rule is called: docs/workflows.md."""
from filled_texts import texts_of
from rule_tools import NO_CALL, only

# Every word that a check here sends the model.
TEXTS = texts_of("prompts/development/3-development-review/development-review")


def review_input(title, summary, outlets, ledger, differences):
    """The prompt that judges is given each shown difference not yet judged, with who says each side and in which
    words."""
    to_judge = [d for d in differences if d["shown"] and not d["verdict"]]
    if not to_judge:
        return NO_CALL
    lines = ledger["statements"]
    return {"form": "new", "input": {"title": title, "summary": summary, "outlets": outlets, "differences": [
        {**only(d, "difference", "kind", "aspect", "note"),
         "sides": [{**only(side, "claim", "own_voice"),
                    "statements": [only(line, "name", "outlet", "voice", "attributed_to", "quote", "english")
                                   for line in lines if line["name"] in side["statements"]]} for side in d["sides"]]}
        for d in to_judge]}}


def rejected_sides_can_go(input, answer):
    """A side is rejected on a sound difference only where the outlets tell one matter differently, and only when it is
    there, is named once and leaves two. On a difference that is not sound, which is held back whole, what is rejected
    is recorded and not looked at."""
    given = {d["difference"]: d for d in input["differences"]}
    return {"faults": [TEXTS["rejected sides cannot go"].format(difference=judged["difference"])
                       for judged in answer["verdicts"]
                       if judged["verdict"] == "sound" and judged["difference"] in given
                       and not can_go(judged["rejected_sides"], given[judged["difference"]])]}


def record_verdicts(review, differences):
    """A difference the review does not find sound is held back whole. A side it rejects on a sound one is held back
    alone: it stays in the difference, named in rejected_sides, and is shown again when it is taken out of that
    list."""
    kept = {d["difference"]: d for d in differences}
    for judged in review["verdicts"]:
        d = kept[judged["difference"]]
        d.update(only(judged, "verdict", "class", "reason", "rejected_sides"))
        d["shown"] = d["shown"] and judged["verdict"] == "sound"
        if judged["verdict"] == "sound" and not can_go(judged["rejected_sides"], d):
            raise ValueError(f"the review rejects a side that cannot go: {judged['difference']!r}")
    return {"differences": differences}


def can_go(rejected, difference):
    places = [r["side"] for r in rejected]
    left = set(range(len(difference["sides"]))).difference(places)
    each_is_there_and_named_once = len(left) + len(places) == len(difference["sides"])
    return not places or (difference["kind"] == "framing" and each_is_there_and_named_once and len(left) >= 2)


def resolve_differences(outlets, ledger, differences):
    """Each side gets its outlets, its articles and, where one of its own statements has a sentence to show a reader,
    its quoted sentence. So does a side that is not shown, a rejected one too, so that nothing is missing when an
    editor restores it. It is noted if all outlets are of one country."""
    quotations = {}
    for side in (side for d in differences for side in d["sides"]):
        lines = [line for name in side["statements"] for line in ledger["statements"] if line["name"] == name]
        side["outlets"] = each_once(line["outlet"] for line in lines)
        side["articles"] = each_once(f"{line['outlet']}.{ref}" for line in lines for ref in line["articles"])
        quoted = line_to_quote([line for line in lines if line["name"] == side["quote_from"]])
        if quoted and (quoted["quote_lang"] == "en" or quoted["english"].strip()):
            quotations[quoted["name"]] = {
                "statement": quoted["name"], "original": quoted["quote"],
                "english": "" if quoted["quote_lang"] == "en" else quoted["english"], "lang": quoted["quote_lang"],
                "article": f"{quoted['outlet']}.{quoted['quote_article']}"}
        else:
            side["quote_from"] = ""        # nothing a reader could be shown
    return {"differences": differences, "quotations": list(quotations.values()),
            "single_country": len({o["country_code"] for o in outlets}) == 1}


def line_to_quote(lines):
    """Of several voices the outlet's own, else the first speaker with a name."""
    found = [line for line in lines if line["quote"].strip()]
    own = next((line for line in found if line["voice"] == "own"), None)
    return own or next((line for line in found if line["attributed_to"].strip()), None)


def each_once(values):
    """The values in their order, without repeats."""
    return list(dict.fromkeys(values))
