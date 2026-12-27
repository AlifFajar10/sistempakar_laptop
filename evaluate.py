"""Evaluasi & Black-Box Testing untuk Forward Chaining dan Backward Chaining."""

from __future__ import annotations

import json
from pathlib import Path

from engine import run_backward, run_forward

KB_PATH = Path(__file__).resolve().parent / "data" / "rules.json"


def load_kb(path: Path = KB_PATH) -> dict:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def run_evaluation() -> dict:
    """Jalankan skenario uji terstruktur terhadap basis aturan R1-R8."""
    kb = load_kb()
    rules = kb["rules"]
    symptom_ids = {s["id"] for s in kb["symptoms"]}

    # 1. Validasi integritas basis pengetahuan
    missing_refs = [
        (r["id"], code)
        for r in rules
        for code in r["if"]
        if code not in symptom_ids
    ]

    # 2. Uji konsistensi Forward & Backward untuk setiap rule R1-R8
    rule_cases = []
    for rule in rules:
        facts = set(rule["if"])
        target = rule["then"]

        fw = run_forward(facts, rules)
        bw = run_backward(target, facts, rules)

        fw_ok = target in fw["conclusions"]
        bw_ok = bw["proved"] is True and bw["missing"] == []
        rule_cases.append(
            {
                "rule_id": rule["id"],
                "goal": target,
                "premise_count": len(facts),
                "forward_pass": fw_ok,
                "backward_pass": bw_ok,
            }
        )

    # 3. Uji kasus parsial & negatif (black-box)
    blackbox_cases = [
        {
            "name": "Forward: fakta kosong",
            "pass": run_forward(set(), rules)["conclusions"] == [],
        },
        {
            "name": "Forward: gejala parsial K1 (G01, G02)",
            "pass": run_forward({"G01", "G02"}, rules)["conclusions"] == [],
        },
        {
            "name": "Backward: gejala parsial K1 mengembalikan missing",
            "pass": (
                run_backward("K1", {"G01", "G02"}, rules)["proved"] is False
                and len(run_backward("K1", {"G01", "G02"}, rules)["missing"]) > 0
            ),
        },
        {
            "name": "Forward: multi-kerusakan (K7 + K8)",
            "pass": set(run_forward({"G29", "G30", "G31"}, rules)["conclusions"]) == {"K7", "K8"},
        },
    ]

    total_rule_checks = len(rule_cases) * 2
    passed_rule_checks = sum(
        int(c["forward_pass"]) + int(c["backward_pass"]) for c in rule_cases
    )
    total_bb = len(blackbox_cases)
    passed_bb = sum(int(c["pass"]) for c in blackbox_cases)

    return {
        "symptom_count": len(symptom_ids),
        "rule_count": len(rules),
        "missing_symptom_refs": missing_refs,
        "rule_cases": rule_cases,
        "blackbox_cases": blackbox_cases,
        "rule_match_rate": round(passed_rule_checks / total_rule_checks * 100, 2),
        "blackbox_pass_rate": round(passed_bb / total_bb * 100, 2),
    }


if __name__ == "__main__":
    summary = run_evaluation()
    print("=== RINGKASAN EVALUASI BASIS ATURAN ===")
    print(f"Gejala terdaftar : {summary['symptom_count']}")
    print(f"Jumlah rule      : {summary['rule_count']}")
    if summary["missing_symptom_refs"]:
        print(f"Peringatan kode belum terdaftar di daftar gejala: {summary['missing_symptom_refs']}")
    print(f"Kesesuaian Rule (Forward & Backward): {summary['rule_match_rate']}%")
    print(f"Black-Box Test Pass Rate            : {summary['blackbox_pass_rate']}%")
    print("\nDetail per Rule:")
    for c in summary["rule_cases"]:
        print(
            f"  {c['rule_id']} -> {c['goal']} | "
            f"Forward={'OK' if c['forward_pass'] else 'FAIL'} | "
            f"Backward={'OK' if c['backward_pass'] else 'FAIL'}"
        )
    print("\nDetail Black-Box:")
    for b in summary["blackbox_cases"]:
        print(f"  [{'OK' if b['pass'] else 'FAIL'}] {b['name']}")
