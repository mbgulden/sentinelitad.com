# Sentinel IT Asset Logistics

Sentinel IT Asset Logistics is the commercial IT asset decommissioning, secure disposition, resale, part-out, and used server-parts recovery business track for Sentinel IT Asset Disposal.

It is intentionally separate from **Sovereign Sentinel**, which remains the homelab/network/cluster source-of-truth. SIAL can reuse Sovereign Sentinel inventory, testing, pricing, listing, and fulfillment tooling, but business docs, customer workflows, ITAD operations, and resale execution live here.

## Canonical workspace

This repository is the canonical workspace for Sentinel ITAD/SIAL:

```text
/home/ubuntu/work/sentinel-it-asset-logistics
```

Older material from the loose non-git folder `/home/ubuntu/work/sentinel-itad` and the temporary `sentinel-itad/` payload that was copied into `/home/ubuntu/work/SovereignSentinel` has been copied into this repo under structured folders. Treat both legacy locations as source material only; future edits should happen here.

See [docs/workspace-index.md](docs/workspace-index.md) for the full consolidation map.

## Operating idea

```text
intake decommissioned hardware
-> secure pickup + chain-of-custody where needed
-> identify/test/grade assets
-> sanitize or track data-bearing media
-> decide use / refurbish / resell / part-out / downstream recycle
-> generate listings, shipping/pickup flow, and disposition records
-> track margin and sell-through velocity
```

## Key folders

| Path | Purpose |
|---|---|
| [docs/strategy/](docs/strategy/) | Business plan summaries, Google Drive/Gemini source maps, positioning. |
| [docs/compliance/](docs/compliance/) | Sanitization, certificate, chain-of-custody, and compliance-readiness summaries. |
| [docs/operations/](docs/operations/) | Pickup, transport, bin placement, intake/sort, subcontract loop, chain-of-custody workflows. |
| [docs/outreach/](docs/outreach/) | MSP/client outreach kits and deduped lead/contact views. |
| [docs/partners/](docs/partners/) | Recycler/downstream partner research. |
| [docs/resale/](docs/resale/) | Marketplace/eBay/listing/liquidation docs. |
| [ops/](ops/) | Valuation, listing, shipping, and operational scripts. |
| [okf/](okf/) | OKF project knowledge bundle. |

## Linked planning

- Linear project: Sentinel IT Asset Logistics
- Source inventory/tooling dependency: `mbgulden/SovereignSentinel`
- Canonical GitHub repo: `mbgulden/sentinel-it-asset-logistics`

## Current consolidation status

- ✅ Canonical repo exists.
- ✅ OKF operating brief exists.
- ✅ Existing content map exists.
- ✅ Legacy `sentinel-itad` docs/scripts have been copied into canonical folders.
- 🟡 Google Drive docs are mapped but not fully ingested into clean canonical summaries.
- 🟡 Existing lead/contact net is located but not yet converted into a SIAL-specific deduped view.
- 🔴 Drive-wiping tooling/process and compliance certificates are not yet operational; do not overclaim.
