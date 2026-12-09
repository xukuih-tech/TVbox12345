#!/usr/bin/env python3
"""Validate explicitly authorized direct media URLs and build TVBox outputs."""
from __future__ import annotations

import ipaddress
import json
import socket
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "direct" / "sources.json"
DIST = ROOT / "dist"
TIMEOUT = 12
UA = "xiaoxiaohuang-TVBox/2.0"

def public_http_url(value: str) -> bool:
    try:
        u = urllib.parse.urlsplit(value)
        if u.scheme not in ("http", "https") or not u.hostname:
            return False
        if u.username or u.password:
            return False
        host = u.hostname.rstrip(".").lower()
        if host == "localhost" or host.endswith(".localhost") or host.endswith(".local"):
            return False
        try:
            addresses = [ipaddress.ip_address(host)]
        except ValueError:
            addresses = [ipaddress.ip_address(x[4][0]) for x in socket.getaddrinfo(host, None)]
        return bool(addresses) and all(a.is_global for a in addresses)
    except Exception:
        return False

def fetch_sample(url: str) -> tuple[int, str, bytes, int]:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": UA, "Accept": "*/*", "Range": "bytes=0-65535"},
        method="GET",
    )
    started = time.monotonic()
    with urllib.request.urlopen(req, timeout=TIMEOUT) as response:
        body = response.read(65536)
        elapsed = int((time.monotonic() - started) * 1000)
        return response.status, response.headers.get("Content-Type", ""), body, elapsed

def detect_kind(url: str, content_type: str, body: bytes) -> str:
    path = urllib.parse.urlsplit(url).path.lower()
    ct = content_type.lower()
    sample = body.lstrip()
    if path.endswith(".m3u8") or b"#EXTM3U" in sample[:2048]:
        return "m3u8" if b"#EXTM3U" in sample[:8192] else "invalid-m3u8"
    if path.endswith(".mpd") or "dash+xml" in ct or b"<MPD" in sample[:4096]:
        return "mpd" if b"<MPD" in sample[:8192] else "invalid-mpd"
    if path.endswith(".mp4") or "video/mp4" in ct or b"ftyp" in sample[:64]:
        return "mp4" if (b"ftyp" in sample[:64] or "video/mp4" in ct) else "suspect-mp4"
    if path.endswith((".ts", ".m4v", ".mov", ".mkv")) or ct.startswith("video/"):
        return "video-file"
    return "unknown"

def main() -> int:
    try:
        registry = json.loads(INPUT.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"Cannot read {INPUT}: {exc}", file=sys.stderr)
        return 1

    rows = []
    for item in registry.get("streams", []):
        if item.get("authorized") is not True:
            continue
        url = str(item.get("url", "")).strip()
        row = {
            "id": str(item.get("id", "")),
            "name": str(item.get("name", "")).strip() or url,
            "category": str(item.get("category", "video")).strip(),
            "url": url,
            "kind": str(item.get("kind", "auto")).lower(),
            "ok": False,
            "status": 0,
            "ms": 0,
            "content_type": "",
            "checked_at": datetime.now(timezone.utc).isoformat(),
            "error": "",
        }
        if not public_http_url(url):
            row["error"] = "URL invalid, non-public, or not HTTP(S)"
            rows.append(row)
            continue
        try:
            status, ctype, body, elapsed = fetch_sample(url)
            detected = detect_kind(url, ctype, body)
            row.update({
                "status": status,
                "ms": elapsed,
                "content_type": ctype,
                "kind": detected,
                "ok": 200 <= status < 300 and detected in ("m3u8", "mpd", "mp4", "video-file"),
            })
            if not row["ok"]:
                row["error"] = "Response received, but media format could not be confirmed"
        except Exception as exc:
            row["error"] = f"{type(exc).__name__}: {exc}"[:240]
        rows.append(row)
        print(f"{'UP' if row['ok'] else 'DOWN'} {row['name']} [{row['kind']}]")

    live = [x for x in rows if x["ok"] and x["kind"] == "m3u8" and x["category"] == "live"]
    media = [x for x in rows if x["ok"] and x["kind"] in ("m3u8", "mpd", "mp4", "video-file")]
    DIST.mkdir(parents=True, exist_ok=True)

    # TVBox live list: one channel per line, compatible with common TVBox live parsers.
    live_lines = ["#EXTM3U"]
    for x in live:
        live_lines.append(f"#EXTINF:-1,{x['name']}")
        live_lines.append(x["url"])
    (DIST / "direct-live.m3u").write_text("\n".join(live_lines) + "\n", encoding="utf-8")

    raw_base = "https://raw.githubusercontent.com/xukuih-tech/TVbox12345/main/dist"
    tvbox = {
        "name": "小小黄自建播放源",
        "version": "2.0",
        "lives": [{
            "name": "自建直播",
            "type": 0,
            "url": raw_base + "/direct-live.m3u",
            "ua": UA,
        }] if live else [],
        "parses": [],
        "sites": [],
        "note": "仅输出已明确标记授权且检测通过的直接播放地址；VOD 目录 API 后续单独接入。",
    }
    (DIST / "direct-tvbox.json").write_text(
        json.dumps(tvbox, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    report = {
        "name": "xiaoxiaohuang direct streams",
        "version": "2.0",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "summary": {
            "total_authorized_entries": len(rows),
            "working": sum(1 for x in rows if x["ok"]),
            "live": len(live),
            "media": len(media),
        },
        "items": rows,
    }
    (DIST / "direct-health.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (DIST / "direct-media.json").write_text(
        json.dumps({"version": "2.0", "items": media}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Built outputs: {len(live)} live streams, {len(media)} playable media URLs")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
