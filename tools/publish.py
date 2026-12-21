#!/usr/bin/env python3
"""Publish the CY2014-2024 referrer/service release (datapond-build 0.1.6).

Order of commits:
  0. ``sources/*.csv.gz`` + per-source JSON receipts + ``plan.json`` (one
     commit; big LFS files first so the release commits build on them);
  1-2. ``publish_release`` — database + DICTIONARY.md + release-manifest.json
     in one commit, then the card pinned to that immutable revision.

After publication the source files are re-verified at the final revision with
``verify_revision`` (exact identity), and the result is written to
``evidence/sources-verification.json``.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, "/home/inason/datapond-maintenance/datapond-build/src")

from huggingface_hub import CommitOperationAdd, HfApi, create_repo  # noqa: E402

import datapond_build.publish as pub  # noqa: E402

DATASET_ID = "cms-dmepos-referrer-services"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", type=Path, required=True)
    ap.add_argument("--build-receipt", type=Path, default=REPO / "evidence/build-receipt.json")
    ap.add_argument("--manifest-out", type=Path, default=REPO / "evidence/release-manifest.json")
    ap.add_argument("--skip-sources", action="store_true",
                    help="sources/* already uploaded in a prior attempt")
    a = ap.parse_args()

    build = json.loads(a.build_receipt.read_text(encoding="utf-8"))
    if not isinstance(build, dict) or not build.get("built_at"):
        raise SystemExit(f"{a.build_receipt}: not a construction receipt with built_at")

    spec = pub.load_card_spec(REPO / "card.yaml")
    assert spec.viewer is False, "the dataset viewer must stay disabled"

    plan = json.loads((REPO / "plan.json").read_text(encoding="utf-8"))
    source_files = []
    for f in sorted(plan["files"], key=lambda x: x["year"]):
        gz = REPO / "sources" / (f["table"] + ".csv.gz")
        rj = REPO / "sources" / (f["table"] + ".json")
        receipt = json.loads(rj.read_text(encoding="utf-8"))
        source_files.append({"gz": gz, "receipt_path": rj, "receipt": receipt, "item": f})
        assert gz.stat().st_size == receipt["gzip_bytes"], gz

    api = HfApi()
    create_repo(spec.repo, repo_type="dataset", exist_ok=True)

    if not a.skip_sources:
        ops = [CommitOperationAdd(path_in_repo="plan.json",
                                  path_or_fileobj=str(REPO / "plan.json"))]
        for s in source_files:
            ops.append(CommitOperationAdd(path_in_repo=f"sources/{s['gz'].name}",
                                          path_or_fileobj=str(s["gz"])))
            ops.append(CommitOperationAdd(path_in_repo=f"sources/{s['receipt_path'].name}",
                                          path_or_fileobj=str(s["receipt_path"])))
        print(f"uploading {len(ops)} source objects ...")
        c0 = api.create_commit(repo_id=spec.repo, repo_type="dataset", operations=ops,
                               commit_message="source archives + receipts (CY2014-2024)")
        print(f"  sources commit: {c0.oid}")

    sources_manifest = {
        "dataset_family": ("Medicare Durable Medical Equipment, Devices & Supplies - "
                           "by Referring Provider and Service"),
        "catalog": json.loads((REPO / "evidence/catalog-identity-check.json").read_text()),
        "raw_csvs_retained": False,
        "note": ("Raw CSVs were hashed, fully validated cell-for-cell against the loaded "
                 "tables, gzipped to sources/<table>.csv.gz and then deleted; the SHA-256 "
                 "of every raw CSV and of every gzip is in sources/<table>.json and in the "
                 "in-database _source_receipts table."),
        "files": [{"table": s["item"]["table"], "year": s["item"]["year"],
                   "url": s["item"]["url"], "api_id": s["item"]["api_id"],
                   "csv_sha256": s["receipt"]["sha256"], "csv_bytes": s["receipt"]["bytes"],
                   "gzip_sha256": s["receipt"]["gzip_sha256"],
                   "gzip_bytes": s["receipt"]["gzip_bytes"],
                   "retrieved_utc": s["receipt"]["retrieved_utc"],
                   "path_in_repo": f"sources/{s['gz'].name}"}
                  for s in source_files],
    }
    coverage = {"data_date_range": "CY2014..CY2024 (11 annual editions)",
                "last_rebuilt": build["built_at"][:10]}

    result = pub.publish_release(
        a.db, spec,
        dictionary_path=REPO / "DICTIONARY.md",
        dataset_id=DATASET_ID,
        sources=sources_manifest,
        coverage=coverage,
        build=build,
        changelog_path=None,
        manifest_out=a.manifest_out,
    )
    schema = result.manifest["schema"]
    assert schema["tables"] == 11, f"substantive tables must be 11, got {schema['tables']}"
    assert schema["total_rows"] == 17_615_201, schema["total_rows"]
    assert not any(t.startswith("_") for t in schema["table_rows"])
    assert result.manifest["build"]["built_at"] == build["built_at"]

    # exact-identity verification of the source files at the final revision
    expected = {}
    for s in source_files:
        expected[f"sources/{s['gz'].name}"] = (s["receipt"]["gzip_sha256"],
                                               s["receipt"]["gzip_bytes"], s["gz"])
        b = s["receipt_path"].read_bytes()
        expected[f"sources/{s['receipt_path'].name}"] = (
            pub.hashlib.sha256(b).hexdigest(), len(b), b)
    pb = (REPO / "plan.json").read_bytes()
    expected["plan.json"] = (pub.hashlib.sha256(pb).hexdigest(), len(pb), pb)
    methods = pub.verify_revision(api, spec.repo, result.revision, expected)
    (REPO / "evidence/sources-verification.json").write_text(json.dumps(
        {"revision": result.revision, "methods": methods}, indent=1))

    print(f"RELEASE revision={result.revision} data_revision={result.data_revision}")
    print(f"tables={schema['tables']} total_rows={schema['total_rows']}")
    print(f"sources verified at final revision: {len(methods)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
