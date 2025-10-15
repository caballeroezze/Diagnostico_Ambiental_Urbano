from __future__ import annotations

import re
from typing import Any, Dict, List

import yaml


def load_rules(path: str) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as fh:
        data = yaml.safe_load(fh) or {}
    # Normalización mínima
    data.setdefault("scoring", {"low_max": 19, "medium_max": 44})
    data.setdefault("alerts", {})
    data.setdefault("rules", [])
    return data


_RANGE_RE = re.compile(r"^\s*(?P<a>[-+]?\d+(?:\.\d+)?)\s*<=\s*(?P<field>[a-zA-Z_][a-zA-Z0-9_]*)\s*<=\s*(?P<b>[-+]?\d+(?:\.\d+)?)\s*$")
_CMP_RE = re.compile(r"^\s*(?P<field>[a-zA-Z_][a-zA-Z0-9_]*)\s*(?P<op>>=|<=|>|<|==)\s*(?P<val>[-+]?\d+(?:\.\d+)?)\s*$")


def evaluate_condition(expr: str, indicators: Dict[str, float]) -> bool:
    m = _RANGE_RE.match(expr)
    if m:
        a = float(m.group("a"))
        field = m.group("field")
        b = float(m.group("b"))
        val = float(indicators.get(field, 0.0))
        return a <= val <= b

    m = _CMP_RE.match(expr)
    if not m:
        return False
    field = m.group("field")
    op = m.group("op")
    val = float(m.group("val"))
    cur = float(indicators.get(field, 0.0))

    if op == ">=":
        return cur >= val
    if op == ">":
        return cur > val
    if op == "<=":
        return cur <= val
    if op == "<":
        return cur < val
    if op == "==":
        return cur == val
    return False

