"""Load the kickoff dataset once into plain in-memory indexes.

All tables are small (< 5k rows), so we read everything up front and index by
the join keys the problem statement defines: case_id -> scopes -> deliveries ->
reports. Nothing here interprets the data; that is evidence.py's job.
"""
from __future__ import annotations

import csv
import re
import sqlite3
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DATASET = REPO_ROOT / "dataset"


def _rows(db: Path, table: str) -> list[dict]:
    con = sqlite3.connect(db)
    con.row_factory = sqlite3.Row
    try:
        return [dict(r) for r in con.execute(f"SELECT * FROM {table}")]
    finally:
        con.close()


def _num(v):
    if v is None or v == "":
        return None
    try:
        f = float(v)
    except ValueError:
        return v
    return int(f) if f.is_integer() else f


@dataclass
class Dataset:
    root: Path
    requests: dict[str, dict] = field(default_factory=dict)          # scored + sample, keyed by case_id
    scored_ids: list[str] = field(default_factory=list)
    sample_ids: list[str] = field(default_factory=list)
    briefs: dict[str, dict] = field(default_factory=dict)            # campaign_id -> {path, text}
    scopes: dict[str, dict] = field(default_factory=dict)
    scopes_by_case: dict[str, list[str]] = field(default_factory=lambda: defaultdict(list))
    deliveries: dict[str, dict] = field(default_factory=dict)
    deliveries_by_scope: dict[str, list[str]] = field(default_factory=lambda: defaultdict(list))
    deliveries_by_ad: dict[str, list[str]] = field(default_factory=lambda: defaultdict(list))
    outcomes_by_delivery: dict[str, list[dict]] = field(default_factory=lambda: defaultdict(list))
    secondary_by_delivery: dict[str, list[dict]] = field(default_factory=lambda: defaultdict(list))
    ab_by_delivery: dict[str, list[dict]] = field(default_factory=lambda: defaultdict(list))
    ab_by_comparison: dict[str, list[dict]] = field(default_factory=lambda: defaultdict(list))
    segments_by_delivery: dict[str, list[dict]] = field(default_factory=lambda: defaultdict(list))
    limits_by_scope: dict[str, list[dict]] = field(default_factory=lambda: defaultdict(list))
    ads: dict[str, dict] = field(default_factory=dict)
    ads_by_campaign: dict[str, list[str]] = field(default_factory=lambda: defaultdict(list))
    sample_outputs: dict[str, dict] = field(default_factory=dict)


def load(root: Path | str = DEFAULT_DATASET) -> Dataset:
    root = Path(root)
    ds = Dataset(root=root)

    for fname, bucket in (("marketing_requests.csv", ds.scored_ids),
                          ("sample_marketing_requests.csv", ds.sample_ids)):
        with open(root / fname, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                for k in ("budget_usd", "outcome_value_usd", "incentive_cost_usd", "secondary_limit_pct"):
                    r[k] = _num(r.get(k))
                ds.requests[r["case_id"]] = r
                bucket.append(r["case_id"])

    sample_out = root / "sample_output.csv"
    if sample_out.exists():
        with open(sample_out, newline="", encoding="utf-8") as f:
            ds.sample_outputs = {r["case_id"]: r for r in csv.DictReader(f)}

    for p in sorted((root / "campaign_briefs").glob("*.md")):
        text = p.read_text(encoding="utf-8")
        m = re.search(r"campaign_\d+", text)
        if m:
            ds.briefs[m.group(0)] = {"path": str(p.relative_to(root)), "text": text}

    for s in _rows(root / "case_scopes.sqlite", "case_scopes"):
        ds.scopes[s["scope_id"]] = s
        if s["case_id"]:
            ds.scopes_by_case[s["case_id"]].append(s["scope_id"])

    for d in _rows(root / "delivery_report.sqlite", "delivery_report"):
        ds.deliveries[d["delivery_id"]] = d
        ds.deliveries_by_scope[d["scope_id"]].append(d["delivery_id"])
        ds.deliveries_by_ad[d["ad_id"]].append(d["delivery_id"])

    for o in _rows(root / "outcome_reports.sqlite", "outcome_reports"):
        ds.outcomes_by_delivery[o["delivery_id"]].append(o)
    for s in _rows(root / "secondary_reports.sqlite", "secondary_reports"):
        ds.secondary_by_delivery[s["delivery_id"]].append(s)
    for a in _rows(root / "ab_tests.sqlite", "ab_tests"):
        ds.ab_by_delivery[a["delivery_id"]].append(a)
        ds.ab_by_comparison[a["comparison_id"]].append(a)
    for v in _rows(root / "video_segment_metrics.sqlite", "video_segment_metrics"):
        ds.segments_by_delivery[v["delivery_id"]].append(v)
    for l in _rows(root / "ad_limits.sqlite", "ad_limits"):
        ds.limits_by_scope[l["scope_id"]].append(l)
    for ad in _rows(root / "ads.sqlite", "ads"):
        ds.ads[ad["ad_id"]] = ad
        ds.ads_by_campaign[ad["campaign_id"]].append(ad["ad_id"])

    return ds
