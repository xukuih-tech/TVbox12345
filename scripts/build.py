#!/usr/bin/env python3
"""Build TVBox subscription and status reports from strict probe results."""
from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

VERSION = "v2.5.0"
ROOT = Path(__file__).resolve().parents[1]
PROBE = ROOT / "dist" / "probe.json"
DIST = ROOT / "dist"


def main() -> int:
    if not PROBE.is_file():
        print("missing dist/probe.json — run scripts/probe.py first", file=sys.stderr)
        return 1
    data = json.loads(PROBE.read_text(encoding="utf-8"))
    items = data.get("items") or []
    # Only strict, structurally valid TVBox configs enter the subscription.
    valid = [x for x in items if x.get("ok") and x.get("state") == "valid"]
    pref = [x for x in valid if x.get("group") == "pref"]
    back = [x for x in valid if x.get("group") != "pref"]
    ordered = sorted(pref, key=lambda x: x.get("ms", 10**9)) + sorted(back, key=lambda x: x.get("ms", 10**9))
    generated = data.get("generated_at") or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    list_payload = {
        "name": "TVbox12345 自动检测接口",
        "version": VERSION,
        "generated_at": generated,
        "summary": {
            "total": len(items), "valid": len(valid),
            "uncertain": sum(1 for x in items if x.get("state") == "uncertain"),
            "invalid": len(items) - len(valid) - sum(1 for x in items if x.get("state") == "uncertain"),
        },
        "items": items,
    }
    (DIST / "list.json").write_text(json.dumps(list_payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    tvbox_payload = {
        "urls": [{"url": x["url"], "name": x.get("name") or x["url"]} for x in ordered],
        "version": VERSION,
        "generated_at": generated,
        "note": "仅收录检测时 HTTP 正常且包含有效 sites 配置的接口；不代表每条影视播放线路均可播放。",
    }
    (DIST / "tvbox.json").write_text(json.dumps(tvbox_payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# TVBox 接口探测状态", "",
        f"- 版本：**{VERSION}**",
        f"- 生成时间（UTC）：`{generated}`",
        f"- 严格通过：**{len(valid)} / {len(items)}**",
        f"- 格式待确认：**{list_payload['summary']['uncertain']}**", "",
        "| 检测 | 分组 | 名称 | 耗时 | 结果说明 |",
        "| --- | --- | --- | ---: | --- |",
    ]
    for x in items:
        state = "通过" if x.get("state") == "valid" and x.get("ok") else ("待确认" if x.get("state") == "uncertain" else "未通过")
        detail = (x.get("detail") or x.get("error") or "").replace("|", "/")
        name = (x.get("name") or "").replace("|", "/")
        lines.append(f"| {state} | {x.get('group','')} | {name} | {x.get('ms',0)}ms | {detail[:90]} |")
    lines += ["", "> 通过仅表示探测时接口可访问且配置结构符合基本 TVBox sites 格式，不保证具体影片、解析线路或播放源可用。", ""]
    (DIST / "status.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"built v{VERSION}: strict valid={len(valid)}/{len(items)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
