"""Puts rules/ where the rules find it and keeps Python's __pycache__ out of the project, as the runner does."""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.append(str(Path(__file__).parents[2] / "rules"))
