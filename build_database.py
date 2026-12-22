#!/usr/bin/env python3
"""Build the CMS DMEPOS "by Referring Provider and Service" CY2014-2024 database.

Scope: the 11 annual official public CSVs of the CMS dataset family
"Medicare Durable Medical Equipment, Devices & Supplies - by Referring Provider
and Service" (data.cms.gov), one physical table per calendar-year edition,
pinned by ``plan.json`` (frozen 2026-11-29 source identities, re-verified
against the live catalog and the live data-api row stats before download).

Faithful-copy rules (same contract as the November 2026 utilization builds):

* every source column stays VARCHAR; identifiers, blanks (CMS suppression),
  and full decimal precision are preserved byte-for-byte;
* blanks are loaded as empty strings (''), never NULL, so suppression markers
  stay distinct from zeros and from NULL;
* row provenance columns ``source_year`` (INTEGER) and ``source_dataset_id``
  (the CMS data-api dataset UUID) are appended to every row;
* one year is processed at a time: download -> hash -> ingest -> gates ->
  gzip archive -> raw CSV deleted. Raw CSVs are NOT retained; the gzip
  archive plus the hash receipts in ``_source_receipts`` and
  ``sources/<table>.json`` are the source evidence.

Per-edition gates (all must pass before the raw file is deleted):
  row count == frozen plan == live data-api stats at build time;
  every frozen API sample row found exactly; full-cell equality between the
  loaded table and an independent second CSV scan (EXCEPT both directions);
  grain uniqueness on (Rfrg_NPI, HCPCS_CD, Suplr_Rentl_Ind); blank-cell
  census compared to the November 2026 evidence when the source bytes are
  unchanged.

Usage:
  python build_database.py --workdir WORK [--year 2014 | --all] [--finalize]
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import glob
import gzip
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

import requests

REPO = Path(__file__).resolve().parent
PLAN_PATH = REPO / "plan.json"
NOV_TARGETS = REPO / "evidence" / "nov29-reconciliation-targets.json"
DB_NAME = "cms-dmepos-referrer-services.duckdb"
FAMILY_VIEW = "referring_provider_and_service"
GRAIN = ("Rfrg_NPI", "HCPCS_CD", "Suplr_Rentl_Ind")
ANCHOR_ROWS = 17_615_201          # destroyed 2026-11-29 release, reconciliation target
ANCHOR_DB_BYTES = 1_074_278_400   # ditto (informational; DuckDB version dependent)
RESERVE_BYTES = 5 * 1024**3
RUN_DIR = Path("/home/inason/datapond-scratch/run-20261221-fable")
MARKER_NAME = "LARGE_JOB_RUNNING"

JOIN_HINTS = {
    "Rfrg_NPI": "referring provider NPI; joins cms-dmepos-referrers.Rfrg_NPI",
    "HCPCS_CD": "HCPCS code; joins cms-dmepos-supplier-services.HCPCS_Cd and fee schedules",
    "source_year": "calendar year of the edition; joins across annual tables",
}

TABLE_LICENSE = ("United States government work (public domain); CMS third-party "
                 "code-description notices apply")


def utcnow() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256_file(path: Path, chunk: int = 1 << 20) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for b in iter(lambda: fh.read(chunk), b""):
            h.update(b)
    return h.hexdigest()


def quote(ident: str) -> str:
    return '"' + ident.replace('"', '""') + '"'


def load_plan() -> dict:
    plan = json.loads(PLAN_PATH.read_text(encoding="utf-8"))
    files = plan["files"]
    assert len(files) == 11, "the frozen plan must hold exactly 11 editions"
    assert sorted(f["year"] for f in files) == list(range(2014, 2025))
    assert len({f["table"] for f in files}) == 11
    assert len({f["api_id"] for f in files}) == 11
    assert sum(f["rows"] for f in files) == ANCHOR_ROWS
    return plan


def disk_report(workdir: Path) -> dict:
    rep = {}
    for label, p in (("workdir", workdir), ("mnt_c", Path("/mnt/c"))):
        try:
            u = shutil.disk_usage(p)
            rep[label] = {"free_gib": round(u.free / 1024**3, 1),
                          "total_gib": round(u.total / 1024**3, 1)}
        except OSError:
            rep[label] = None
    return rep


# ---------------------------------------------------------------------------
# large-slot etiquette

def _mem_available_gib() -> float:
    with open("/proc/meminfo") as fh:
        for line in fh:
            if line.startswith("MemAvailable:"):
                return int(line.split()[1]) / 1024**2
    return 0.0


def _other_large_jobs() -> list[str]:
    """Other large builds: build_database/rows.csv processes not of this lane."""
    try:
        out = subprocess.run(["pgrep", "-af", "build_database|rows\\.csv"],
                             capture_output=True, text=True, timeout=10).stdout
    except OSError:
        return []
    me = str(os.getpid())
    jobs = []
    for line in out.splitlines():
        pid, _, cmd = line.partition(" ")
        if pid in (me, str(os.getppid())):
            continue
        if "dme-history" in cmd:        # this lane's own tree
            continue
        if "pgrep" in cmd or "grep" in cmd:
            continue
        if _is_shared_slot(pid, cmd):   # cooperative shared-slot lane (census-cbp)
            continue
        jobs.append(line.strip())
    return jobs


def _is_shared_slot(pid: str, cmd: str) -> bool:
    """A job that has opted into slot sharing (DATAPOND_SHARE_SLOT=1) is not a
    blocker; the >=4 GiB memory gate still applies to every check."""
    if "DATAPOND_SHARE_SLOT=1" in cmd:
        return True
    try:
        env = Path(f"/proc/{pid}/environ").read_bytes()
    except OSError:
        return False
    return b"DATAPOND_SHARE_SLOT=1" in env


def _foreign_markers(workdir: Path) -> list[str]:
    own = str(workdir)
    found = []
    for m in glob.glob(str(RUN_DIR / "*" / MARKER_NAME)):
        if m.startswith(own) or "dme-history" in m:
            continue
        try:
            if "shared-slot" in Path(m).read_text(errors="replace"):
                continue                 # cooperative shared-slot lane
        except OSError:
            pass
        found.append(m)
    return found


def wait_for_slot(workdir: Path, log, *, max_wait_s: int = 3600, poll_s: int = 120) -> None:
    """Bounded wait: available RAM >= 4 GiB and no other large build running."""
    start = time.time()
    while True:
        mem = _mem_available_gib()
        jobs = _other_large_jobs()
        markers = _foreign_markers(workdir)
        ok = mem >= 4.0 and not jobs
        log(f"slot check: mem_avail={mem:.1f}GiB other_jobs={len(jobs)} "
            f"foreign_markers={len(markers)} -> {'GO' if ok else 'WAIT'}")
        if ok:
            if markers:
                log(f"  note: markers without matching processes treated as stale: {markers}")
            return
        if time.time() - start > max_wait_s:
            raise SystemExit(f"slot not free after {max_wait_s}s: jobs={jobs} mem={mem:.1f}GiB")
        time.sleep(poll_s)


# ---------------------------------------------------------------------------
# per-edition pipeline

def download(item: dict, raw_dir: Path, log, attempts: int = 4) -> tuple[Path, dict]:
    """Bounded retry around transient network failures (fresh download each try;
    partial files are never resumed, and SystemExit gates are never retried)."""
    part = raw_dir / (item["table"] + ".partial")
    for i in range(1, attempts + 1):
        try:
            return _download_once(item, raw_dir, log)
        except (requests.exceptions.RequestException, OSError) as exc:
            part.unlink(missing_ok=True)
            if i == attempts:
                raise
            log(f"download attempt {i}/{attempts} failed ({type(exc).__name__}: {exc}); "
                f"retrying in 60s")
            time.sleep(60)
    raise AssertionError("unreachable")


def _download_once(item: dict, raw_dir: Path, log) -> tuple[Path, dict]:
    target = raw_dir / (item["table"] + ".csv")
    part = raw_dir / (item["table"] + ".partial")
    if part.exists():
        raise SystemExit(f"{part}: retained partial download needs inspection")
    h = hashlib.sha256()
    n = 0
    started = utcnow()
    with requests.get(item["url"], stream=True, timeout=(15, 120),
                      headers={"Accept-Encoding": "identity"}) as r:
        r.raise_for_status()
        with part.open("xb") as fh:
            for block in r.iter_content(1 << 20):
                n += len(block)
                if n > item["bytes"]:
                    raise SystemExit(f"{item['table']}: source larger than the pinned "
                                     f"{item['bytes']} bytes — upstream drift, stopping")
                if shutil.disk_usage(raw_dir).free < RESERVE_BYTES + len(block):
                    raise SystemExit("disk reserve would be breached; stopping")
                fh.write(block)
                h.update(block)
    if n != item["bytes"]:
        raise SystemExit(f"{item['table']}: downloaded {n} bytes != pinned {item['bytes']}")
    part.rename(target)
    receipt = {"url": item["url"], "bytes": n, "sha256": h.hexdigest(),
               "retrieved_utc": started, "completed_utc": utcnow()}
    log(f"downloaded {item['table']}: {n} bytes sha256={receipt['sha256'][:16]}…")
    return target, receipt


def gzip_archive(csv_path: Path, gz_path: Path) -> dict:
    h = hashlib.sha256()
    n = 0
    with open(csv_path, "rb") as src, open(gz_path, "wb") as out:
        gz = gzip.GzipFile(filename="", mode="wb", fileobj=out, mtime=0)
        for block in iter(lambda: src.read(1 << 20), b""):
            gz.write(block)
        gz.close()
    with open(gz_path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
            n += len(block)
    return {"gzip_sha256": h.hexdigest(), "gzip_bytes": n}


def csv_header(path: Path) -> list[str]:
    with open(path, encoding="utf-8-sig", newline="") as fh:
        return next(csv.reader(fh))


def ingest_edition(con, item: dict, csv_path: Path, nov: dict, source_receipt: dict, log) -> dict:
    table = item["table"]
    assert re.fullmatch(r"[a-z0-9_]+", table)
    header = csv_header(csv_path)
    assert len({c.lower() for c in header}) == len(header), "duplicate source column names"
    assert not {"source_year", "source_dataset_id"} & {c.lower() for c in header}

    # live API row count at build time
    stats = requests.get(
        f"https://data.cms.gov/data-api/v1/dataset/{item['api_id']}/data/stats",
        timeout=30).json()
    if stats.get("total_rows") != item["rows"]:
        raise SystemExit(f"{table}: live API total_rows {stats} != frozen plan {item['rows']} "
                         f"— upstream revision; record and re-freeze before building")

    con.execute("BEGIN")
    con.execute(
        f"CREATE TABLE {quote(table)} AS SELECT *, ?::INTEGER AS source_year, "
        f"?::VARCHAR AS source_dataset_id FROM read_csv(?, header=true, all_varchar=true, "
        f"strict_mode=true, ignore_errors=false, force_not_null=?)",
        [item["year"], item["api_id"], str(csv_path), header])
    n = con.execute(f"SELECT count(*) FROM {quote(table)}").fetchone()[0]
    if n != item["rows"]:
        raise SystemExit(f"{table}: loaded {n} rows != plan/API {item['rows']}")

    cols = [r[0] for r in con.execute(f"DESCRIBE {quote(table)}").fetchall()]
    # frozen API sample rows must exist exactly
    for sample in item.get("samples", []):
        shared = [k for k in sample if k in cols]
        assert shared, "API sample has no shared columns"
        where = " AND ".join(f"{quote(k)} IS NOT DISTINCT FROM ?" for k in shared)
        found = con.execute(
            f"SELECT 1 FROM {quote(table)} WHERE {where} LIMIT 1",
            ["" if sample[k] is None else str(sample[k]) for k in shared]).fetchone()
        if not found:
            raise SystemExit(f"{table}: frozen API sample row not found exactly")

    # grain uniqueness
    gcols = ", ".join(quote(c) for c in GRAIN)
    distinct = con.execute(
        f"SELECT count(*) FROM (SELECT DISTINCT {gcols} FROM {quote(table)})").fetchone()[0]
    grain_unique = distinct == n

    # full-cell equality: loaded table (source columns only) vs independent scan
    src_cols = ", ".join(quote(c) for c in header)
    fnn = "[" + ", ".join("'" + c + "'" for c in header) + "]"
    scan = (f"SELECT {src_cols} FROM read_csv('{csv_path}', header=true, all_varchar=true, "
            f"strict_mode=true, ignore_errors=false, "
            f"force_not_null={fnn})")
    d1 = con.execute(f"SELECT count(*) FROM (SELECT {src_cols} FROM {quote(table)} "
                     f"EXCEPT ALL {scan})").fetchone()[0]
    d2 = con.execute(f"SELECT count(*) FROM ({scan} EXCEPT ALL "
                     f"SELECT {src_cols} FROM {quote(table)})").fetchone()[0]
    full_cell_equality = d1 == 0 and d2 == 0
    if not full_cell_equality:
        raise SystemExit(f"{table}: full-cell equality failed ({d1}/{d2} differing rows)")

    # blank census (suppression markers are empty strings, kept distinct from NULL)
    aggs = []
    for c in header:
        aggs.append(f"count(*) FILTER (WHERE {quote(c)} = '')")
        aggs.append(f"count(*) FILTER (WHERE {quote(c)} IS NULL)")
    row = con.execute("SELECT " + ", ".join(aggs) + f" FROM {quote(table)}").fetchone()
    blanks = {c: row[2 * i] for i, c in enumerate(header)}
    nulls = [row[2 * i + 1] for i in range(len(header))]
    assert not any(nulls), f"{table}: NULLs appeared in source columns (must be '')"

    nov_ed = nov.get(item["year"], {})
    source_matches_nov = nov_ed.get("source_sha256") == source_receipt["sha256"]
    blanks_match_nov = None
    if source_matches_nov and isinstance(nov_ed.get("blank_cells"), dict):
        shared = set(blanks) & set(nov_ed["blank_cells"])
        blanks_match_nov = all(blanks[c] == nov_ed["blank_cells"][c] for c in shared)
        if not blanks_match_nov:
            raise SystemExit(f"{table}: blank-cell census deviates from the Nov 2026 "
                             f"evidence although the source bytes are identical")

    con.execute(
        "INSERT INTO _metadata VALUES (?,?,?,?,?,?,current_timestamp)",
        [table, n, f"{item['title']}", len(cols), item["url"], TABLE_LICENSE])
    con.execute(
        "INSERT INTO _source_receipts VALUES (?,?,?,?,?,?,?,?,?)",
        [table, source_receipt["sha256"], source_receipt["bytes"], item["api_id"],
         item["url"], source_receipt["retrieved_utc"],
         source_receipt["gzip_sha256"], source_receipt["gzip_bytes"], False])
    con.execute("COMMIT")
    con.execute("CHECKPOINT")

    evidence = {
        "status": "passed", "table": table, "year": item["year"], "rows": n,
        "source_sha256": source_receipt["sha256"], "source_bytes": source_receipt["bytes"],
        "gzip_sha256": source_receipt["gzip_sha256"], "gzip_bytes": source_receipt["gzip_bytes"],
        "raw_csv_retained": False,
        "api_stats_at_build": stats,
        "rows_match_frozen_plan": True,
        "source_sha256_matches_nov29": source_matches_nov,
        "blank_census_matches_nov29": blanks_match_nov,
        "full_cell_equality": full_cell_equality,
        "unique_grain": list(GRAIN), "grain_unique": grain_unique,
        "blank_cells": blanks,
        "null_cells_in_source_columns": 0,
        "checked_utc": utcnow(),
    }
    if not grain_unique:
        evidence["status"] = "grain-not-unique"
        raise SystemExit(f"{table}: grain {GRAIN} is not unique ({distinct} != {n})")
    log(f"{table}: {n} rows, all gates passed "
        f"(nov29 source match={source_matches_nov})")
    return evidence


def connect_db(db_path: Path, workdir: Path):
    import duckdb
    tmp = workdir / "duckdb-tmp"
    tmp.mkdir(parents=True, exist_ok=True)
    con = duckdb.connect(str(db_path))
    con.execute("SET memory_limit='3GB'")
    con.execute("SET threads=2")
    con.execute(f"SET temp_directory='{tmp}'")
    con.execute("SET preserve_insertion_order=false")
    con.execute("CREATE TABLE IF NOT EXISTS _metadata(table_name VARCHAR PRIMARY KEY, "
                "row_count BIGINT, description VARCHAR, column_count INTEGER, "
                "source_url VARCHAR, license VARCHAR, built_at TIMESTAMP)")
    con.execute("CREATE TABLE IF NOT EXISTS _source_receipts(table_name VARCHAR PRIMARY KEY, "
                "sha256 VARCHAR, bytes BIGINT, api_id VARCHAR, url VARCHAR, "
                "retrieved_utc VARCHAR, gzip_sha256 VARCHAR, gzip_bytes BIGINT, "
                "raw_retained BOOLEAN)")
    return con


def finalize(con, plan: dict, evidence_dir: Path, log) -> dict:
    files = sorted(plan["files"], key=lambda f: f["year"])
    done = {r[0] for r in con.execute("SELECT table_name FROM _source_receipts").fetchall()}
    missing = [f["table"] for f in files if f["table"] not in done]
    if missing:
        raise SystemExit(f"cannot finalize, editions missing: {missing}")

    union = " UNION ALL BY NAME ".join(f"SELECT * FROM {quote(f['table'])}" for f in files)
    con.execute(f"CREATE OR REPLACE VIEW {quote(FAMILY_VIEW)} AS {union}")

    total = con.execute(
        " UNION ALL ".join(f"SELECT count(*) FROM {quote(f['table'])}" for f in files)
    ).fetchall()
    total_rows = sum(r[0] for r in total)
    assert total_rows == sum(f["rows"] for f in files)

    sys.path.insert(0, "/home/inason/datapond-maintenance/datapond-build/src")
    from datapond_build.metadata import build_columns_table, export_dictionary

    n_cols = build_columns_table(con, join_hints=JOIN_HINTS,
                                 tables=[f["table"] for f in files])
    log(f"_columns rebuilt: {n_cols} rows")

    intro = [
        "Source: CMS, \"Medicare Durable Medical Equipment, Devices & Supplies - by "
        "Referring Provider and Service\" annual public-use files, CY2014-2024 "
        "(https://data.cms.gov/provider-summary-by-type-of-service/"
        "medicare-durable-medical-equipment-devices-supplies/"
        "medicare-durable-medical-equipment-devices-supplies-by-referring-provider-and-service).",
        "",
        "Grain: one row per (Rfrg_NPI, HCPCS_CD, Suplr_Rentl_Ind) per calendar-year table — "
        "a referring provider x HCPCS service x rental/non-rental split of Original Medicare "
        "fee-for-service DMEPOS claims. `" + FAMILY_VIEW + "` is a UNION ALL BY NAME view "
        "over the 11 annual tables.",
        "",
        "All source columns are VARCHAR copies of the official CSV values. Blank cells ('') "
        "are CMS values (including primary suppression of small counts and blank descriptors), "
        "kept distinct from zeros; no source column contains NULL. Cast measures explicitly "
        "for arithmetic.",
        "",
        "Units of the measure columns:",
        "- `Tot_Suplrs` — count of distinct rendering DMEPOS suppliers;",
        "- `Tot_Suplr_Benes` — count of distinct Medicare FFS beneficiaries (CMS suppresses "
        "counts of 1-10: blank);",
        "- `Tot_Suplr_Clms` — count of claims; `Tot_Suplr_Srvcs` — count of services/units;",
        "- `Avg_Suplr_Sbmtd_Chrg`, `Avg_Suplr_Mdcr_Alowd_Amt`, `Avg_Suplr_Mdcr_Pymt_Amt`, "
        "`Avg_Suplr_Mdcr_Stdzd_Amt` — average US dollars PER SERVICE (averages, not totals; "
        "the standardized amount removes geographic payment differences).",
        "- `Suplr_Rentl_Ind` — Y/N rental indicator (part of the grain); `RBCS_*` — "
        "Restructured BETOS classification of the HCPCS code.",
        "",
        "Provenance columns appended per row: `source_year` (INTEGER calendar year), "
        "`source_dataset_id` (CMS data-api dataset UUID). Source hashes are in "
        "`_source_receipts` (raw CSVs were not retained; gzip archives are published "
        "under sources/).",
    ]
    dict_path = REPO / "DICTIONARY.md"
    export_dictionary(con, dict_path,
                      title="CMS DMEPOS Referring Provider & Service CY2014-2024 — data dictionary",
                      intro=intro, style="registry",
                      tables=[f["table"] for f in files])

    counts = {f["table"]: con.execute(f"SELECT count(*) FROM {quote(f['table'])}").fetchone()[0]
              for f in files}
    report = {
        "total_rows": total_rows,
        "anchor_rows": ANCHOR_ROWS,
        "matches_anchor": total_rows == ANCHOR_ROWS,
        "per_table_rows": counts,
        "family_view": FAMILY_VIEW,
        "finalized_utc": utcnow(),
    }
    (evidence_dir / "finalize-report.json").write_text(json.dumps(report, indent=1))
    log(f"finalized: total_rows={total_rows} anchor_match={report['matches_anchor']}")
    return report


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--workdir", type=Path, required=True)
    ap.add_argument("--year", type=int)
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--finalize", action="store_true")
    ap.add_argument("--build-receipt-out", type=Path)
    a = ap.parse_args()

    plan = load_plan()
    nov = {}
    if NOV_TARGETS.exists():
        nov = {e["year"]: e for e in
               json.loads(NOV_TARGETS.read_text())["editions"]}

    workdir = a.workdir
    raw_dir = workdir / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)
    sources_dir = REPO / "sources"
    sources_dir.mkdir(exist_ok=True)
    evidence_dir = REPO / "evidence"
    evidence_dir.mkdir(exist_ok=True)
    logf = open(workdir / "build.log", "a")

    def log(msg: str) -> None:
        line = f"[{utcnow()}] {msg}"
        print(line, flush=True)
        logf.write(line + "\n")
        logf.flush()

    db_path = workdir / "data" / DB_NAME
    db_path.parent.mkdir(parents=True, exist_ok=True)
    marker = workdir / MARKER_NAME

    years = []
    if a.all:
        years = [f["year"] for f in sorted(plan["files"], key=lambda f: f["year"])]
    elif a.year:
        years = [a.year]

    con = connect_db(db_path, workdir)
    try:
        for year in years:
            item = next(f for f in plan["files"] if f["year"] == year)
            if con.execute("SELECT 1 FROM _source_receipts WHERE table_name=?",
                           [item["table"]]).fetchone():
                log(f"{item['table']}: already ingested, skipping")
                continue
            log(f"=== {item['table']} === disk {json.dumps(disk_report(workdir))}")
            wait_for_slot(workdir, log)
            marker.write_text(f"dme-history pid={os.getpid()} {utcnow()}\n")
            try:
                csv_path, receipt = download(item, raw_dir, log)
                if nov.get(year):
                    receipt["nov29_source_sha256"] = nov[year]["source_sha256"]
                    receipt["matches_nov29"] = nov[year]["source_sha256"] == receipt["sha256"]
                    log(f"  nov29 pin match: {receipt['matches_nov29']}")
                gz = gzip_archive(csv_path, sources_dir / (item["table"] + ".csv.gz"))
                receipt.update(gz)
                wait_for_slot(workdir, log)
                ev = ingest_edition(con, item, csv_path, nov, receipt, log)
                (sources_dir / (item["table"] + ".json")).write_text(
                    json.dumps(receipt, indent=1))
                (evidence_dir / f"edition-{year}.json").write_text(json.dumps(ev, indent=1))
                csv_path.unlink()   # raw not retained; gzip + hashes are the evidence
                log(f"  raw CSV deleted; gzip retained "
                    f"({gz['gzip_bytes']} bytes). disk {json.dumps(disk_report(workdir))}")
            finally:
                marker.unlink(missing_ok=True)

        if a.finalize:
            wait_for_slot(workdir, log)
            marker.write_text(f"dme-history finalize pid={os.getpid()} {utcnow()}\n")
            try:
                finalize(con, plan, evidence_dir, log)
            finally:
                marker.unlink(missing_ok=True)
            if a.build_receipt_out:
                sys.path.insert(0, "/home/inason/datapond-maintenance/datapond-build/src")
                from datapond_build.publish import detect_build_provenance
                a.build_receipt_out.write_text(
                    json.dumps(detect_build_provenance(), indent=1))
                log(f"build receipt written to {a.build_receipt_out}")
    finally:
        con.close()
        logf.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
