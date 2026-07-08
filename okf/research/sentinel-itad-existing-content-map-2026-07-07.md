---
type: Research Note
title: Sentinel ITAD Existing Content Map — 2026-07-07
description: Inventory of pre-existing Sentinel ITAD/SIAL docs, Google Drive source docs, lead/contact artifacts, and reuse rules to prevent duplicate work.
resource: /home/ubuntu/work/sentinel-it-asset-logistics/okf/research/sentinel-itad-existing-content-map-2026-07-07.md
tags: [research, sentinel-itad, sial, content-map, dedupe, leads, google-drive]
timestamp: 2026-07-07T23:45:19Z
linear_issue: null
git_repo: mbgulden/sentinel-it-asset-logistics
git_path: okf/research/sentinel-itad-existing-content-map-2026-07-07.md
last_verified: 2026-07-07
verified_by: ned
status: current
---

# Sentinel ITAD Existing Content Map — 2026-07-07

## Purpose

Michael asked to continue finding existing Sentinel ITAD / SIAL material and avoid duplicated research. This map records the content already found across the local workspace and Google Drive so future agents can reuse, reconcile, and extend it instead of rebuilding the same lead lists, outreach kits, or compliance docs.

## Primary SIAL repository

Root: `/home/ubuntu/work/sentinel-it-asset-logistics`

| Path | Role | Notes |
|---|---|---|
| `README.md` | Business boundary | Defines Sentinel IT Asset Logistics as the commercial IT asset decommissioning and used server/parts resale business track. |
| `docs/separation-from-sovereign-sentinel.md` | Architecture boundary | Keeps SIAL business docs separate from Sovereign Sentinel homelab source-of-truth while allowing reuse of inventory/testing/pricing/listing/shipping tooling. |
| `docs/sial-resale-inventory.md` | Resale inventory snapshot | Generated top-value resale inventory. Current snapshot includes Nvidia A10, HP Z4 G4, HP DL380 Gen10 barebone, Samsung 870 EVO. |
| `docs/google-drive-extraction-todo.md` | Drive extraction checklist | Records that Google Docs/Gemini conversations exist and must be extracted/summarized carefully. |
| `docs/workspace-index.md` | Canonical workspace map | Consolidation map showing where legacy `sentinel-itad/` docs/scripts now live in this repo. |
| `docs/strategy/sentinel-itad-business-plan-summary.md` | Drive plan summary | Distills `Sentinel IT Asset Logistics: Plan` into canonical positioning, service tiers, workflow, and caveats. |
| `docs/strategy/google-drive-gemini-source-map.md` | Drive/Gemini source map | Records Drive search, Gemini Takeout parse, high-signal source docs, and the missing-export caveat. |
| `docs/compliance/data-sanitization-protocol-summary.md` | Sanitization requirements | Distills the Drive sanitization protocol into media handling, certificate, verification, mobile lab, and gap requirements. |
| `docs/operations/` | Operations docs | Migrated pickup/intake/subcontract/bin-placement workflows from legacy `sentinel-itad/`. |
| `docs/outreach/` | Outreach docs | Migrated MSP outreach kit. |
| `docs/partners/` | Partner research | Migrated downstream/R2v3 recycler research. |
| `docs/resale/` | Resale docs | Migrated Marketplace, DL380 liquidation, and eBay setup docs. |
| `ops/valuation.py` | Valuation automation | Deterministic comp-rate table and report generator. Coverage now includes Michael's current target classes: Dell 3620/T3620, HP DL360 Gen9, Dell T430/R710, HP 4K monitors, 16GB server RAM, M.2 NVMe, enterprise 200GB SSDs, 40G/10G NICs, 16G FC HBAs, and optics/transceivers. |
| `ops/ebay_test_listing.py` | eBay prototype | Migrated from legacy `sentinel-itad`; requires local credentials/config not committed. |
| `ops/ship.py` | Shipping helper | Migrated from legacy `sentinel-itad`. |
| `okf/index.md` | OKF spoke index | Project OKF index. |
| `okf/research/index.md` | Research index | Lists current research notes. |
| `okf/research/sentinel-itad-operating-brief-2026-07-07.md` | Current operating brief | Consolidates Michael’s July 7 input: capacity, brand, current stock, wipe gap, phone, vehicle/trailer/storage facts, and anti-duplication warning. |

## Secondary Sentinel ITAD worktree/docs

Legacy root: `/home/ubuntu/work/sentinel-itad`

**2026-07-08 status:** high-value legacy docs/scripts have been copied into canonical repo folders. Keep the legacy folder only as source material / cross-check reference. Do not continue active edits there.

High-signal canonical destinations:

- `docs/outreach/msp_outreach_kit.md`
- `docs/operations/subcontract_loop_workflow.md`
- `docs/operations/sentinel_bin_placement_terms.md`
- `docs/partners/downstream_partners_research.md`
- `docs/resale/facebook_marketplace_listing_guide.md`
- `docs/resale/dl380_liquidation_kit.md`
- `docs/resale/ebay_setup_checklist.md`
- `ops/ebay_test_listing.py`
- `ops/ship.py`

High-signal legacy absolute references:

- `/home/ubuntu/work/sentinel-itad/docs/msp_outreach_kit.md`
- `/home/ubuntu/work/sentinel-itad/docs/subcontract_loop_workflow.md`
- `/home/ubuntu/work/sentinel-itad/docs/downstream_partners_research.md`

| Path | Role | Notes |
|---|---|---|
| `docs/msp_outreach_kit.md` | MSP feeder-mode outreach | Existing Treasure Valley MSP target list and outreach pitch. Migrated to `docs/outreach/msp_outreach_kit.md`. |
| `docs/subcontract_loop_workflow.md` | Operational workflow | Existing collection -> transport -> intake/sort -> harvest/resale/downstream destruction -> certificate delivery workflow. Migrated to `docs/operations/subcontract_loop_workflow.md`. |
| `docs/downstream_partners_research.md` | Recycler/downstream partner research | R2v3 / NAID-adjacent partner research near Meridian. Includes PC Recyclers of Idaho, Recycle Boise, Pacific E-Recycling, E Cyclers of Idaho, METech. |
| `docs/sentinel_bin_placement_terms.md` | Bin placement terms | Terms for Sentinel Bin / feeder-mode placement. Review before offering bin drops. |
| `docs/facebook_marketplace_listing_guide.md` | Listing workflow | Marketplace listing guidance. Use for throughput work. |
| `docs/dl380_liquidation_kit.md` | Server liquidation | DL380-specific resale/liquidation support. |
| `docs/ebay_setup_checklist.md` | eBay setup | Supports eBay developer/account/listing pipeline. |
| `ops/ebay_test_listing.py` | eBay prototype | Existing listing automation script. Treat `.env` as sensitive; do not expose. |
| `ops/ship.py` | Shipping helper | Existing shipping/logistics helper script. |

## Google Drive source documents found and read

These were read through the local Google Drive MCP into `/tmp/hermes-sial-drive-read/` for inspection. The temporary local copies are not committed.

| Drive document | File ID | Exported chars | Role / key contents |
|---|---:|---:|---|
| `Sentinel IT Asset Logistics: Plan` | `13Y--SEHBb8NztMe4chcgOcpZnaHParnuqvvy9m0iQrI` | 6,386 | Business plan and vision doc: “Blue Collar Cyber,” Treasure Valley / Pacific Northwest service area, service tiers, premium logistics/destruction, Sentinel Shield subscription, GTM. |
| `Sentinel IT: ITAD Data Sanitization & Hardware Disposal Protocol...` | `17mABX7He200snfnoCiR-CVOJ_XZvwcpo6u6ja8E6vZk` | 6,605 | Drive handling/sanitization matrix, NIST 800-88 paths, proof/certificate concepts, mobile lab inventory, chain-of-custody concerns. |
| `HP DL380 Gen10 Logistics Strategy - March 2026` | `1W6rNqc8Bhd8LmLveBJyyDoY0CHGQGhjjG7ugJ9wt258` | 4,058 | Logistics strategy for 11-node HP DL380 Gen10 cluster, 100G switch, rails/cables, Hawaii-to-Idaho transport. Relevant to resale/logistics and existing inventory history. |
| `Gemini_insights.md` | `1A6rxng33jkEQv-KPANnISEOUPKgX0Hwal10GYyNs1Js` | 27,649 | Mostly smart padlock / rental automation content, not primary SIAL; keep separate. |
| `AI-Driven Business Transformation Plan` | `17DsKeyqjQaiWHQ2UOjh9OGtuTN3J7RZVzdbrNjnUKXg` | 500,000 cap reached | Large strategic report comparing ITAD, AI consulting, and 3D asset SaaS. Includes Sentinel ITAD market analysis, R2v3/NAID barriers, Treasure Valley demand, and recommendation to subordinate ITAD to strategic hardware acquisition / boutique feeder mode. |
| `Alignment 1: Resource Orchestration Rep...` | `1NaIdcEDHwP4GDYHwEcSbINZhRGYPMOzEBOSiF1X95VQ` | 303,183 | Similar strategic alignment report. Contains deep ITAD section and recommendation that Sentinel act as boutique/low-volume strategic hardware feeder rather than heavy certification-first logistics empire. |

## Google Drive discovery notes

The local script `/home/ubuntu/work/local-gdrive-mcp/list_sentinel_files.js` found these high-signal Drive hits for `Sentinel`:

- `Sentinel IT Asset Logistics: Plan`
- `Sentinel IT: ITAD Data Sanitization & Hardware Disposal Protocol...`
- `AI-Driven Business Transformation Plan`
- `Alignment 1: Resource Orchestration Rep...`
- Several unrelated “Sovereign Defender” / generated code artifacts that are not SIAL.

Existing local MCP scripts already encode the same IDs:

- `/home/ubuntu/work/local-gdrive-mcp/read_docs_local.js`
- `/home/ubuntu/work/local-gdrive-mcp/read_docs.js`
- `/home/ubuntu/work/local-gdrive-mcp/read_sial_by_id.js`
- `/home/ubuntu/work/local-gdrive-mcp/read_all_relevant.js`
- `/home/ubuntu/work/local-gdrive-mcp/find_sial_docs.js`

Do not create yet another Drive extraction script unless the existing ones are insufficient.

## Lead/contact artifacts found

Michael said there is a mature lead research net with contact info. The strongest located candidates are currently in the AI consulting/research area, not yet cleanly synced into the SIAL repo.

| Path | Role | Notes |
|---|---|---|
| `/home/ubuntu/work/ai-consulting/leads.json` | Structured lead database | 25 leads with company, industry, location, contact method/info, contact name/title/email/phone, notes, hooks. Includes MSP/IT/data center adjacent leads. |
| `/home/ubuntu/work/ai-consulting/outreach/lead-*.txt` | Per-lead outreach drafts | Individual outreach files for local/Hawaii/Idaho targets. Some overlap with MSPs and server/data-center-adjacent companies. |
| `/home/ubuntu/work/research/ai-consulting/idaho-msp-contacts-leads1-3.md` | Idaho MSP research | CompuNet, Intact Technology, MicroTech Systems profile/contact research. Useful for MSP outreach but framed for AI consulting. |
| `/home/ubuntu/work/research/treasure_valley_contacts_resolved.json` | Resolved Treasure Valley contacts | Contains CompuNet correction, Connect2Geek, Treasure Valley IT, Benconnected, Hawley Troxell contact details. Strong candidate for SIAL/MSP feeder outreach reuse. |
| `/home/ubuntu/work/research/ai-consulting/idaho-contacts-benconnected-hawleytroxell.md` | Idaho contact research | Related resolved contacts. |
| `/home/ubuntu/work/research/benconnected_hawley_troxell_contacts.md` | Contact research | Related resolved contacts. |

Important: these leads are currently AI-consulting-positioned. For SIAL, reuse the contact data but rewrite the angle around secure retired-IT handling, data-bearing media, refresh-cycle cleanup, and value recovery. Do not blindly send AI consulting copy as ITAD outreach.

## Prior audit / planning artifacts

| Path | Role | Notes |
|---|---|---|
| `/home/ubuntu/work/growthwebdev-knowledge/okf/audits/agy-audit-sentinel-itad-2026-06.md` | OKF audit | AGY audit from 2026-06-15. Says top next action was eBay Developer Account / OAuth for listing automation and notes conceptual/stalled status at that time. |
| `/home/ubuntu/e-waste_itad_partners_research.md` | Standalone recycler research | Duplicate/related to downstream partner research; includes R2v3 partner list near Meridian. Reconcile before copying. |
| `/home/ubuntu/work/prismatic-engine*/portable-skills/autonomous-execution-discipline/references/gro-115-sentinel-phase1-deliverables.md` | Repeated copied reference | Phase 1 deliverables reference appears duplicated across multiple worktrees. Treat the stable/canonical copy carefully; do not edit all clones. |

## Content reconciliation priorities

1. **Primary Google Docs ingested into clean repo summaries**:
   - `Sentinel IT Asset Logistics: Plan` -> `docs/strategy/sentinel-itad-business-plan-summary.md`
   - `Enterprise ITAD Data Sanitization & Hardware Disposal Protocol` -> `docs/compliance/data-sanitization-protocol-summary.md`
2. **Keep strategic reports summarized, not copied raw** because they are very large and mix ITAD with AI consulting, Asset Forge, psychology, and images. See `docs/strategy/google-drive-gemini-source-map.md` for current Drive/Gemini map.
3. **Lead/contact net linked into SIAL** via `docs/outreach/sial-lead-contact-view.md`. Before new lead generation, verify/dedupe against the source artifacts listed there.
4. **Valuation table now covers Michael’s listed inventory classes**: HP DL360 Gen9, Dell T430, Dell R710, HP 4K monitors, 16GB server RAM, M.2 NVMe, enterprise 200GB SSDs, 10G/16G fiber cards/transceivers, and 40G NICs. Next valuation work should refresh prices from live sold comps, not create another calculator.
5. **Avoid overclaiming compliance** until sanitization tooling, serial logs, downstream certificates, and insurance are actually operational.
6. **Push or PR `ned/GRO-603`** after review so GitHub reflects the local consolidated workspace.

## Dedupe rule for future agents

Before doing any new lead generation, outreach kit, recycler research, compliance doc, valuation table, or eBay/listing workflow, check this map and the artifacts above. If creating a new artifact, state which existing doc it extends or supersedes.
