"""Unit tests for the referrer/service history builder (no network, no big IO)."""

import gzip
import hashlib
import json
import sys
from pathlib import Path

import duckdb
import pytest

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

import build_database as b  # noqa: E402


def test_plan_integrity():
    plan = b.load_plan()
    files = plan["files"]
    assert len(files) == 11
    assert sorted(f["year"] for f in files) == list(range(2014, 2025))
    assert sum(f["rows"] for f in files) == 17_615_201 == b.ANCHOR_ROWS
    assert len({f["url"] for f in files}) == 11
    assert all(f["url"].startswith("https://data.cms.gov/") for f in files)
    assert all(f["table"] == f"referring_provider_and_service_{f['year']}" for f in files)


def test_nov_targets_align_with_plan():
    tgt = json.loads((REPO / "evidence/nov29-reconciliation-targets.json").read_text())
    plan = {f["year"]: f for f in b.load_plan()["files"]}
    assert len(tgt["editions"]) == 11
    for e in tgt["editions"]:
        assert plan[e["year"]]["rows"] == e["rows"]
        assert e["unique_grain"] == list(b.GRAIN)
        assert e["status"] == "passed"
    assert tgt["destroyed_release"]["rows"] == b.ANCHOR_ROWS
    assert tgt["destroyed_release"]["database_bytes"] == b.ANCHOR_DB_BYTES


def test_quote():
    assert b.quote("a") == '"a"'
    assert b.quote('x"y') == '"x""y"'


def test_gzip_archive_deterministic(tmp_path):
    src = tmp_path / "x.csv"
    src.write_bytes(b"a,b\n1,2\n")
    g1 = b.gzip_archive(src, tmp_path / "x1.gz")
    g2 = b.gzip_archive(src, tmp_path / "x2.gz")
    assert g1["gzip_sha256"] == g2["gzip_sha256"]
    assert gzip.decompress((tmp_path / "x1.gz").read_bytes()) == src.read_bytes()
    assert hashlib.sha256((tmp_path / "x1.gz").read_bytes()).hexdigest() == g1["gzip_sha256"]


def test_csv_header_strips_bom(tmp_path):
    p = tmp_path / "h.csv"
    p.write_bytes(b"\xef\xbb\xbfA,B\n1,2\n")
    assert b.csv_header(p) == ["A", "B"]


def test_ingest_gates_on_tiny_fixture(tmp_path, monkeypatch):
    """End-to-end ingest of a 3-row fixture through the real gate logic."""
    csv_path = tmp_path / "referring_provider_and_service_2099.csv"
    csv_path.write_text(
        "Rfrg_NPI,HCPCS_CD,Suplr_Rentl_Ind,Tot_Suplr_Benes\n"
        "1,A1,N,\n1,A1,Y,12\n2,B2,N,0\n", encoding="utf-8")
    item = {"table": "referring_provider_and_service_2099", "year": 2099,
            "api_id": "test-id", "rows": 3, "url": "https://example.invalid/x.csv",
            "title": "fixture", "samples": [
                {"Rfrg_NPI": "1", "HCPCS_CD": "A1", "Suplr_Rentl_Ind": "Y",
                 "Tot_Suplr_Benes": "12"}]}

    class FakeResp:
        def json(self):
            return {"found_rows": 3, "total_rows": 3}

    monkeypatch.setattr(b.requests, "get", lambda *a, **k: FakeResp())
    con = duckdb.connect()
    con.execute("CREATE TABLE _metadata(table_name VARCHAR PRIMARY KEY, row_count BIGINT,"
                " description VARCHAR, column_count INTEGER, source_url VARCHAR,"
                " license VARCHAR, built_at TIMESTAMP)")
    con.execute("CREATE TABLE _source_receipts(table_name VARCHAR PRIMARY KEY, sha256 VARCHAR,"
                " bytes BIGINT, api_id VARCHAR, url VARCHAR, retrieved_utc VARCHAR,"
                " gzip_sha256 VARCHAR, gzip_bytes BIGINT, raw_retained BOOLEAN)")
    receipt = {"sha256": "x", "bytes": csv_path.stat().st_size,
               "retrieved_utc": "t", "gzip_sha256": "y", "gzip_bytes": 1}
    ev = b.ingest_edition(con, item, csv_path, {}, receipt, lambda m: None)
    assert ev["rows"] == 3
    assert ev["full_cell_equality"] is True
    assert ev["grain_unique"] is True
    # suppression blank preserved as '', not NULL and not zero
    v = con.execute("SELECT Tot_Suplr_Benes FROM referring_provider_and_service_2099 "
                    "WHERE Suplr_Rentl_Ind='N' AND Rfrg_NPI='1'").fetchone()[0]
    assert v == ""
    assert ev["blank_cells"]["Tot_Suplr_Benes"] == 1


def test_ingest_rejects_duplicate_grain(tmp_path, monkeypatch):
    csv_path = tmp_path / "referring_provider_and_service_2098.csv"
    csv_path.write_text("Rfrg_NPI,HCPCS_CD,Suplr_Rentl_Ind\n1,A1,N\n1,A1,N\n", encoding="utf-8")
    item = {"table": "referring_provider_and_service_2098", "year": 2098,
            "api_id": "t", "rows": 2, "url": "u", "title": "f", "samples": []}

    class FakeResp:
        def json(self):
            return {"total_rows": 2}

    monkeypatch.setattr(b.requests, "get", lambda *a, **k: FakeResp())
    con = duckdb.connect()
    con.execute("CREATE TABLE _metadata(table_name VARCHAR, row_count BIGINT, description"
                " VARCHAR, column_count INTEGER, source_url VARCHAR, license VARCHAR,"
                " built_at TIMESTAMP)")
    con.execute("CREATE TABLE _source_receipts(table_name VARCHAR, sha256 VARCHAR, bytes BIGINT,"
                " api_id VARCHAR, url VARCHAR, retrieved_utc VARCHAR, gzip_sha256 VARCHAR,"
                " gzip_bytes BIGINT, raw_retained BOOLEAN)")
    receipt = {"sha256": "x", "bytes": 1, "retrieved_utc": "t",
               "gzip_sha256": "y", "gzip_bytes": 1}
    with pytest.raises(SystemExit, match="not unique"):
        b.ingest_edition(con, item, csv_path, {}, receipt, lambda m: None)
