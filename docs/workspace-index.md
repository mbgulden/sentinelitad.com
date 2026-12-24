# Sentinel IT Asset Logistics — Workspace Index

**Last updated:** 2026-07-10
**Canonical workspace:** `/home/ubuntu/work/sentinel-it-asset-logistics`
**GitHub repo:** `mbgulden/sentinel-it-asset-logistics`

This repository is the canonical home for Sentinel IT Asset Disposal / Sentinel IT Asset Logistics business operations, resale tooling, ITAD workflow docs, partner research, and OKF notes.

The older loose folder `/home/ubuntu/work/sentinel-itad` and the temporary `sentinel-itad/` payload copied into `/home/ubuntu/work/SovereignSentinel` have now been copied into this canonical repo. Treat those old locations as **legacy source material**, not the project source of truth.

## Directory map

| Path | Purpose |
|---|---|
| `docs/strategy/` | Business plan summaries, Google Drive/Gemini source map, positioning, and source-of-truth notes. |
| `docs/compliance/` | Data sanitization requirements, certificate fields, and compliance-readiness gap notes. |
| `docs/operations/` | Pickup, transport, intake, bin placement, chain-of-custody, downstream workflow. |
| `docs/outreach/` | MSP/client outreach kits, scripts, and deduped lead/contact view. |
| `docs/partners/` | Recycler, downstream, R2v3/NAID-adjacent partner research. |
| `docs/resale/` | Listing, liquidation, eBay setup, Marketplace workflow. |
| `docs/resale/sentinel_first_item_ebay_listing_packet.md` | Publish-ready eBay listing packet for first resale item `GPU-007` (Nvidia A10 24GB), GRO-4135. |
| `docs/resale/sentinel_3_item_resale_sprint_tracker.md` | 3-item resale sprint tracker with channel revenue math, GRO-4136. |
| `docs/sial-resale-inventory.md` | Current generated resale inventory snapshot. |
| `docs/separation-from-sovereign-sentinel.md` | Boundary between SIAL and Sovereign Sentinel homelab/inventory tooling. |
| `docs/google-drive-extraction-todo.md` | Remaining Google Drive/Gemini source extraction checklist. |
| `ops/` | Scripts for valuation, listing automation, shipping, and future ITAD operations. |
| `ops/verify_listing_packet.py` | Ad-hoc verifier for the GRO-4135 listing packet (fields, citations, revenue math, assumption test). |
| `okf/` | OKF project bundle: indexes, audits, research notes. |

## Migrated from `/home/ubuntu/work/sentinel-itad`

| Legacy source | Canonical destination |
|---|---|
| `docs/msp_outreach_kit.md` | `docs/outreach/msp_outreach_kit.md` |
| `docs/subcontract_loop_workflow.md` | `docs/operations/subcontract_loop_workflow.md` |
| `docs/sentinel_bin_placement_terms.md` | `docs/operations/sentinel_bin_placement_terms.md` |
| `docs/downstream_partners_research.md` | `docs/partners/downstream_partners_research.md` |
| `docs/facebook_marketplace_listing_guide.md` | `docs/resale/facebook_marketplace_listing_guide.md` |
| `docs/dl380_liquidation_kit.md` | `docs/resale/dl380_liquidation_kit.md` |
| `docs/ebay_setup_checklist.md` | `docs/resale/ebay_setup_checklist.md` |
| `ops/ebay_test_listing.py` | `ops/ebay_test_listing.py` |
| `ops/ship.py` | `ops/ship.py` |

## Intentionally not migrated

| Legacy path | Reason |
|---|---|
| `/home/ubuntu/work/sentinel-itad/.env` and `SovereignSentinel/sentinel-itad/.env` | Sensitive local credentials/config. Never commit. Recreate from documented setup if needed. |
| `/home/ubuntu/work/sentinel-itad/ops/__pycache__/` | Generated Python bytecode. |

## Source-of-truth rule

Future work should modify files in this canonical repo. If the old `/home/ubuntu/work/sentinel-itad` folder or `SovereignSentinel/sentinel-itad/` contains a newer edit, first copy or merge that content into this repo, then continue here.

Do **not** create a third Sentinel ITAD workspace. We have enough little piles already.

## Still pending consolidation

1. Summarize and ingest the two primary Google Drive docs:
   - `Sentinel IT Asset Logistics: Plan` → done in `docs/strategy/sentinel-itad-business-plan-summary.md`
   - `Sentinel IT: ITAD Data Sanitization & Hardware Disposal Protocol` → done in `docs/compliance/data-sanitization-protocol-summary.md`
2. Build a SIAL-specific deduped lead/contact view from existing AI-consulting lead data → initial view done in `docs/outreach/sial-lead-contact-view.md`.
3. Extend `ops/valuation.py` for Michael's current top inventory list → comp table coverage added for Dell 3620/T3620, HP DL360 Gen9, Dell T430, Dell R710, HP 4K monitors, 16GB server RAM, M.2 NVMe, enterprise 200GB SSDs, 40G/10G NICs, 16G FC HBAs, and transceivers.
4. Configure drive-wiping tools/processes before making stronger compliance claims.
5. Push/PR the `ned/GRO-603` consolidation branch so GitHub reflects the local canonical workspace.
