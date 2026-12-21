# cms-dmepos-referrer-services-database

Builder for the [`Nason/cms-dmepos-referrer-services-database`](https://huggingface.co/datasets/Nason/cms-dmepos-referrer-services-database)
DuckDB release: the CMS dataset family **"Medicare Durable Medical Equipment,
Devices & Supplies - by Referring Provider and Service"**, all 11 annual
public-use editions CY2014-2024 (17,615,201 rows).

## What it builds

- One physical VARCHAR table per calendar-year edition
  (`referring_provider_and_service_2014` ... `_2024`), exact cell-for-cell
  copies of the official CSVs, plus `source_year` / `source_dataset_id` row
  provenance and the `referring_provider_and_service` UNION ALL BY NAME view.
- Grain, verified unique per edition: (`Rfrg_NPI`, `HCPCS_CD`,
  `Suplr_Rentl_Ind`). Blanks ('' - including CMS suppression of beneficiary
  counts 1-10) are preserved distinct from zeros; no source column holds NULL.
- Technical tables: `_metadata`, `_columns`, `_source_receipts` (SHA-256,
  bytes, dataset UUID, gzip pin and raw-retention flag per source).

## Source identity

`plan.json` freezes the 11 official CSV URLs, data-api dataset UUIDs, byte
sizes, row counts and API sample rows (captured 2026-11-29, re-verified
2026-12-20 against the live `data.cms.gov/data.json` catalog and live data-api
row stats; see `evidence/catalog-identity-check.json` and
`evidence/api-stats-check.json`).

## Build

```bash
python build_database.py --workdir /path/to/work --all --finalize \
    --build-receipt-out evidence/build-receipt.json
```

One edition at a time: download (streamed, size-pinned, 5 GiB disk reserve) ->
SHA-256 -> strict ingest -> gates (frozen row count == live API stats, frozen
API sample rows found exactly, full-cell equality against an independent
second CSV scan, grain uniqueness, blank census) -> gzip archive under
`sources/` -> raw CSV deleted. Raw CSVs are **not retained**; the gzip
archives plus hash receipts are the source evidence. DuckDB runs with
`memory_limit=3GB, threads=2` and an owned temp directory.

## Publish

```bash
python tools/publish.py --db /path/to/work/data/cms-dmepos-referrer-services.duckdb
```

Uploads `sources/*.csv.gz` + receipts + `plan.json`, then publishes the
database + `DICTIONARY.md` + `release-manifest.json` and the pinned card via
datapond-build 0.1.6 `publish_release` (exact-identity verification; the card
keeps `viewer: false`; manifest counts substantive tables only).

## Annual source check (no scheduler)

CMS adds one calendar-year edition per year (the CY detail file typically
appears about 18 months after year end, with the catalog refresh that also
revises prior editions) and occasionally revises old editions in place:

```bash
python tools/check_source.py
```

compares the live catalog (titles, modified dates, CSV URLs) and live per-year
data-api row counts against `plan.json` and reports any new edition or drift
as findings. Extending coverage means freezing the new edition into
`plan.json` and rebuilding; nothing runs automatically.

## Rights

CMS public use files are United States government works (public domain,
https://www.usa.gov/government-works); no CMS endorsement is implied.
HCPCS/RBCS descriptions may embed third-party code-set notices and are
retained verbatim.
