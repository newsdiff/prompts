"""The sentences a rule sends a model lie in files that a person can read. Here such a file is taken apart."""
import re
from pathlib import Path


def texts_of(prompt):
    """{heading: the text under it} of the texts.md of the prompt in this folder, named from the top folder. What
    stands above the first heading is for the person who reads the file."""
    path = Path(__file__).parents[1] / prompt / "texts.md"
    _, *parts = re.split(r"^## (.+)\n", path.read_text(encoding="utf-8"), flags=re.M)
    return {heading: text.strip("\n") for heading, text in zip(parts[::2], parts[1::2])}
