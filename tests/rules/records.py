"""The records that the tests of several workflows share. Every outlet, person and place is invented.

A statement is named as in the ledger: 1.q3a is answer a of outlet 1 to question 3, 2.p1 is position 1 of outlet 2."""

COURIER = {"id": 1, "name": "The Callis Courier", "country_code": "XA"}
DISPATCH = {"id": 2, "name": "Vessmark Dispatch", "country_code": "XB"}
BULLETIN = {"id": 3, "name": "Harrow Quay Bulletin", "country_code": "XB"}


def side(claim, *statements, own=True, quote="", articles=None):
    """A side of a difference. Unless `articles` says otherwise, each statement is from its outlet's article a1."""
    if articles is None:
        articles = list(dict.fromkeys(f"{outlet_of(name)}.a1" for name in statements))
    return {"claim": claim, "statements": list(statements), "own_voice": own, "quote_from": quote,
            "outlets": list(dict.fromkeys(outlet_of(ref) for ref in articles)), "articles": articles}


def outlet_of(name):
    return int(name.split(".")[0])


def difference(id, kind, *sides, aspect="", note="", shown=True, verdict="sound", reason="As judged.", rejected=()):
    """A difference as it is stored. `rejected` holds the places of the sides the review rejected, counted from 0."""
    return {"difference": id, "kind": kind, "aspect": aspect, "note": note, "sides": list(sides), "shown": shown,
            "verdict": verdict, "class": "", "reason": reason,
            "rejected_sides": [{"side": place, "class": "single_voice"} for place in rejected]}


def as_shown(difference, **also):
    """What a prompt of the story workflows is given of a difference: nothing of what the review noted on it."""
    return {**{field: difference[field] for field in ("difference", "kind", "aspect", "note", "sides")}, **also}


def quotation(statement, original, english="", article=None):
    """A quoted sentence; one with an English translation is Russian."""
    return {"statement": statement, "original": original, "english": english, "lang": "ru" if english else "en",
            "article": article or f"{outlet_of(statement)}.a1"}
