"""Model backends with one interface and a content-addressed disk cache.

Backends
  claude-cli     `claude -p` (Claude Code CLI). Runs on the user's own Claude
                 login, e.g. a Pro subscription, so no API credits are needed.
  anthropic-api  Anthropic Messages API with structured output (needs credentials).

Both return LLMResult(data, usage, model, latency_s, cached, raw). The cache key
is sha256(backend, model, effort, system, user, schema); a cached case is never
re-sent, which makes reruns free and deterministic.
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import tempfile
import time
from dataclasses import dataclass, field
from pathlib import Path

CACHE_DIR = Path(__file__).resolve().parents[1] / ".llm_cache"


@dataclass
class LLMResult:
    data: dict | None
    usage: dict = field(default_factory=dict)
    model: str = ""
    latency_s: float = 0.0
    cached: bool = False
    error: str | None = None
    raw: dict | None = None


def _key(*parts: str) -> str:
    h = hashlib.sha256()
    for p in parts:
        h.update(p.encode("utf-8")); h.update(b"\x00")
    return h.hexdigest()


def _clean_env() -> dict:
    """Drop variables a parent Claude Code session sets, so the child CLI uses
    the user's own login and behaves the same on any machine."""
    return {k: v for k, v in os.environ.items()
            if not (k.startswith("CLAUDE") or k.startswith("ANTHROPIC_BASE_URL"))}


def _extract_json(text: str) -> dict | None:
    text = text.strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[1].rsplit("```", 1)[0]
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        s, e = text.find("{"), text.rfind("}")
        if s >= 0 and e > s:
            try:
                return json.loads(text[s:e + 1])
            except json.JSONDecodeError:
                return None
    return None


class Backend:
    name = "base"
    # Circuit breaker: once a usage/rate limit is reported, stop calling the model for
    # the rest of the run (remaining cases fall back to the baseline and are not cached,
    # so a later rerun only redoes them).
    limit_hit: str | None = None

    def __init__(self, model: str, effort: str | None = None, timeout_s: int = 600, use_cache: bool = True,
                 cache_models: list[str] | None = None):
        self.model, self.effort, self.timeout_s, self.use_cache = model, effort, timeout_s, use_cache
        # Models whose cached answers to the identical prompt are accepted before calling
        # self.model (e.g. keep finished Sonnet answers, send the rest to Haiku).
        self.cache_models = [m for m in (cache_models or []) if m != model]

    def complete(self, system: str, user: str, schema: dict) -> LLMResult:
        sch = json.dumps(schema, sort_keys=True)
        path = CACHE_DIR / f"{_key(self.name, self.model, self.effort or '', system, user, sch)}.json"
        if self.use_cache:
            for m in self.cache_models + [self.model]:
                cp = CACHE_DIR / f"{_key(self.name, m, self.effort or '', system, user, sch)}.json"
                if cp.exists():
                    d = json.loads(cp.read_text())
                    return LLMResult(data=d["data"], usage=d["usage"], model=d["model"], latency_s=d["latency_s"],
                                     cached=True, raw=d.get("raw"))
        if Backend.limit_hit:
            return LLMResult(None, error=f"skipped: {Backend.limit_hit}")
        t = time.time()
        res = self._call(system, user, schema)
        res.latency_s = round(time.time() - t, 2)
        if res.error and any(w in res.error.lower() for w in ("session limit", "usage limit", "rate limit", "hit your")):
            Backend.limit_hit = res.error
        if res.data is not None and self.use_cache:
            CACHE_DIR.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps({"data": res.data, "usage": res.usage, "model": res.model,
                                        "latency_s": res.latency_s, "raw": res.raw}))
        return res

    def _call(self, system: str, user: str, schema: dict) -> LLMResult:  # pragma: no cover
        raise NotImplementedError


def claude_executable() -> str:
    """CLAUDE_CLI env var, then PATH, then the default native install location."""
    for cand in (os.environ.get("CLAUDE_CLI"), shutil.which("claude"),
                 str(Path.home() / ".local" / "bin" / "claude")):
        if cand and Path(cand).exists():
            return cand
    raise FileNotFoundError("Claude Code CLI not found; install it or set CLAUDE_CLI")


class ClaudeCLI(Backend):
    name = "claude-cli"

    def _call(self, system, user, schema):
        cmd = [claude_executable(), "-p", "--output-format", "json", "--model", self.model,
               "--tools", "", "--strict-mcp-config", "--setting-sources", "",
               "--no-session-persistence", "--disable-slash-commands",
               "--system-prompt", system, "--json-schema", json.dumps(schema)]
        if self.effort:
            cmd += ["--effort", self.effort]
        with tempfile.TemporaryDirectory() as cwd:  # empty cwd: no project CLAUDE.md is picked up
            try:
                p = subprocess.run(cmd, input=user, capture_output=True, text=True,
                                   timeout=self.timeout_s, env=_clean_env(), cwd=cwd)
            except subprocess.TimeoutExpired:
                return LLMResult(None, error=f"timeout after {self.timeout_s}s")
        try:
            out = json.loads(p.stdout)
        except json.JSONDecodeError:
            return LLMResult(None, error=f"exit {p.returncode}: {(p.stderr or p.stdout)[:500]}")
        if out.get("is_error") or p.returncode != 0:
            return LLMResult(None, error=str(out.get("result") or out)[:500], raw=out)
        data = out.get("structured_output")
        if not isinstance(data, dict):
            data = _extract_json(out.get("result") or "")
        usage = dict(out.get("usage") or {})
        usage["api_equivalent_cost_usd"] = out.get("total_cost_usd")
        models = list((out.get("modelUsage") or {}).keys())
        return LLMResult(data, usage=usage, model=",".join(models) or self.model,
                         error=None if data else "could not parse JSON from result",
                         raw={k: out.get(k) for k in ("num_turns", "duration_ms", "modelUsage", "session_id")})


class AnthropicAPI(Backend):
    name = "anthropic-api"

    def _call(self, system, user, schema):
        import anthropic
        client = anthropic.Anthropic()
        kwargs = dict(model=self.model, max_tokens=32000,
                      system=[{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}],
                      messages=[{"role": "user", "content": user}],
                      output_config={"format": {"type": "json_schema", "schema": schema},
                                     **({"effort": self.effort} if self.effort else {})})
        try:
            with client.messages.stream(**kwargs) as s:
                msg = s.get_final_message()
        except anthropic.APIStatusError as e:
            return LLMResult(None, error=f"API {e.status_code}: {e.message}")
        except anthropic.APIConnectionError as e:
            return LLMResult(None, error=f"connection: {e}")
        if msg.stop_reason == "refusal":
            return LLMResult(None, error="refusal")
        text = next((b.text for b in msg.content if b.type == "text"), "")
        u = msg.usage
        usage = {"input_tokens": u.input_tokens, "output_tokens": u.output_tokens,
                 "cache_read_input_tokens": getattr(u, "cache_read_input_tokens", 0) or 0,
                 "cache_creation_input_tokens": getattr(u, "cache_creation_input_tokens", 0) or 0}
        return LLMResult(_extract_json(text), usage=usage, model=msg.model)


def make_backend(name: str, model: str, effort: str | None = None, use_cache: bool = True,
                 cache_models: list[str] | None = None) -> Backend:
    cls = {"claude-cli": ClaudeCLI, "anthropic-api": AnthropicAPI}[name]
    return cls(model=model, effort=effort, use_cache=use_cache, cache_models=cache_models)
