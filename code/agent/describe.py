"""Creative inspection, step 2: a vision model describes each video's contact
sheets and each still image once; results are cached in creative_notes.json.

Runs through the Claude Code CLI with only the Read tool, confined to the
sheet/media folder, so the model can open the images and nothing else.
Descriptions are factual (scene, verbatim on-screen text, product visibility,
people, CTA) and keyed by timestamp, so the planner can cite "00:03–00:04".

    python3 -m agent.describe            (from code/)  # describe all, skip cached
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

from .creative import CACHE, extract_all
from .data import load
from .llm import _clean_env, claude_executable

NOTES = CACHE / "creative_notes.json"

VIDEO_SCHEMA = {"type": "object", "properties": {
    "timeline": {"type": "array", "items": {"type": "object", "properties": {
        "start": {"type": "string", "description": "mm:ss.ss from the sheet label"},
        "end": {"type": "string"}, "scene": {"type": "string"},
        "on_screen_text": {"type": "string", "description": "verbatim, '' if none"},
        "product_visible": {"type": "boolean"}, "people": {"type": "string"}},
        "required": ["start", "end", "scene", "on_screen_text", "product_visible", "people"]}},
    "opening_0_3s": {"type": "string"},
    "product_first_visible": {"type": ["string", "null"]},
    "offer_or_cta_text": {"type": "array", "items": {"type": "string"}},
    "notable_elements": {"type": "array", "items": {"type": "string"}}},
    "required": ["timeline", "opening_0_3s", "product_first_visible", "offer_or_cta_text", "notable_elements"]}

IMAGE_SCHEMA = {"type": "object", "properties": {"images": {"type": "array", "items": {"type": "object", "properties": {
    "file": {"type": "string"}, "subject": {"type": "string"}, "setting": {"type": "string"},
    "on_image_text": {"type": "string"}, "product_visible": {"type": "boolean"}, "people": {"type": "string"},
    "composition": {"type": "string"}, "offer_or_cta_text": {"type": "array", "items": {"type": "string"}}},
    "required": ["file", "subject", "setting", "on_image_text", "product_visible", "people", "composition",
                 "offer_or_cta_text"]}}}, "required": ["images"]}

SYSTEM = ("You describe advertising creatives factually for a media-buying analyst. Report only what is visible. "
          "Copy on-screen text verbatim. Never guess audio, brand intent or performance.")


def _cli(prompt: str, schema: dict, add_dir: Path, model: str) -> tuple[dict | None, dict]:
    cmd = [claude_executable(), "-p", "--output-format", "json", "--model", model,
           "--tools", "Read", "--allowedTools", "Read", "--add-dir", str(add_dir),
           "--strict-mcp-config", "--setting-sources", "", "--no-session-persistence",
           "--disable-slash-commands", "--system-prompt", SYSTEM, "--json-schema", json.dumps(schema)]
    with tempfile.TemporaryDirectory() as cwd:
        p = subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=600, env=_clean_env(), cwd=cwd)
    try:
        out = json.loads(p.stdout)
    except json.JSONDecodeError:
        return None, {"error": (p.stderr or p.stdout)[:300]}
    usage = dict(out.get("usage") or {}); usage["api_equivalent_cost_usd"] = out.get("total_cost_usd")
    usage["num_turns"] = out.get("num_turns")
    data = out.get("structured_output")
    return (data if isinstance(data, dict) and not out.get("is_error") else None), usage


def describe_all(model: str = "sonnet", limit: int | None = None) -> dict:
    ds = load()
    notes = json.loads(NOTES.read_text()) if NOTES.exists() else {"videos": {}, "images": {}, "usage": []}
    todo_v = [v for v in extract_all(ds) if v["media_path"] not in notes["videos"]]
    for v in todo_v[:limit]:
        sheets = "\n".join(v["sheets"])
        prompt = (f"Read each contact sheet image below in order. Each tile is labelled with its timestamp "
                  f"(mm:ss.ss from the start of the video; duration {v['duration_s']} s). Build a timeline of "
                  f"distinct shots with start/end timestamps taken from the labels.\n{sheets}")
        data, usage = _cli(prompt, VIDEO_SCHEMA, CACHE / "sheets", model)
        notes["usage"].append({"item": v["media_path"], **usage})
        if data:
            notes["videos"][v["media_path"]] = {**data, "duration_s": v["duration_s"], "ad_ids": v["ad_ids"],
                                                "sheets": [Path(s).name for s in v["sheets"]]}
        print(("ok  " if data else "FAIL"), v["media_path"], usage.get("api_equivalent_cost_usd"), flush=True)
        NOTES.write_text(json.dumps(notes, indent=1, ensure_ascii=False))

    # A carousel ad stores several newline-separated image paths in one media_path.
    imgs = sorted({m.strip() for a in ds.ads.values() for m in a["media_path"].split("\n")
                   if m.strip().endswith(".jpg")})
    missing = [m for m in imgs if not (ds.root / m).exists()]
    notes["missing_media"] = missing
    todo_i = [m for m in imgs if m not in notes["images"] and m not in missing]
    for i in range(0, len(todo_i[: (limit or len(todo_i))]), 4):
        batch = todo_i[i:i + 4]
        prompt = "Read and describe each image file:\n" + "\n".join(str(ds.root / m) for m in batch)
        data, usage = _cli(prompt, IMAGE_SCHEMA, ds.root / "media", model)
        notes["usage"].append({"item": batch, **usage})
        got = {Path(x["file"]).name: x for x in (data or {}).get("images", [])}
        for m in batch:
            if Path(m).name in got:
                notes["images"][m] = got[Path(m).name]
        print(("ok  " if data else "FAIL"), batch, usage.get("api_equivalent_cost_usd"), flush=True)
        NOTES.write_text(json.dumps(notes, indent=1, ensure_ascii=False))
    return notes


if __name__ == "__main__":
    lim = int(sys.argv[1]) if len(sys.argv) > 1 else None
    describe_all(limit=lim)
