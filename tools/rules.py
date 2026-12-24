"""This book's word lists, limits and choice of checks (editorial/rules.yaml)."""

import yaml

from paths import EDITORIAL

RULES = yaml.safe_load((EDITORIAL / "rules.yaml").read_text(encoding="utf-8"))
