#!/usr/bin/env python3
"""Strictly probe TVBox source endpoints; HTTP 200 alone is not a pass."""
from __future__ import annotations

import json
import re
import ssl
import sys
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

VERSION = "v2.1.0"
ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "sources.yaml"
OUT = ROOT / "dist" / "probe.json"
TIMEOUT = 12
UA = "TVboxorg-TVbox-probe/2.1 (+https://github.com/xukuih-tech/TVbox12345)"


def load_sources(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8")
    items: list[dict] = []
    cur: dict | None = None
    for line in text.splitlines():
        if line.startswith("  - id:"):
            if cur:
                items.append(cur)
            cur = {"id": line.split(":", 1)[1].strip().strip('"'), "enabled": True}
            continue
        if cur is None or not line.startswith("    "):
            continue
        m = re.match(r"\s+(\w+):\s*(.*)$", line)
        if not m:
            continue
        key, val = m.group(1), m.group(2).strip()
        if val.startswith('"') and val.endswith('"'):
            val = val[1:-1].replace('\\"', '"')
        cur[key] = val.lower() == "true" if key == "enabled" else val
    if cur:
        items.append(cur)
    return items


def inspect_config(body: bytes, content_type: str) -> tuple[str, str]:
    sample = body[:2_000_000].decode("utf-8-sig", errors="replace").strip()
    if not sample:
        return "invalid", "empty response"
    try:
        data = json.loads(sample)
    except (json.JSONDecodeError, UnicodeDecodeError):
        if sample.startswith(("http://", "https://")):
            return "uncertain", "plain URL list, not a verified TVBox config"
        return "invalid", "response is not valid JSON"
    if not isinstance(data, dict):
        return "invalid", "JSON root must be an object"
    sites = data.get("sites")
    if not isinstance(sites, list) or not sites:
        # Other recognized keys can occur in partial/legacy configs, but are
        # not enough to certify the source as a complete searchable API.
        if any(k in data for k in ("lives", "parses", "spider", "wallpaper")):
            return "uncertain", "recognized TVBox fields, but no non-empty sites array"
        return "invalid", "JSON has no non-empty sites array"
    good_sites = 0
    for site in sites:
        if not isinstance(site, dict):
            continue
        name = site.get("name") or site.get("key")
        api = site.get("api")
        if isinstance(name, str) and name.strip() and isinstance(api, str) and api.strip():
            good_sites += 1
    if good_sites == 0:
        return "invalid", "sites array has no entries with name/key and api"
    return "valid", f"{good_sites}/{len(sites)} site entries have name/key and api"


def probe_one(url: str) -> dict:
    t0 = time.time()
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json,text/plain,*/*"})
        with urllib.request.urlopen(req, timeout=TIMEOUT, context=ssl.create_default_context()) as resp:
            raw = resp.read(2_000_000)
            ms = int((time.time() - t0) * 1000)
            code = int(getattr(resp, "status", None) or resp.getcode())
            state, detail = inspect_config(raw, resp.headers.get("Content-Type", ""))
            return {
                "ok": 200 <= code < 300 and state == "valid",
                "state": state if 200 <= code < 300 else "invalid",
                "status": code, "ms": ms, "kind": "tvbox_config" if state == "valid" else state,
                "detail": detail, "error": "",
            }
    except Exception as exc:
        return {
            "ok": False, "state": "invalid", "status": 0,
            "ms": int((time.time() - t0) * 1000), "kind": "error",
            "detail": "", "error": f"{type(exc).__name__}: {exc}"[:200],
        }


def main() -> int:
    sources = [s for s in load_sources(SOURCES) if s.get("enabled", True)]
    results = []
    for i, src in enumerate(sources, 1):
        print(f"[{i}/{len(sources)}] {src.get('name')} ...", flush=True)
        result = probe_one(src["url"])
        results.append({
            "id": src["id"], "name": src.get("name", ""),
            "group": src.get("group", ""), "url": src["url"],
            "desc": src.get("desc", ""), **result,
        })
        print(f"  -> {result['state']} status={result['status']} {result['ms']}ms {result['detail'] or result['error']}", flush=True)

    payload = {
        "version": VERSION,
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "homepage": "https://www.tvbox.org/",
        "repo": "https://github.com/TVboxorg/TVbox",
        "count": len(results),
        "up": sum(1 for x in results if x["ok"]),
        "uncertain": sum(1 for x in results if x["state"] == "uncertain"),
        "items": results,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {OUT} valid={payload['up']}/{payload['count']} uncertain={payload['uncertain']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
