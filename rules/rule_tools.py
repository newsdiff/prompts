"""Small helpers that the rules of any workflow can import."""

NO_CALL = {}                # what a rule that prepares a prompt's input answers when no call is to be made


def only(item, *fields):
    """The item with these fields and no other."""
    return {field: item[field] for field in fields}


def shown_sides(difference):
    """The places, counted from 0, of the sides a reader is shown: all but those the review rejected on a difference it
    found sound. A weak or wrong difference is held back whole, so one that an editor shows again has every side."""
    rejected = {r["side"] for r in difference["rejected_sides"]} if difference["verdict"] == "sound" else set()
    return [place for place in range(len(difference["sides"])) if place not in rejected]


def shown_to_readers(development):
    """A development's shown differences, without their rejected sides and what the review noted on them, and the
    sentences they quote."""
    shown = [{**only(d, "difference", "kind", "aspect", "note"), "sides": [d["sides"][n] for n in shown_sides(d)]}
             for d in development["differences"] if d["shown"]]
    quoted = {side["quote_from"] for d in shown for side in d["sides"]}
    return {"differences": shown, "quotations": [q for q in development["quotations"] if q["statement"] in quoted]}
