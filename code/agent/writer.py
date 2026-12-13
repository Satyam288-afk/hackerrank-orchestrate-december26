"""Serialize plans to the exact output.csv contract (UTF-8, LF, compact JSON)."""
from __future__ import annotations

import csv
import json
from pathlib import Path

HEADER = ["case_id", "allocations_json", "unallocated_budget_usd", "decision_metrics_json",
          "creative_recommendations_json", "comparisons_json", "evidence_refs_json", "rationale"]

_COLS = {"allocations_json": "allocations", "decision_metrics_json": "decision_metrics",
         "creative_recommendations_json": "creative_recommendations", "comparisons_json": "comparisons",
         "evidence_refs_json": "evidence_refs"}


def _j(v) -> str:
    return json.dumps(v, ensure_ascii=False, separators=(",", ":"))


def row(case_id: str, plan: dict) -> dict:
    r = {"case_id": case_id, "unallocated_budget_usd": plan["unallocated_budget_usd"],
         "rationale": " ".join(plan["rationale"].split())}
    for col, key in _COLS.items():
        r[col] = _j(plan.get(key) or [])
    return r


def write(path: Path | str, rows: list[dict]) -> None:
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=HEADER, lineterminator="\n", quoting=csv.QUOTE_MINIMAL)
        w.writeheader()
        for r in rows:
            w.writerow(r)
