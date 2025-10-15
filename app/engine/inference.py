from __future__ import annotations

from typing import Dict, Iterable, List, Set, Tuple

from .rules import evaluate_condition


def _count_topk_above(indicators: Dict[str, float], fields: Iterable[str], threshold: float) -> int:
    return sum(1 for f in fields if float(indicators.get(f, 0.0)) >= threshold)


def evaluate(ind: Dict[str, float], cfg: Dict) -> Tuple[int, List[str], Set[str]]:
    score = 0
    fired: List[str] = []
    causes: Set[str] = set()

    for rule in cfg.get("rules", []):
        rule_id = str(rule.get("id"))
        points = int(rule.get("points", 0))
        rule_causes = list(rule.get("causes", []))

        when_ok = True
        when_exprs = rule.get("when", [])
        if when_exprs:
            when_ok = all(evaluate_condition(expr, ind) for expr in when_exprs)

        topk_ok = True
        topk_cfg = rule.get("when_any_topk")
        if topk_cfg:
            k = int(topk_cfg.get("k", 1))
            fields = list(topk_cfg.get("fields", []))
            threshold = float(topk_cfg.get("threshold", 0))
            topk_ok = _count_topk_above(ind, fields, threshold) >= k

        if when_ok and topk_ok:
            score += points
            fired.append(rule_id)
            for c in rule_causes:
                causes.add(str(c))

    return score, fired, causes


def level_from_score(score: int, scoring_cfg: Dict[str, int]) -> str:
    low_max = int(scoring_cfg.get("low_max", 19))
    medium_max = int(scoring_cfg.get("medium_max", 44))
    if score <= low_max:
        return "bajo"
    if score <= medium_max:
        return "medio"
    return "alto"

