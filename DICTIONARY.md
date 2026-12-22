# CMS DMEPOS Referring Provider & Service CY2014-2024 — data dictionary

Source: CMS, "Medicare Durable Medical Equipment, Devices & Supplies - by Referring Provider and Service" annual public-use files, CY2014-2024 (https://data.cms.gov/provider-summary-by-type-of-service/medicare-durable-medical-equipment-devices-supplies/medicare-durable-medical-equipment-devices-supplies-by-referring-provider-and-service).

Grain: one row per (Rfrg_NPI, HCPCS_CD, Suplr_Rentl_Ind) per calendar-year table — a referring provider x HCPCS service x rental/non-rental split of Original Medicare fee-for-service DMEPOS claims. `referring_provider_and_service` is a UNION ALL BY NAME view over the 11 annual tables.

All source columns are VARCHAR copies of the official CSV values. Blank cells ('') are CMS values (including primary suppression of small counts and blank descriptors), kept distinct from zeros; no source column contains NULL. Cast measures explicitly for arithmetic.

Units of the measure columns:
- `Tot_Suplrs` — count of distinct rendering DMEPOS suppliers;
- `Tot_Suplr_Benes` — count of distinct Medicare FFS beneficiaries (CMS suppresses counts of 1-10: blank);
- `Tot_Suplr_Clms` — count of claims; `Tot_Suplr_Srvcs` — count of services/units;
- `Avg_Suplr_Sbmtd_Chrg`, `Avg_Suplr_Mdcr_Alowd_Amt`, `Avg_Suplr_Mdcr_Pymt_Amt`, `Avg_Suplr_Mdcr_Stdzd_Amt` — average US dollars PER SERVICE (averages, not totals; the standardized amount removes geographic payment differences).
- `Suplr_Rentl_Ind` — Y/N rental indicator (part of the grain); `RBCS_*` — Restructured BETOS classification of the HCPCS code.

Provenance columns appended per row: `source_year` (INTEGER calendar year), `source_dataset_id` (CMS data-api dataset UUID). Source hashes are in `_source_receipts` (raw CSVs were not retained; gzip archives are published under sources/).

## referring_provider_and_service_2014

Medicare Durable Medical Equipment, Devices & Supplies - by Referring Provider and Service : 2014-03-26

Rows: 1,790,489

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Rfrg_NPI | VARCHAR | 0.0% | 1003000126 | referring provider NPI; joins cms-dmepos-referrers.Rfrg_NPI |
| Rfrg_Prvdr_Last_Name_Org | VARCHAR | 0.0% | Aagaard |  |
| Rfrg_Prvdr_First_Name | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_MI | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Crdntls | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Ent_Cd | VARCHAR | 0.0% | I |  |
| Rfrg_Prvdr_St1 | VARCHAR | 0.0% | # 104 Munoz Marin Ave. |  |
| Rfrg_Prvdr_St2 | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_City | VARCHAR | 0.0% | /Waldport |  |
| Rfrg_Prvdr_State_Abrvtn | VARCHAR | 0.0% | AA |  |
| Rfrg_Prvdr_State_FIPS | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Zip5 | VARCHAR | 0.0% | 00601 |  |
| Rfrg_Prvdr_RUCA_Cat | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_RUCA | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_RUCA_Desc | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Cntry | VARCHAR | 0.0% | CA |  |
| Rfrg_Prvdr_Spclty_Cd | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Spclty_Desc | VARCHAR | 0.0% | Addiction Medicine |  |
| Rfrg_Prvdr_Spclty_Srce | VARCHAR | 0.0% | Claim-Specialty |  |
| RBCS_Lvl | VARCHAR | 0.0% | Drugs Administered Through DME |  |
| RBCS_Id | VARCHAR | 0.0% | DA000N |  |
| RBCS_Desc | VARCHAR | 0.0% | DME-Drugs Administered Through DME |  |
| HCPCS_CD | VARCHAR | 0.0% | A4216 | HCPCS code; joins cms-dmepos-supplier-services.HCPCS_Cd and fee schedules |
| HCPCS_Desc | VARCHAR | 0.0% | Above knee, molded socket, open end, sach foot, endoskeletal system, single a... |  |
| Suplr_Rentl_Ind | VARCHAR | 0.0% | N |  |
| Tot_Suplrs | VARCHAR | 0.0% | 1 |  |
| Tot_Suplr_Benes | VARCHAR | 0.0% |  |  |
| Tot_Suplr_Clms | VARCHAR | 0.0% | 100 |  |
| Tot_Suplr_Srvcs | VARCHAR | 0.0% | 100 |  |
| Avg_Suplr_Sbmtd_Chrg | VARCHAR | 0.0% | 0.01 |  |
| Avg_Suplr_Mdcr_Alowd_Amt | VARCHAR | 0.0% | 0.01 |  |
| Avg_Suplr_Mdcr_Pymt_Amt | VARCHAR | 0.0% | 0 |  |
| Avg_Suplr_Mdcr_Stdzd_Amt | VARCHAR | 0.0% | 0 |  |
| source_year | INTEGER | 0.0% | 2014 | calendar year of the edition; joins across annual tables |
| source_dataset_id | VARCHAR | 0.0% | b834498f-158e-4152-9d63-13c946118033 |  |

## referring_provider_and_service_2015

Medicare Durable Medical Equipment, Devices & Supplies - by Referring Provider and Service : 2015-03-26

Rows: 1,763,952

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Rfrg_NPI | VARCHAR | 0.0% | 1003000126 | referring provider NPI; joins cms-dmepos-referrers.Rfrg_NPI |
| Rfrg_Prvdr_Last_Name_Org | VARCHAR | 0.0% | Aagaard |  |
| Rfrg_Prvdr_First_Name | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_MI | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Crdntls | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Ent_Cd | VARCHAR | 0.0% | I |  |
| Rfrg_Prvdr_St1 | VARCHAR | 0.0% | # 104 Munoz Marin Ave. |  |
| Rfrg_Prvdr_St2 | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_City | VARCHAR | 0.0% | /Waldport |  |
| Rfrg_Prvdr_State_Abrvtn | VARCHAR | 0.0% | AA |  |
| Rfrg_Prvdr_State_FIPS | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Zip5 | VARCHAR | 0.0% | 00000 |  |
| Rfrg_Prvdr_RUCA_Cat | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_RUCA | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_RUCA_Desc | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Cntry | VARCHAR | 0.0% | AE |  |
| Rfrg_Prvdr_Spclty_Cd | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Spclty_Desc | VARCHAR | 0.0% | Acupuncturist |  |
| Rfrg_Prvdr_Spclty_Srce | VARCHAR | 0.0% | Claim-Specialty |  |
| RBCS_Lvl | VARCHAR | 0.0% | Drugs Administered Through DME |  |
| RBCS_Id | VARCHAR | 0.0% | DA000N |  |
| RBCS_Desc | VARCHAR | 0.0% | DME-Drugs Administered Through DME |  |
| HCPCS_CD | VARCHAR | 0.0% | A4216 | HCPCS code; joins cms-dmepos-supplier-services.HCPCS_Cd and fee schedules |
| HCPCS_Desc | VARCHAR | 0.0% | Above knee, molded socket, open end, sach foot, endoskeletal system, single a... |  |
| Suplr_Rentl_Ind | VARCHAR | 0.0% | N |  |
| Tot_Suplrs | VARCHAR | 0.0% | 1 |  |
| Tot_Suplr_Benes | VARCHAR | 0.0% |  |  |
| Tot_Suplr_Clms | VARCHAR | 0.0% | 100 |  |
| Tot_Suplr_Srvcs | VARCHAR | 0.0% | 100 |  |
| Avg_Suplr_Sbmtd_Chrg | VARCHAR | 0.0% | 0.004 |  |
| Avg_Suplr_Mdcr_Alowd_Amt | VARCHAR | 0.0% | 0.004 |  |
| Avg_Suplr_Mdcr_Pymt_Amt | VARCHAR | 0.0% | 0 |  |
| Avg_Suplr_Mdcr_Stdzd_Amt | VARCHAR | 0.0% | 0 |  |
| source_year | INTEGER | 0.0% | 2015 | calendar year of the edition; joins across annual tables |
| source_dataset_id | VARCHAR | 0.0% | af043480-65c0-436c-bd1b-3e45300a34a7 |  |

## referring_provider_and_service_2016

Medicare Durable Medical Equipment, Devices & Supplies - by Referring Provider and Service : 2016-03-26

Rows: 1,735,818

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Rfrg_NPI | VARCHAR | 0.0% | 1003000126 | referring provider NPI; joins cms-dmepos-referrers.Rfrg_NPI |
| Rfrg_Prvdr_Last_Name_Org | VARCHAR | 0.0% | Aabida |  |
| Rfrg_Prvdr_First_Name | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_MI | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Crdntls | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Ent_Cd | VARCHAR | 0.0% | I |  |
| Rfrg_Prvdr_St1 | VARCHAR | 0.0% | # 6 Eureka Circle |  |
| Rfrg_Prvdr_St2 | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_City | VARCHAR | 0.0% | 29 Palms |  |
| Rfrg_Prvdr_State_Abrvtn | VARCHAR | 0.0% | AA |  |
| Rfrg_Prvdr_State_FIPS | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Zip5 | VARCHAR | 0.0% | 00602 |  |
| Rfrg_Prvdr_RUCA_Cat | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_RUCA | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_RUCA_Desc | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Cntry | VARCHAR | 0.0% | CA |  |
| Rfrg_Prvdr_Spclty_Cd | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Spclty_Desc | VARCHAR | 0.0% | Acupuncturist |  |
| Rfrg_Prvdr_Spclty_Srce | VARCHAR | 0.0% | Claim-Specialty |  |
| RBCS_Lvl | VARCHAR | 0.0% | Drugs Administered Through DME |  |
| RBCS_Id | VARCHAR | 0.0% | DA000N |  |
| RBCS_Desc | VARCHAR | 0.0% | DME-Drugs Administered Through DME |  |
| HCPCS_CD | VARCHAR | 0.0% | A4216 | HCPCS code; joins cms-dmepos-supplier-services.HCPCS_Cd and fee schedules |
| HCPCS_Desc | VARCHAR | 0.0% | Above knee, molded socket, open end, sach foot, endoskeletal system, single a... |  |
| Suplr_Rentl_Ind | VARCHAR | 0.0% | N |  |
| Tot_Suplrs | VARCHAR | 0.0% | 1 |  |
| Tot_Suplr_Benes | VARCHAR | 0.0% |  |  |
| Tot_Suplr_Clms | VARCHAR | 0.0% | 100 |  |
| Tot_Suplr_Srvcs | VARCHAR | 0.0% | 100 |  |
| Avg_Suplr_Sbmtd_Chrg | VARCHAR | 0.0% | 0.00944 |  |
| Avg_Suplr_Mdcr_Alowd_Amt | VARCHAR | 0.0% | 0.007 |  |
| Avg_Suplr_Mdcr_Pymt_Amt | VARCHAR | 0.0% | 0 |  |
| Avg_Suplr_Mdcr_Stdzd_Amt | VARCHAR | 0.0% | 0 |  |
| source_year | INTEGER | 0.0% | 2016 | calendar year of the edition; joins across annual tables |
| source_dataset_id | VARCHAR | 0.0% | 862a02e8-e97b-41d0-a5d3-8f314db03d62 |  |

## referring_provider_and_service_2017

Medicare Durable Medical Equipment, Devices & Supplies - by Referring Provider and Service : 2017-03-26

Rows: 1,644,505

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Rfrg_NPI | VARCHAR | 0.0% | 1003000126 | referring provider NPI; joins cms-dmepos-referrers.Rfrg_NPI |
| Rfrg_Prvdr_Last_Name_Org | VARCHAR | 0.0% | Aabida |  |
| Rfrg_Prvdr_First_Name | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_MI | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Crdntls | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Ent_Cd | VARCHAR | 0.0% | I |  |
| Rfrg_Prvdr_St1 | VARCHAR | 0.0% | # 5323 |  |
| Rfrg_Prvdr_St2 | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_City | VARCHAR | 0.0% | Abbeville |  |
| Rfrg_Prvdr_State_Abrvtn | VARCHAR | 0.0% | AA |  |
| Rfrg_Prvdr_State_FIPS | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Zip5 | VARCHAR | 0.0% | 00000 |  |
| Rfrg_Prvdr_RUCA_Cat | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_RUCA | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_RUCA_Desc | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Cntry | VARCHAR | 0.0% | AE |  |
| Rfrg_Prvdr_Spclty_Cd | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Spclty_Desc | VARCHAR | 0.0% | Acupuncturist |  |
| Rfrg_Prvdr_Spclty_Srce | VARCHAR | 0.0% | Claim-Specialty |  |
| RBCS_Lvl | VARCHAR | 0.0% | Drugs Administered Through DME |  |
| RBCS_Id | VARCHAR | 0.0% | DA000N |  |
| RBCS_Desc | VARCHAR | 0.0% | DME-Drugs Administered Through DME |  |
| HCPCS_CD | VARCHAR | 0.0% | A4216 | HCPCS code; joins cms-dmepos-supplier-services.HCPCS_Cd and fee schedules |
| HCPCS_Desc | VARCHAR | 0.0% | Above knee, molded socket, open end, sach foot, endoskeletal system, single a... |  |
| Suplr_Rentl_Ind | VARCHAR | 0.0% | N |  |
| Tot_Suplrs | VARCHAR | 0.0% | 1 |  |
| Tot_Suplr_Benes | VARCHAR | 0.0% |  |  |
| Tot_Suplr_Clms | VARCHAR | 0.0% | 100 |  |
| Tot_Suplr_Srvcs | VARCHAR | 0.0% | 100 |  |
| Avg_Suplr_Sbmtd_Chrg | VARCHAR | 0.0% | 0.0014285714 |  |
| Avg_Suplr_Mdcr_Alowd_Amt | VARCHAR | 0.0% | 0.0014285714 |  |
| Avg_Suplr_Mdcr_Pymt_Amt | VARCHAR | 0.0% | 0 |  |
| Avg_Suplr_Mdcr_Stdzd_Amt | VARCHAR | 0.0% | 0 |  |
| source_year | INTEGER | 0.0% | 2017 | calendar year of the edition; joins across annual tables |
| source_dataset_id | VARCHAR | 0.0% | f3d2da82-4383-4c9a-b559-fb94c7d8ddfc |  |

## referring_provider_and_service_2018

Medicare Durable Medical Equipment, Devices & Supplies - by Referring Provider and Service : 2018-03-26

Rows: 1,656,180

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Rfrg_NPI | VARCHAR | 0.0% | 1003000126 | referring provider NPI; joins cms-dmepos-referrers.Rfrg_NPI |
| Rfrg_Prvdr_Last_Name_Org | VARCHAR | 0.0% | Aabida |  |
| Rfrg_Prvdr_First_Name | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_MI | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Crdntls | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Ent_Cd | VARCHAR | 0.0% | I |  |
| Rfrg_Prvdr_St1 | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_St2 | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_City | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_State_Abrvtn | VARCHAR | 0.0% | AA |  |
| Rfrg_Prvdr_State_FIPS | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Zip5 | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_RUCA_Cat | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_RUCA | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_RUCA_Desc | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Cntry | VARCHAR | 0.0% | AE |  |
| Rfrg_Prvdr_Spclty_Cd | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Spclty_Desc | VARCHAR | 0.0% | Acupuncturist |  |
| Rfrg_Prvdr_Spclty_Srce | VARCHAR | 0.0% | Claim-Specialty |  |
| RBCS_Lvl | VARCHAR | 0.0% | Drugs Administered Through DME |  |
| RBCS_Id | VARCHAR | 0.0% | DA000N |  |
| RBCS_Desc | VARCHAR | 0.0% | DME-Drugs Administered Through DME |  |
| HCPCS_CD | VARCHAR | 0.0% | A4216 | HCPCS code; joins cms-dmepos-supplier-services.HCPCS_Cd and fee schedules |
| HCPCS_Desc | VARCHAR | 0.0% | Above knee, molded socket, open end, sach foot, endoskeletal system, single a... |  |
| Suplr_Rentl_Ind | VARCHAR | 0.0% | N |  |
| Tot_Suplrs | VARCHAR | 0.0% | 1 |  |
| Tot_Suplr_Benes | VARCHAR | 0.0% |  |  |
| Tot_Suplr_Clms | VARCHAR | 0.0% | 100 |  |
| Tot_Suplr_Srvcs | VARCHAR | 0.0% | 100 |  |
| Avg_Suplr_Sbmtd_Chrg | VARCHAR | 0.0% | 0.01 |  |
| Avg_Suplr_Mdcr_Alowd_Amt | VARCHAR | 0.0% | 0.01 |  |
| Avg_Suplr_Mdcr_Pymt_Amt | VARCHAR | 0.0% | 0 |  |
| Avg_Suplr_Mdcr_Stdzd_Amt | VARCHAR | 0.0% | 0 |  |
| source_year | INTEGER | 0.0% | 2018 | calendar year of the edition; joins across annual tables |
| source_dataset_id | VARCHAR | 0.0% | 55290cc6-c6e9-41e3-9896-dc8c4a35daf7 |  |

## referring_provider_and_service_2019

Medicare Durable Medical Equipment, Devices & Supplies - by Referring Provider and Service : 2019-03-26

Rows: 1,656,449

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Rfrg_NPI | VARCHAR | 0.0% | 1003000126 | referring provider NPI; joins cms-dmepos-referrers.Rfrg_NPI |
| Rfrg_Prvdr_Last_Name_Org | VARCHAR | 0.0% | Aaberg |  |
| Rfrg_Prvdr_First_Name | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_MI | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Crdntls | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Ent_Cd | VARCHAR | 0.0% | I |  |
| Rfrg_Prvdr_St1 | VARCHAR | 0.0% | # 5323 |  |
| Rfrg_Prvdr_St2 | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_City | VARCHAR | 0.0% | Abbeville |  |
| Rfrg_Prvdr_State_Abrvtn | VARCHAR | 0.0% | AA |  |
| Rfrg_Prvdr_State_FIPS | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Zip5 | VARCHAR | 0.0% | 00000 |  |
| Rfrg_Prvdr_RUCA_Cat | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_RUCA | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_RUCA_Desc | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Cntry | VARCHAR | 0.0% | AA |  |
| Rfrg_Prvdr_Spclty_Cd | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Spclty_Desc | VARCHAR | 0.0% | Acupuncturist |  |
| Rfrg_Prvdr_Spclty_Srce | VARCHAR | 0.0% | Claim-Specialty |  |
| RBCS_Lvl | VARCHAR | 0.0% | Drugs Administered Through DME |  |
| RBCS_Id | VARCHAR | 0.0% | DA000N |  |
| RBCS_Desc | VARCHAR | 0.0% | DME-Drugs Administered Through DME |  |
| HCPCS_CD | VARCHAR | 0.0% | A4216 | HCPCS code; joins cms-dmepos-supplier-services.HCPCS_Cd and fee schedules |
| HCPCS_Desc | VARCHAR | 0.0% | Above knee, molded socket, open end, sach foot, endoskeletal system, single a... |  |
| Suplr_Rentl_Ind | VARCHAR | 0.0% | N |  |
| Tot_Suplrs | VARCHAR | 0.0% | 1 |  |
| Tot_Suplr_Benes | VARCHAR | 0.0% |  |  |
| Tot_Suplr_Clms | VARCHAR | 0.0% | 100 |  |
| Tot_Suplr_Srvcs | VARCHAR | 0.0% | 100 |  |
| Avg_Suplr_Sbmtd_Chrg | VARCHAR | 0.0% | 0.01 |  |
| Avg_Suplr_Mdcr_Alowd_Amt | VARCHAR | 0.0% | 0.01 |  |
| Avg_Suplr_Mdcr_Pymt_Amt | VARCHAR | 0.0% | 0 |  |
| Avg_Suplr_Mdcr_Stdzd_Amt | VARCHAR | 0.0% | 0 |  |
| source_year | INTEGER | 0.0% | 2019 | calendar year of the edition; joins across annual tables |
| source_dataset_id | VARCHAR | 0.0% | eb0019f6-791d-4065-ae4e-4761d2f6c9f2 |  |

## referring_provider_and_service_2020

Medicare Durable Medical Equipment, Devices & Supplies - by Referring Provider and Service : 2020-03-26

Rows: 1,607,435

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Rfrg_NPI | VARCHAR | 0.0% | 1003000126 | referring provider NPI; joins cms-dmepos-referrers.Rfrg_NPI |
| Rfrg_Prvdr_Last_Name_Org | VARCHAR | 0.0% | Aabida |  |
| Rfrg_Prvdr_First_Name | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_MI | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Crdntls | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Ent_Cd | VARCHAR | 0.0% | I |  |
| Rfrg_Prvdr_St1 | VARCHAR | 0.0% | # 5323 |  |
| Rfrg_Prvdr_St2 | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_City | VARCHAR | 0.0% | 3 Fl |  |
| Rfrg_Prvdr_State_Abrvtn | VARCHAR | 0.0% | AA |  |
| Rfrg_Prvdr_State_FIPS | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Zip5 | VARCHAR | 0.0% | 00000 |  |
| Rfrg_Prvdr_RUCA_Cat | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_RUCA | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_RUCA_Desc | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Cntry | VARCHAR | 0.0% | AA |  |
| Rfrg_Prvdr_Spclty_Cd | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Spclty_Desc | VARCHAR | 0.0% | Acupuncturist |  |
| Rfrg_Prvdr_Spclty_Srce | VARCHAR | 0.0% | Claim-Specialty |  |
| RBCS_Lvl | VARCHAR | 0.0% | Drugs Administered Through DME |  |
| RBCS_Id | VARCHAR | 0.0% | DA000N |  |
| RBCS_Desc | VARCHAR | 0.0% | DME-Drugs Administered Through DME |  |
| HCPCS_CD | VARCHAR | 0.0% | A4216 | HCPCS code; joins cms-dmepos-supplier-services.HCPCS_Cd and fee schedules |
| HCPCS_Desc | VARCHAR | 0.0% | Above knee, molded socket, open end, sach foot, endoskeletal system, single a... |  |
| Suplr_Rentl_Ind | VARCHAR | 0.0% | N |  |
| Tot_Suplrs | VARCHAR | 0.0% | 1 |  |
| Tot_Suplr_Benes | VARCHAR | 0.0% |  |  |
| Tot_Suplr_Clms | VARCHAR | 0.0% | 100 |  |
| Tot_Suplr_Srvcs | VARCHAR | 0.0% | 100 |  |
| Avg_Suplr_Sbmtd_Chrg | VARCHAR | 0.0% | 0.0120289855 |  |
| Avg_Suplr_Mdcr_Alowd_Amt | VARCHAR | 0.0% | 0.0095925926 |  |
| Avg_Suplr_Mdcr_Pymt_Amt | VARCHAR | 0.0% | 0 |  |
| Avg_Suplr_Mdcr_Stdzd_Amt | VARCHAR | 0.0% | 0 |  |
| source_year | INTEGER | 0.0% | 2020 | calendar year of the edition; joins across annual tables |
| source_dataset_id | VARCHAR | 0.0% | 323df359-ceac-4525-a350-e2cd9eb128fe |  |

## referring_provider_and_service_2021

Medicare Durable Medical Equipment, Devices & Supplies - by Referring Provider and Service : 2021-03-26

Rows: 1,516,153

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Rfrg_NPI | VARCHAR | 0.0% | 1003000126 | referring provider NPI; joins cms-dmepos-referrers.Rfrg_NPI |
| Rfrg_Prvdr_Last_Name_Org | VARCHAR | 0.0% | Aabida |  |
| Rfrg_Prvdr_First_Name | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_MI | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Crdntls | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Ent_Cd | VARCHAR | 0.0% | I |  |
| Rfrg_Prvdr_St1 | VARCHAR | 0.0% | # 5323 |  |
| Rfrg_Prvdr_St2 | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_City | VARCHAR | 0.0% | 3 Fl |  |
| Rfrg_Prvdr_State_Abrvtn | VARCHAR | 0.0% | AA |  |
| Rfrg_Prvdr_State_FIPS | VARCHAR | 0.0% | 01 |  |
| Rfrg_Prvdr_Zip5 | VARCHAR | 0.0% | 00000 |  |
| Rfrg_Prvdr_RUCA_Cat | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_RUCA | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_RUCA_Desc | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Cntry | VARCHAR | 0.0% | DE |  |
| Rfrg_Prvdr_Spclty_Cd | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Spclty_Desc | VARCHAR | 0.0% | Addiction Medicine |  |
| Rfrg_Prvdr_Spclty_Srce | VARCHAR | 0.0% | Claim-Specialty |  |
| RBCS_Lvl | VARCHAR | 0.0% | Drugs Administered Through DME |  |
| RBCS_Id | VARCHAR | 0.0% | DA000N |  |
| RBCS_Desc | VARCHAR | 0.0% | DME-Drugs Administered Through DME |  |
| HCPCS_CD | VARCHAR | 0.0% | A4216 | HCPCS code; joins cms-dmepos-supplier-services.HCPCS_Cd and fee schedules |
| HCPCS_Desc | VARCHAR | 0.0% | Above knee, molded socket, open end, sach foot, endoskeletal system, single a... |  |
| Suplr_Rentl_Ind | VARCHAR | 0.0% | N |  |
| Tot_Suplrs | VARCHAR | 0.0% | 1 |  |
| Tot_Suplr_Benes | VARCHAR | 0.0% |  |  |
| Tot_Suplr_Clms | VARCHAR | 0.0% | 100 |  |
| Tot_Suplr_Srvcs | VARCHAR | 0.0% | 100 |  |
| Avg_Suplr_Sbmtd_Chrg | VARCHAR | 0.0% | 0.0024675325 |  |
| Avg_Suplr_Mdcr_Alowd_Amt | VARCHAR | 0.0% | 0.0024675325 |  |
| Avg_Suplr_Mdcr_Pymt_Amt | VARCHAR | 0.0% | 0 |  |
| Avg_Suplr_Mdcr_Stdzd_Amt | VARCHAR | 0.0% | 0 |  |
| source_year | INTEGER | 0.0% | 2021 | calendar year of the edition; joins across annual tables |
| source_dataset_id | VARCHAR | 0.0% | 46ae675c-bc81-40ca-aa79-64da1c1ec9d9 |  |

## referring_provider_and_service_2022

Medicare Durable Medical Equipment, Devices & Supplies - by Referring Provider and Service : 2022-03-26

Rows: 1,457,378

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Rfrg_NPI | VARCHAR | 0.0% | 1003000126 | referring provider NPI; joins cms-dmepos-referrers.Rfrg_NPI |
| Rfrg_Prvdr_Last_Name_Org | VARCHAR | 0.0% | Aadam |  |
| Rfrg_Prvdr_First_Name | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_MI | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Crdntls | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Ent_Cd | VARCHAR | 0.0% | I |  |
| Rfrg_Prvdr_St1 | VARCHAR | 0.0% | # 5323 |  |
| Rfrg_Prvdr_St2 | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_City | VARCHAR | 0.0% | 1 Jarrett White Road |  |
| Rfrg_Prvdr_State_Abrvtn | VARCHAR | 0.0% | AA |  |
| Rfrg_Prvdr_State_FIPS | VARCHAR | 0.0% | 01 |  |
| Rfrg_Prvdr_Zip5 | VARCHAR | 0.0% | 00000 |  |
| Rfrg_Prvdr_RUCA_Cat | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_RUCA | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_RUCA_Desc | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Cntry | VARCHAR | 0.0% | AE |  |
| Rfrg_Prvdr_Spclty_Cd | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Spclty_Desc | VARCHAR | 0.0% | Addiction Medicine |  |
| Rfrg_Prvdr_Spclty_Srce | VARCHAR | 0.0% | Claim-Specialty |  |
| RBCS_Lvl | VARCHAR | 0.0% | Drugs Administered Through DME |  |
| RBCS_Id | VARCHAR | 0.0% | DA000N |  |
| RBCS_Desc | VARCHAR | 0.0% | DME-Drugs Administered Through DME |  |
| HCPCS_CD | VARCHAR | 0.0% | A4216 | HCPCS code; joins cms-dmepos-supplier-services.HCPCS_Cd and fee schedules |
| HCPCS_Desc | VARCHAR | 0.0% | Above knee, molded socket, open end, sach foot, endoskeletal system, single a... |  |
| Suplr_Rentl_Ind | VARCHAR | 0.0% | N |  |
| Tot_Suplrs | VARCHAR | 0.0% | 1 |  |
| Tot_Suplr_Benes | VARCHAR | 0.0% |  |  |
| Tot_Suplr_Clms | VARCHAR | 0.0% | 100 |  |
| Tot_Suplr_Srvcs | VARCHAR | 0.0% | 100 |  |
| Avg_Suplr_Sbmtd_Chrg | VARCHAR | 0.0% | 0.01 |  |
| Avg_Suplr_Mdcr_Alowd_Amt | VARCHAR | 0.0% | 0.0070270354 |  |
| Avg_Suplr_Mdcr_Pymt_Amt | VARCHAR | 0.0% | 0 |  |
| Avg_Suplr_Mdcr_Stdzd_Amt | VARCHAR | 0.0% | 0 |  |
| source_year | INTEGER | 0.0% | 2022 | calendar year of the edition; joins across annual tables |
| source_dataset_id | VARCHAR | 0.0% | 0dd53b4b-67ba-48c7-b8fa-fecbdfc83b70 |  |

## referring_provider_and_service_2023

Medicare Durable Medical Equipment, Devices & Supplies - by Referring Provider and Service : 2023-01-01

Rows: 1,439,587

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Rfrg_NPI | VARCHAR | 0.0% | 1003000126 | referring provider NPI; joins cms-dmepos-referrers.Rfrg_NPI |
| Rfrg_Prvdr_Last_Name_Org | VARCHAR | 0.0% | Aadam |  |
| Rfrg_Prvdr_First_Name | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_MI | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Crdntls | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Ent_Cd | VARCHAR | 0.0% | I |  |
| Rfrg_Prvdr_St1 | VARCHAR | 0.0% | # 5323 |  |
| Rfrg_Prvdr_St2 | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_City | VARCHAR | 0.0% | 1 Jarrett White Road |  |
| Rfrg_Prvdr_State_Abrvtn | VARCHAR | 0.0% | AA |  |
| Rfrg_Prvdr_State_FIPS | VARCHAR | 0.0% | 01 |  |
| Rfrg_Prvdr_Zip5 | VARCHAR | 0.0% | 00602 |  |
| Rfrg_Prvdr_RUCA_Cat | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_RUCA | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_RUCA_Desc | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Cntry | VARCHAR | 0.0% | AE |  |
| Rfrg_Prvdr_Spclty_Cd | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Spclty_Desc | VARCHAR | 0.0% | Addiction Medicine |  |
| Rfrg_Prvdr_Spclty_Srce | VARCHAR | 0.0% | Claim-Specialty |  |
| RBCS_Lvl | VARCHAR | 0.0% | Drugs Administered Through DME |  |
| RBCS_Id | VARCHAR | 0.0% | DA000N |  |
| RBCS_Desc | VARCHAR | 0.0% | DME-Drugs Administered Through DME |  |
| HCPCS_CD | VARCHAR | 0.0% | A4216 | HCPCS code; joins cms-dmepos-supplier-services.HCPCS_Cd and fee schedules |
| HCPCS_Desc | VARCHAR | 0.0% | Above knee, molded socket, open end, sach foot, endoskeletal system, single a... |  |
| Suplr_Rentl_Ind | VARCHAR | 0.0% | N |  |
| Tot_Suplrs | VARCHAR | 0.0% | 1 |  |
| Tot_Suplr_Benes | VARCHAR | 0.0% |  |  |
| Tot_Suplr_Clms | VARCHAR | 0.0% | 100 |  |
| Tot_Suplr_Srvcs | VARCHAR | 0.0% | 100 |  |
| Avg_Suplr_Sbmtd_Chrg | VARCHAR | 0.0% | 0.0093636364 |  |
| Avg_Suplr_Mdcr_Alowd_Amt | VARCHAR | 0.0% | 0.0068 |  |
| Avg_Suplr_Mdcr_Pymt_Amt | VARCHAR | 0.0% | 0 |  |
| Avg_Suplr_Mdcr_Stdzd_Amt | VARCHAR | 0.0% | 0 |  |
| source_year | INTEGER | 0.0% | 2023 | calendar year of the edition; joins across annual tables |
| source_dataset_id | VARCHAR | 0.0% | cee6e54c-f067-4e07-88f4-16214c016825 |  |

## referring_provider_and_service_2024

Medicare Durable Medical Equipment, Devices & Supplies - by Referring Provider and Service : 2024-01-01

Rows: 1,347,255

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Rfrg_NPI | VARCHAR | 0.0% | 1003000530 | referring provider NPI; joins cms-dmepos-referrers.Rfrg_NPI |
| Rfrg_Prvdr_Last_Name_Org | VARCHAR | 0.0% | Aagaard |  |
| Rfrg_Prvdr_First_Name | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_MI | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Crdntls | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Ent_Cd | VARCHAR | 0.0% | I |  |
| Rfrg_Prvdr_St1 | VARCHAR | 0.0% | # 5323 |  |
| Rfrg_Prvdr_St2 | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_City | VARCHAR | 0.0% | 19131 |  |
| Rfrg_Prvdr_State_Abrvtn | VARCHAR | 0.0% | AA |  |
| Rfrg_Prvdr_State_FIPS | VARCHAR | 0.0% | 01 |  |
| Rfrg_Prvdr_Zip5 | VARCHAR | 0.0% | 00602 |  |
| Rfrg_Prvdr_RUCA_Cat | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_RUCA | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_RUCA_Desc | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Cntry | VARCHAR | 0.0% | AR |  |
| Rfrg_Prvdr_Spclty_Cd | VARCHAR | 0.0% |  |  |
| Rfrg_Prvdr_Spclty_Desc | VARCHAR | 0.0% | Addiction Medicine |  |
| Rfrg_Prvdr_Spclty_Srce | VARCHAR | 0.0% | Claim-Specialty |  |
| RBCS_Lvl | VARCHAR | 0.0% | Drugs Administered Through DME |  |
| RBCS_Id | VARCHAR | 0.0% | DA000N |  |
| RBCS_Desc | VARCHAR | 0.0% | DME-Drugs Administered Through DME |  |
| HCPCS_CD | VARCHAR | 0.0% | A4216 | HCPCS code; joins cms-dmepos-supplier-services.HCPCS_Cd and fee schedules |
| HCPCS_Desc | VARCHAR | 0.0% | Above knee, molded socket, open end, sach foot, endoskeletal system, single a... |  |
| Suplr_Rentl_Ind | VARCHAR | 0.0% | N |  |
| Tot_Suplrs | VARCHAR | 0.0% | 1 |  |
| Tot_Suplr_Benes | VARCHAR | 0.0% |  |  |
| Tot_Suplr_Clms | VARCHAR | 0.0% | 100 |  |
| Tot_Suplr_Srvcs | VARCHAR | 0.0% | 100 |  |
| Avg_Suplr_Sbmtd_Chrg | VARCHAR | 0.0% | 0.0062288828 |  |
| Avg_Suplr_Mdcr_Alowd_Amt | VARCHAR | 0.0% | 0.0051014493 |  |
| Avg_Suplr_Mdcr_Pymt_Amt | VARCHAR | 0.0% | 0 |  |
| Avg_Suplr_Mdcr_Stdzd_Amt | VARCHAR | 0.0% | 0 |  |
| source_year | INTEGER | 0.0% | 2024 | calendar year of the edition; joins across annual tables |
| source_dataset_id | VARCHAR | 0.0% | dac96878-a0ee-4cca-8082-a8e11f6ac7ed |  |
