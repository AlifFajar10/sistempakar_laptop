"""Backward Chaining (goal-driven) inference engine."""

from __future__ import annotations


def _dedupe_preserve_order(items: list[str]) -> list[str]:
    seen: set[str] = set()
    result: list[str] = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def run_backward(
    goal: str,
    facts: set[str],
    rules: list[dict],
    visited: set[str] | None = None,
) -> dict:
    """Uji satu target hipotesis (goal) terhadap fakta yang tersedia."""
    if visited is None:
        visited = set()

    if goal in facts:
        return {
            "proved": True,
            "missing": [],
            "trace": [f"Fakta '{goal}' sudah terpenuhi."],
        }

    if goal in visited:
        return {
            "proved": False,
            "missing": [goal],
            "trace": [f"Siklus terdeteksi pada '{goal}'."],
        }

    visited.add(goal)
    matching_rules = [r for r in rules if r["then"] == goal]
    if not matching_rules:
        return {
            "proved": False,
            "missing": [goal],
            "trace": [f"Tidak ada rule untuk membuktikan '{goal}'."],
        }

    best_missing: list[str] | None = None
    best_trace: list[str] = []

    for rule in matching_rules:
        missing: list[str] = []
        trace = [f"Cek {rule['id']}: {', '.join(rule['if'])} -> {goal}"]
        for cond in rule["if"]:
            sub = run_backward(cond, facts, rules, visited.copy())
            trace.extend(sub["trace"])
            if not sub["proved"]:
                missing.extend(sub["missing"])

        if not missing:
            return {"proved": True, "missing": [], "trace": trace}

        deduped_missing = _dedupe_preserve_order(missing)
        if best_missing is None or len(deduped_missing) < len(best_missing):
            best_missing = deduped_missing
            best_trace = trace

    return {
        "proved": False,
        "missing": best_missing if best_missing is not None else [goal],
        "trace": best_trace,
    }
