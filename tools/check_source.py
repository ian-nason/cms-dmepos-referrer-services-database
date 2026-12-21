#!/usr/bin/env python3
"""Annual source check (run by hand; there is deliberately no scheduler).

CMS publishes one new calendar-year edition of this family per year (the CY
detail typically appears ~18 months after year end) and occasionally revises
old editions in place. This check:

1. downloads https://data.cms.gov/data.json and lists every dataset titled
   "Medicare Durable Medical Equipment, Devices & Supplies - by Referring
   Provider and Service : <vintage>" with its modified date and CSV URL;
2. compares that list against the frozen plan.json (new years, changed URLs);
3. compares each pinned dataset's live data-api row stats to the frozen rows.

Any difference is a finding to act on (extend the plan for a new year, or
re-freeze a revised edition), never an automatic rebuild.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import requests

REPO = Path(__file__).resolve().parents[1]
PREFIX = ("Medicare Durable Medical Equipment, Devices & Supplies - "
          "by Referring Provider and Service : ")


def main() -> int:
    plan = json.loads((REPO / "plan.json").read_text(encoding="utf-8"))
    pinned = {f["url"]: f for f in plan["files"]}
    cat = requests.get("https://data.cms.gov/data.json", timeout=120).json()
    live = {}
    for ds in cat["dataset"]:
        if ds.get("title", "").startswith(PREFIX):
            for dist in ds.get("distribution", []):
                if dist.get("mediaType") == "text/csv" and dist.get("downloadURL"):
                    live[dist["downloadURL"]] = {"title": ds["title"],
                                                 "modified": ds.get("modified")}
    findings = []
    for url, meta in sorted(live.items()):
        if url not in pinned:
            findings.append(f"NEW/CHANGED distribution: {meta['title']} "
                            f"(modified {meta['modified']}) {url}")
    for url, f in pinned.items():
        if url not in live:
            findings.append(f"PINNED URL GONE from catalog: {f['table']} {url}")
        stats = requests.get("https://data.cms.gov/data-api/v1/dataset/"
                             f"{f['api_id']}/data/stats", timeout=30).json()
        if stats.get("total_rows") != f["rows"]:
            findings.append(f"ROW DRIFT {f['table']}: live {stats} != frozen {f['rows']}")
    if findings:
        print("FINDINGS:")
        for x in findings:
            print(" -", x)
        return 1
    print(f"OK: all {len(pinned)} pinned editions current; no new editions in the catalog.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
