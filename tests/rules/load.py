"""Loads the rules of a workflow by the name of their file in rules/."""
import importlib.util
import json
import re
from pathlib import Path


class Rules:
    """The rules of one workflow, called as the runner calls them: by the names of the records, which go in and come out
    as JSON. Several rules change what they are given, so a test must never share a value with a rule."""

    def __init__(self, workflow):
        path = Path(__file__).parents[2] / "rules" / f"{workflow}.py"
        spec = importlib.util.spec_from_file_location("rules", path)
        self.module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.module)

    def __getattr__(self, name):
        rule = getattr(self.module, name)
        return lambda **records: as_json(rule(**as_json(records)))

    def told(self, heading, **blanks):
        """What the model is told: the text under this heading of the prompt's texts.md, with exactly these blanks."""
        text = self.module.TEXTS[heading]
        assert set(re.findall(r"{(\w+)}", text)) == set(blanks), f"the blanks of '{heading}' in texts.md"
        return text.format(**blanks)


def as_json(value):
    return json.loads(json.dumps(value))
