"""The fixed part of the house style: what a program settles in a text written for a reader."""
import re

MONTH = "January|February|March|April|May|June|July|August|September|October|November|December"
MONTH_FIRST = re.compile(rf"\b(?P<month>{MONTH})\s+(?P<day>\d{{1,2}})(?P<th>st|nd|rd|th)?\b"
                         r"(?:(?P<to>\s?[-–]\s?|\s+(?:and|to|through)\s+)(?P<last>\d{1,2})(?P<last_th>st|nd|rd|th)?\b"
                         r"|(?![-–]\d))"                     # March 6-2026: no date is made of half of it
                         r"(?:,?\s+(?P<year>(?:19|20)\d\d)\b)?")
QUOTED = re.compile(r"\"[^\"]*\"|“[^”]*”|(?<!\w)'[^']*'(?!\w)|‘[^’]*’")


def day_first(text):
    """Dates are written day first, 6 March and not March 6, but for five kinds that are left alone."""
    quotations = [m.span() for m in QUOTED.finditer(text)]

    def turned(m):
        before, after = text[:m.start()], text[m.end():]
        day, last = int(m["day"]), int(m["last"] or 0)
        in_quotes = any(start <= m.start() < end for start, end in quotations)
        is_ordinal = m["th"] or m["last_th"]                                           # March 6th
        out_of_range = not 1 <= day <= 31 or (m["last"] and not day < last <= 31)      # March 45, March 8-6
        in_name = re.search(r"\bthe\s+$", before, re.I) and re.match(r"\s+[A-Z]", after)     # the March 9 Committee
        could_be_count = (m["last"] and m["to"].strip() not in ("-", "–") and not m["year"]
                          and not re.match(r"\s*(?:[,.;:)!?]|$)", after))               # March 6 and 8 silos
        if in_quotes or is_ordinal or out_of_range or in_name or could_be_count:
            return m[0]
        days = f"{day}{m['to']}{last}" if m["last"] else str(day)
        return " ".join(filter(None, (days, m["month"], m["year"])))

    return MONTH_FIRST.sub(turned, text)
