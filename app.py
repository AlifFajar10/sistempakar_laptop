"""Aplikasi web Flask Sistem Pakar Troubleshooting Laptop (Forward & Backward Chaining)."""

from __future__ import annotations

import json
from pathlib import Path

from flask import Flask, render_template, request

from engine import run_backward, run_forward

app = Flask(__name__)
DATA_PATH = Path(__file__).resolve().parent / "data" / "rules.json"


def load_kb() -> dict:
    """Muat basis pengetahuan bersama (gejala, tujuan, rule) dari rules.json."""
    with DATA_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


@app.route("/", methods=["GET", "POST"])
def index():
    kb = load_kb()
    symptoms = kb.get("symptoms", [])
    goals = kb.get("goals", [])
    rules = kb.get("rules", [])
    metadata = kb.get("metadata", {})

    symptom_map = {s["id"]: s["label"] for s in symptoms}
    goal_map = {g["id"]: g for g in goals}

    method = request.form.get("method", "forward") if request.method == "POST" else "forward"
    if method not in ("forward", "backward"):
        method = "forward"

    selected_facts = request.form.getlist("facts") if request.method == "POST" else []
    default_goal = goals[0]["id"] if goals else ""
    selected_goal = request.form.get("goal", default_goal) if request.method == "POST" else default_goal
    if selected_goal not in goal_map and default_goal:
        selected_goal = default_goal

    output = None
    if request.method == "POST":
        facts_set = {f for f in selected_facts if f in symptom_map}
        if method == "forward":
            res = run_forward(facts_set, rules)
            output = {
                "method": "forward",
                "conclusions": [
                    goal_map.get(c, {"id": c, "label": c, "recommendation": ""})
                    for c in res["conclusions"]
                ],
                "steps": res["steps"],
            }
        else:
            res = run_backward(selected_goal, facts_set, rules)
            missing_items = [
                {"id": m, "label": symptom_map.get(m, m)} for m in res["missing"]
            ]
            output = {
                "method": "backward",
                "goal": goal_map.get(
                    selected_goal,
                    {"id": selected_goal, "label": selected_goal, "recommendation": ""},
                ),
                "proved": res["proved"],
                "missing": missing_items,
                "trace": res["trace"],
            }

    return render_template(
        "index.html",
        symptoms=symptoms,
        symptom_map=symptom_map,
        goals=goals,
        method=method,
        selected_facts=selected_facts,
        selected_goal=selected_goal,
        metadata=metadata,
        output=output,
    )


if __name__ == "__main__":
    app.run(debug=True)
