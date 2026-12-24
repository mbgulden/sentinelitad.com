---
type: Research Note
title: Sentinel ITAD Operating Brief — Michael Input 2026-07-07
description: Consolidated operating facts, positioning, capacity, inventory priorities, and non-duplication notes for Sentinel IT Asset Disposal.
resource: /home/ubuntu/work/sentinel-it-asset-logistics/okf/research/sentinel-itad-operating-brief-2026-07-07.md
tags: [research, sentinel-itad, sial, itad, reverse-logistics, resale, operations]
timestamp: 2026-07-07T23:45:19Z
linear_issue: null
git_repo: mbgulden/sentinel-it-asset-logistics
git_path: okf/research/sentinel-itad-operating-brief-2026-07-07.md
last_verified: 2026-07-07
verified_by: ned
status: current
---

# Sentinel ITAD Operating Brief — Michael Input 2026-07-07

## Executive summary

Sentinel IT Asset Disposal is not just an e-waste pickup idea. It is a relationship-driven ITAD / reverse-logistics / asset recovery business:

```text
retired IT assets
-> secure pickup + chain of custody
-> intake, identify, test, sanitize, grade
-> keep/use, refurbish, resell, part out, or downstream recycle
-> return disposition/destruction records where required
```

Michael wants the business to acquire better lots before they hit overcompetitive public auctions, especially from datacenters, GPU-heavy companies, universities, engineering/CAD/VFX shops, MSP refreshes, and organizations retiring servers/workstations.

The offer should lead with safe data disposal, professional custody, and respectful disposition — not “we pick through junk.”

## Do not duplicate existing work

A lot of Sentinel/SIAL work already exists. Future agents should read and extend these artifacts before creating new outreach, partner, lead, or workflow docs:

| Existing artifact | Current purpose |
|---|---|
| `README.md` | Defines SIAL as the commercial IT asset decommissioning and used server/parts resale business track. |
| `docs/separation-from-sovereign-sentinel.md` | Keeps SIAL business workflows separate from Sovereign Sentinel homelab source-of-truth. |
| `docs/sial-resale-inventory.md` | Current top-value resale inventory generated from homelab inventory. |
| `ops/valuation.py` | Deterministic valuation table for resale candidates; should be refreshed later from eBay comps/API. |
| `/home/ubuntu/work/sentinel-itad/docs/msp_outreach_kit.md` | Existing Phase 1 MSP “Feeder Mode” outreach kit. Do not recreate from scratch. |
| `/home/ubuntu/work/sentinel-itad/docs/subcontract_loop_workflow.md` | Existing collection -> intake -> harvest -> downstream destruction loop. Use as the baseline workflow. |
| `/home/ubuntu/work/sentinel-itad/docs/downstream_partners_research.md` | Existing R2v3 / downstream partner research near Meridian. Use before re-researching recyclers. |
| Existing lead research net | Michael says a mature lead research net with contact info already exists. Locate and reuse it before building any new lead list. |

## Current business identity

| Field | Current fact |
|---|---|
| Legal entity | Growth Web Development LLC |
| DBA | Sentinel IT Asset Disposal |
| Domain | `sentinelitad.com` |
| Current email | `Michael@growthwebdev.com` |
| Needed email | Sentinel-domain email, e.g. `michael@sentinelitad.com`, `pickup@sentinelitad.com`, or `secure@sentinelitad.com` |
| Public phone for Sentinel site | `808-498-1125` for now; mainland number optional later. Hawaiian number may be a conversation starter. |
| Base | Meridian, Idaho |
| Current sales channels | Facebook Marketplace and direct contacts |
| Desired sales channels | eBay, homelab groups, direct B2B, Marketplace |
| Current recycler/downstream contacts | Reusium, local informal contact “Nick” with truck, and researched R2v3 partners in existing docs |
| Current insurance | Not yet in place |
| Branding/logo | Not yet complete |

## Brand positioning

Desired feel: **small, exclusive, professional, security-first, respectful**.

Preferred tone:

> “Your data is now safely destroyed. We can take care of the rest for you.”

Avoid:

> “We love junk and want to pick through your junk.”

Better framing:

> Sentinel IT Asset Disposal helps organizations safely dispose of retired IT equipment with chain-of-custody, data-bearing media handling, value recovery, and responsible downstream recycling. Data gets a respectful funeral; useful gear gets a new life; dead gear is disposed of securely and responsibly.

## Supply acquisition thesis

Michael has been using government auctions, but they are getting too competitive and prices spiral too high too quickly. The better path is relationship-based acquisition before assets hit auction.

Priority source categories:

1. Datacenters and colocation providers retiring servers, GPUs, storage, networking, or racks.
2. Companies retiring GPU workstations or server fleets.
3. AI/ML, VFX/rendering, architecture, engineering, CAD, and design shops.
4. MSPs with recurring client refresh/disposal cycles.
5. Universities/research labs, especially where GPUs/workstations/servers are cycled out.
6. Local/regional corporate IT departments.
7. Government auctions only when lot economics remain unusually favorable.

Outreach should ask who handles retired IT equipment and data-bearing devices, not lead with “I buy old hardware.”

## Geography and travel appetite

| Capability | Current fact |
|---|---|
| Home base | Meridian, Idaho / Treasure Valley |
| Local capacity | Multiple local trips are acceptable |
| Long-distance appetite | National travel is acceptable for strong economics; Michael has picked up assets from Laredo, Texas and Nebraska when auction price justified travel. |
| Example prior trip | 76 computers/workstations from a university in Laredo, Texas; auction cost was $45, flew out and drove back one-way with a truck. |
| Economic principle | Long trips are acceptable only when expected gross materially exceeds travel/labor/rental burden. |

## Vehicle, trailer, freight, and storage capacity

| Area | Current fact |
|---|---|
| Daily vehicles | Minivan and Tesla Model Y |
| Trailer | 4x6 trailer; handles one server rack at a time or ~1,500 lbs |
| Tesla tow rating | ~3,500 lbs |
| Rental option | Can rent U-Haul / full-sized truck / other vehicle as needed |
| Expansion option | Side-yard space could support a bigger trailer later |
| Pallet/rack handling | Can handle 2 pallets at a time currently or one full server rack at a time; locally can do multiple trips and handle roughly 8 pallets / 4 racks over repeated trips |
| Storage | Garage with roughly 1.5 car ports of available usable space |
| Current rack | One rack holds servers that can be used or sold; can be emptied/sold if needed because servers can move to production racks |

## Data sanitization status and gap

Michael has the hardware base for drive wiping but not the software/process installed yet.

| Capability | Current status |
|---|---|
| SATA/NVMe wiping equipment | Hardware exists, including multiple servers with hot-swappable drive trays |
| Wiping tools | Not currently installed/configured |
| Bulk server wiping | Possible after tooling/process setup |
| Physical destruction | Needs process and/or downstream partner |
| Certificates | Should not be overclaimed until process and downstream partner evidence are in place |
| Serial logs | Should be part of minimum intake workflow |

Near-term compliance-safe wording:

> Sentinel tracks data-bearing media and coordinates sanitization or certified downstream destruction when required. Certificates should reflect documented actions actually performed by Sentinel and/or downstream partners.

## Operating model

Every incoming item should land in one of five buckets:

| Bucket | Meaning | Action |
|---|---|---|
| A — Ready resale | Works, worth selling whole | Clean, photograph, list |
| B — Refurbish | Needs RAM/SSD/OS/basic repair | Batch refurbish |
| C — Part out | More valuable as components | Pull GPU/CPU/RAM/NVMe/NIC/HBA/PSU/rails/caddies |
| D — Internal use | Useful for homelab/compute/client infra | Tag and move to production/lab inventory |
| E — Recycle / downstream | Dead, low-value, or compliance-sensitive overflow | Send to downstream recycler/destruction partner |

This should align with and not replace the existing `subcontract_loop_workflow.md` categories. The current workflow has a “harvest / resale / scrap / destruction / hazardous” split; the A-E labels above are a user-facing/simple triage overlay.

## Current resale track record and bottleneck

| Fact | Detail |
|---|---|
| Units sold | At least ~10 servers and ~70 Dell/HP computers/workstations sold used |
| Current velocity | 1–3 computers/servers per week on Facebook Marketplace |
| Stock | Roughly twice that amount still in stock and not posted |
| Bottleneck | Listing throughput; Michael described being stuck in vagal “freeze” around listing |

Operational implication: the immediate bottleneck is not only sourcing. It is turning existing hardware into tested, photographed, listed inventory without creating more psychic-debt piles.

## Current top listing priorities from Michael

These are the first user-named inventory buckets/items to prioritize in listing and valuation flows:

1. Dell 3620 workstations
2. HP DL360 Gen9
3. Dell T430
4. Dell R710
5. 2x 4K HP monitors
6. 16GB server RAM sticks
7. 8x NVMe M.2 SSDs
8. Enterprise 200GB SSDs
9. 40G networking cards
10. 10G/16G fiber cards and transceivers

Notes:

- `ops/valuation.py` already has Dell Precision T3620 and some networking/RAM/SSD comp classes. Extend it rather than creating a second valuation table.
- Add HP DL360 Gen9, Dell T430, Dell R710, 4K HP monitors, 200GB enterprise SSDs, 10G/16G fiber cards/transceivers if missing.
- Storage devices must be sanitized/tested before being listed as usable.

## Immediate execution priorities

1. Find and attach the existing mature lead research net/contact database to this OKF/repo instead of rebuilding it.
2. Set up Sentinel-domain email.
3. Build or update a simple asset tracker keyed by lot ID + asset ID + serial + data-bearing media flag + wipe status + disposition.
4. Install/configure drive wipe tooling on existing hot-swap-capable servers.
5. Produce a minimal chain-of-custody receipt and disposition/sanitization certificate set, grounded in actual capability/downstream partner records.
6. Update valuation/listing automation with Michael’s top inventory priorities.
7. Convert existing stock into cash with small listing sprints before acquiring much more bulk inventory.
8. Use existing MSP feeder/outreach docs and lead net for first outreach wave; do not recreate the lead list.

## Lead research net handling rule

Michael explicitly stated that a mature lead research net with contact info already exists. Any future agent assigned to lead generation must first locate that artifact and summarize its contents before doing new research.

Search candidates:

- `sentinel-itad/`
- `sentinel-it-asset-logistics/`
- `growthwebdev-knowledge/okf/`
- Google Drive / Gemini extraction artifacts referenced by `docs/google-drive-extraction-todo.md`
- Linear issues in the Sentinel IT Asset Logistics project, especially prior research issues

Do not create a duplicate MSP/datacenter/company list until the existing net has been found and deduped.
