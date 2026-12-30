"""The fixed rules of the development differentials; how a rule is called: docs/workflows.md."""
import re

from filled_texts import texts_of
from house_style import day_first
from rule_tools import NO_CALL, only, shown_sides

# Every word that a check here sends the model.
TEXTS = texts_of("prompts/development/2-development-differentials/development-differentials")


def apply_editor_decisions(differences, decided_by_hand):
    """What an editor removed by hand stays removed, and what an editor held back stays held back."""
    decision = {d["difference"]: d["decision"] for d in decided_by_hand}
    differences = [d for d in differences if decision.get(d["difference"]) != "removed"]
    for d in differences:
        if decision.get(d["difference"]) == "withheld":
            d["shown"] = False
    return {"differences": differences}


def comparison_input(title, first_day, last_day, event_questions, outlets_counted, glossary, ledger, summary,
                     differences):
    """The prompt that compares outlets is given all they say or, later on, what changed and the differences so far,
    also one that is held back and a side the review rejected."""
    given = {"title": title, "first_day": first_day, "last_day": last_day, "event_summary": event_questions["summary"],
             "outlets": outlets_counted, "glossary": glossary}
    # An empty summary, not an empty list of differences, says that no comparison was ever made: every comparison writes
    # a summary, and finding no difference is a complete result.
    if not summary.strip():
        return {"form": "new", "input": {**given, "ledger": ledger["texts"]}}
    cited = {name for d in differences for side in d["sides"] for name in side["statements"]}
    if not (ledger["new"] or ledger["changed"] or cited.intersection(ledger["gone"])):
        return NO_CALL
    return {"form": "update", "input": {
        **given, "ledger": ledger["update_texts"], "changed": only(ledger, "new", "changed", "gone"),
        "summary": summary,
        "differences": [{**only(d, "difference", "kind", "aspect", "note", "shown"),
                         "sides": [only(s, "claim", "statements", "own_voice", "quote_from") for s in d["sides"]]}
                        for d in differences]}}


NAME_OF_A_LINE = re.compile(r"^ *(?:other: )?(\d+\.\S+) ", re.MULTILINE)


def sides_rest_on_what_was_given(input, answer):
    """Every statement a side rests on is a line of the ledger the prompt was given or, on an update, one that a
    difference it was given rests on; none is one the outlets no longer make."""
    given = {name for text in input["ledger"].values() for name in NAME_OF_A_LINE.findall(text)}
    given.update(name for d in input.get("differences", []) for side in d["sides"] for name in side["statements"])
    given.difference_update(input.get("changed", {}).get("gone", []))
    return {"faults": [TEXTS["a statement not given"].format(side=place, difference=number, name=name)
                       for number, d in enumerate(answer["differences"]) for place, side in enumerate(d["sides"])
                       for name in side["statements"] if name not in given]}


def each_is_withdrawn_once(input, answer):
    """No difference is named twice among those withdrawn."""
    withdrawn = answer["withdrawn"]
    return {"faults": [f"'{name}' is withdrawn twice" for name in dict.fromkeys(withdrawn) if withdrawn.count(name) > 1]}


SENT_BACK_ABOVE = 200     # above the limit the text states: a retry is worth it only for a summary that has run away


def summary_has_not_run_away(input, answer):
    """A summary is about 100 words and may be longer for a point the reader needs. Only one of more than 200 is sent
    back."""
    words = len(answer["summary"].split())
    if words <= SENT_BACK_ABOVE:
        return {"faults": []}
    return {"faults": [TEXTS["summary too long"].format(words=words)]}


def lay_comparison_over_kept_differences(comparison, ledger, differences, decided_by_hand, next_difference, summary,
                                         quality_flags):
    """New differences are added, revised ones are reworded and withdrawn ones go. A difference the comparison does not
    mention stays word for word, unless the outlets no longer say what it rests on; when that costs it a side readers
    were shown, or the outlets' own voice on one, it is judged again. Dates in new text are written day first."""
    differences = [d for d in differences if d["difference"] not in comparison["withdrawn"]]
    kept = {d["difference"]: d for d in differences}
    held_back = {d["difference"] for d in decided_by_hand if d["decision"] == "withheld"}
    for new in comparison["differences"]:
        if new["revises"]:
            entry = kept[new["revises"]]
        else:
            entry = {"difference": f"d{next_difference}"}
            differences.append(entry)
            next_difference += 1
        entry.update({"kind": new["kind"], "aspect": day_first(new["aspect"]), "note": day_first(new["note"]),
                      "sides": [{**side, "claim": day_first(side["claim"]), "outlets": [], "articles": []}
                                for side in new["sides"]],
                      "shown": new["shown"] and entry["difference"] not in held_back,
                      "verdict": "", "class": "", "reason": "", "rejected_sides": []})
    revised = {new["revises"] for new in comparison["differences"]}
    for d in differences:
        if d["difference"] in kept and d["difference"] not in revised:
            withdraw_lost_voices(d, ledger)
        drop_what_is_gone(d, ledger["gone"])
    return {"differences": [d for d in differences if has_its_sides(d)], "next_difference": next_difference,
            "summary": day_first(comparison["summary"].strip()) or summary,
            "quality_flags": comparison["quality_flags"] or quality_flags}


def withdraw_lost_voices(difference, ledger):
    """A side that lost its last statement in an outlet's own voice is no longer worded as the outlets' own account."""
    touched = {*ledger["gone"], *ledger["changed"]}   # changed: of two voices under one name, the own one can go alone
    own = {line["name"] for line in ledger["statements"] if line["voice"] == "own"}
    shown = shown_sides(difference)
    for place, side in enumerate(difference["sides"]):
        if side["own_voice"] and touched.intersection(side["statements"]) and not own.intersection(side["statements"]):
            side["own_voice"] = False
            if place in shown:
                judge_again(difference)


def drop_what_is_gone(difference, gone):
    """A side loses the statements its outlets no longer make and the quotation of one; a side without any goes."""
    shown = shown_sides(difference)
    for side in difference["sides"]:
        side["statements"] = [name for name in side["statements"] if name not in gone]
        if side["quote_from"] in gone:
            side["quote_from"] = ""
    left = [place for place, side in enumerate(difference["sides"]) if side["statements"]]
    difference["sides"] = [difference["sides"][place] for place in left]
    difference["rejected_sides"] = [{**r, "side": left.index(r["side"])} for r in difference["rejected_sides"]
                                    if r["side"] in left]
    if not set(shown) <= set(left):
        judge_again(difference)


def judge_again(difference):
    """A shown difference loses its verdict; one that is held back keeps it, with its reason."""
    if difference["shown"]:
        difference.update({"verdict": "", "class": "", "reason": "", "rejected_sides": []})


def has_its_sides(difference):
    """A contradiction and a framing difference need two sides, an exclusive one."""
    return len(difference["sides"]) >= (2 if difference["kind"] in ("contradictions", "framing") else 1)
