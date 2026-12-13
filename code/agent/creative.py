"""Creative inspection, step 1 (no model): frames and contact sheets.

For each distinct video we sample frames every second for the first 10 s,
every 2 s after that, plus the midpoint of every reported engagement segment,
and tile them into labelled contact sheets (timestamp burned into each tile).
A vision model then describes one sheet per call (step 2, describe.py), which
keeps the number of model calls to roughly one per video.

Timestamps are seconds from the start of the original file, the same origin
as video_segment_metrics.
"""
from __future__ import annotations

import subprocess
from pathlib import Path

import imageio_ffmpeg
from PIL import Image, ImageDraw

from .data import Dataset

CACHE = Path(__file__).resolve().parents[1] / ".creative_cache"
TILE_W, COLS, MAX_TILES = 360, 4, 16


def _duration(ff: str, path: Path) -> float:
    import re
    p = subprocess.run([ff, "-i", str(path)], capture_output=True, text=True)
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", p.stderr)
    return int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3]) if m else 0.0


def sample_times(duration: float, segment_bounds_ms: list[tuple[int, int]]) -> list[float]:
    ts = {float(t) for t in range(0, min(10, int(duration)) + 1)}
    ts |= {float(t) for t in range(12, int(duration), 2)}
    ts |= {round((a + b) / 2000, 2) for a, b in segment_bounds_ms}
    ts = sorted(t for t in ts if t < duration - 0.05)
    return ts


def extract(ds: Dataset, media_path: str) -> dict:
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    src = ds.root / media_path
    slug = Path(media_path).stem
    out = CACHE / "frames" / slug
    out.mkdir(parents=True, exist_ok=True)
    dur = _duration(ff, src)
    ad_ids = [a for a, ad in ds.ads.items() if ad["media_path"] == media_path]
    bounds = sorted({(s["segment_start_ms"], s["segment_end_ms"])
                     for a in ad_ids for d in ds.deliveries_by_ad.get(a, [])
                     for s in ds.segments_by_delivery.get(d, [])})
    frames = []
    for t in sample_times(dur, bounds):
        f = out / f"t{int(round(t * 1000)):06d}.jpg"
        if not f.exists():
            subprocess.run([ff, "-loglevel", "error", "-ss", f"{t:.3f}", "-i", str(src), "-frames:v", "1",
                            "-vf", f"scale={TILE_W}:-2", "-y", str(f)], check=True)
        if f.exists():
            frames.append((t, f))
    sheets = []
    for i in range(0, len(frames), MAX_TILES):
        chunk = frames[i:i + MAX_TILES]
        imgs = [Image.open(f).convert("RGB") for _, f in chunk]
        h = max(im.height for im in imgs)
        rows = (len(imgs) + COLS - 1) // COLS
        sheet = Image.new("RGB", (COLS * TILE_W, rows * (h + 22)), "white")
        draw = ImageDraw.Draw(sheet)
        for k, ((t, _), im) in enumerate(zip(chunk, imgs)):
            x, y = (k % COLS) * TILE_W, (k // COLS) * (h + 22)
            sheet.paste(im, (x, y + 22))
            draw.rectangle([x, y, x + TILE_W, y + 21], fill="black")
            draw.text((x + 6, y + 4), f"{int(t // 60):02d}:{t % 60:05.2f}", fill="white")
        p = CACHE / "sheets" / f"{slug}_{i // MAX_TILES:02d}.jpg"
        p.parent.mkdir(parents=True, exist_ok=True)
        sheet.save(p, quality=85)
        sheets.append(str(p))
    return {"media_path": media_path, "duration_s": round(dur, 2), "ad_ids": ad_ids,
            "segment_bounds_ms": bounds, "frame_times_s": [t for t, _ in frames], "sheets": sheets}


def extract_all(ds: Dataset) -> list[dict]:
    vids = sorted({a["media_path"] for a in ds.ads.values() if a["media_path"].endswith(".mp4")})
    return [extract(ds, v) for v in vids]
