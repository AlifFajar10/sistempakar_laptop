"""Forward Chaining (data-driven) inference engine."""

from __future__ import annotations


def run_forward(facts: set[str], rules: list[dict]) -> dict:
    """Telusuri fakta awal menuju kesimpulan kerusakan menggunakan rule IF-THEN."""
    known = set(facts)
    used: set[str] = set()
    steps: list[dict] = []
    conclusions: list[str] = []

    changed = True
    while changed:
        changed = False
        for rule in rules:
            rule_id = rule["id"]
            if rule_id in used:
                continue
            conditions = rule["if"]
            if set(conditions).issubset(known):
                target = rule["then"]
                known.add(target)
                used.add(rule_id)
                changed = True
                steps.append({"rule_id": rule_id, "if": conditions, "then": target})
                if target not in conclusions:
                    conclusions.append(target)

    return {"conclusions": conclusions, "steps": steps}
