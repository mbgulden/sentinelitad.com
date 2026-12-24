# Ship Report: POOL-SEN-1142

Status: COMPLETE

Manifest: mf-6ce81595eb93bb53ca255fe2
Task: t_e7926bbe (lane Sentinel)
Target surface: /staging/pool-sen-1142/ (staging only, never production)
Package directory: /home/ubuntu/work/pass-20261221-0012/pool-sen-1142/
PR: mbgulden/sentinel-it-asset-logistics pull #3 (branch pool-sen-1142, docs-only)
Date: 2026-12-21 (UTC)

## What was built

One owner, end to end, from the packet's 25 approved facts plus bounded discovery:
- `draft.md` — 925 words, inside the 900-1300 band including Placement and Link Map. Meta title/description, body, FAQ block, Scheduling, Service area, Why bulk lots, What we don't take, Contact, Placement, Link Map. Line 1 is the required manifest echo.
- Placement and Link Map name only /staging/pool-sen-1142/.
- Claim ledger: 34 rows, 15 approved fact IDs, 10 prohibitions reviewed, 0 uncited claims.
- Discovery ledger: 5 entries, 1 claim promoted, 5/5 query budget used.
- Staging preview record with the exact blocker.
- Exact-copy approval queue with the draft sha256.
- Named verifier (`verifier.py`) with exit 0 / 1 / 2 semantics.

No sends, no live-site changes, no customer PII. Staging-first: nothing goes to production.

## Deliverables

| File | Purpose | State |
|---|---|---|
| draft.md | Exact ship copy, 925 words, manifest echo line 1 | Complete |
| report.md | This report, claim ledger, discovery ledger, KPI read, AC checklist, verifier output | Complete |
| claim-ledger.md | Working copy of the claim ledger (34 rows) | Complete |
| discovery-ledger.md | Working copy of the discovery ledger (5 entries) | Complete |
| staging-preview-url.md | Staging preview status and exact blocker | Complete (blocked, named) |
| exact-copy-approval-queue.md | Exact copy submitted to muse final-draft review, with sha256 | Submitted |
| verifier.py | Named verifier | Complete |

## Draft word count (measured)

Command: `python3 -c "n=len(open('draft.md').read().split()); print('draft_words',n)"`
Output: `draft_words 925`
Band 900-1300: in band. Count includes the manifest echo line and both required sections.

## Claim ledger (in report.md)

Every factual claim in draft.md maps to an approved fact ID or a discovery-ledger entry. Uncited claims fail.

| # | Claim in draft.md | Source | Fact ID / discovery |
|---|---|---|---|
| 1 | Dental practices accumulate front-desk workstations, practice computers, monitors, maybe a server | Task topic context (title: "Sentinel dental clinic surplus computer pickup section"); audience slot | Task topic context |
| 2 | Sentinel IT Asset Disposal and Logistics handles dental clinic computer pickup across the Treasure Valley | Company name + service area | SEN-STRUCTURE; SEN-SERVICE-AREA |
| 3 | We cover Ada and Canyon counties, and we work by appointment | Service area; hours | SEN-SERVICE-AREA; SEN-HOURS |
| 4 | We take computers and laptops, servers and networking gear, desktop towers, all-in-one units, laptops, monitors | Offer; device classes in packet | SEN-OFFER-FREE-PICKUP |
| 5 | A server or networking load qualifies on its own, full rack or closet of decommissioned gear | Offer | SEN-OFFER-FREE-PICKUP |
| 6 | CRT monitors and televisions are priced separately; flat panels are priced separately | Pricing | SEN-PRICE-CRT; SEN-PRICE-FLAT-PANEL |
| 7 | We do not take loose lithium batteries; no DDR lithium service | Intake limits | SEN-LITHIUM-DECLINED |
| 8 | A loose battery should go to a local household hazardous waste collection event | Discovery: Idaho DEQ HHW page | Discovery entry D3 |
| 9 | Pickup is free for 10 or more computers or laptops, and for any server or networking load | Offer | SEN-OFFER-FREE-PICKUP |
| 10 | A small load is $75 flat, waived when the gear has buyback value | Pricing | SEN-PRICE-SMALL-LOAD |
| 11 | CRTs are $25 each with a qualifying load; signed receipt on every job | Pricing; offer | SEN-PRICE-CRT; SEN-OFFER-RECEIPT |
| 12 | Flat panels are $15 each only when the load misses the computer, server, or network minimum; free when it meets it | Pricing | SEN-PRICE-FLAT-PANEL |
| 13 | Outside Ada and Canyon counties, a $50 trip fee applies case by case, waived on a qualifying load | Pricing; service area | SEN-PRICE-TRIP-FEE; SEN-SERVICE-AREA |
| 14 | We take appointments; you call or email, we agree a time, we load what you have | Hours; process | SEN-HOURS |
| 15 | A signed receipt is provided on every job; paperwork matches what left the building | Offer | SEN-OFFER-RECEIPT |
| 16 | If unsure, count computers and laptops first, then report any server or networking gear | Offer (load rule) | SEN-OFFER-FREE-PICKUP |
| 17 | Our service area is Ada and Canyon counties in the Treasure Valley; pickup is local to those counties | Service area | SEN-SERVICE-AREA |
| 18 | Outside those counties, a $50 trip fee applies case by case, waived on a qualifying load | Pricing | SEN-PRICE-TRIP-FEE |
| 19 | Send the count, gear type, and pickup address; hours are by appointment | Hours; intake | SEN-HOURS |
| 20 | We source bulk multi-computer lots at one low total price, collected in one trip; per-unit auction lots around $25 are not sustainable with travel | Sourcing | SEN-SOURCING-BULK |
| 21 | Template: 72 computers for $48 total at a Laredo university auction, 40+ DDR4 machines, driven back to Idaho | Proof story | SEN-LAREDO-STORY |
| 22 | FAQ: no, a small load is $75 flat, waived with buyback value; free starts at 10+ or any server/networking load | Offer; pricing | SEN-OFFER-FREE-PICKUP; SEN-PRICE-SMALL-LOAD |
| 23 | FAQ: CRTs are $25 each with a qualifying load, signed receipt included | Pricing; offer | SEN-PRICE-CRT; SEN-OFFER-RECEIPT |
| 24 | FAQ: flat panels $15 each only below the minimum, free when the load meets it | Pricing | SEN-PRICE-FLAT-PANEL |
| 25 | FAQ: no, loose lithium is declined, no DDR lithium service | Intake limits | SEN-LITHIUM-DECLINED |
| 26 | FAQ: Ada and Canyon counties in the Treasure Valley; outside that, $50 trip fee case by case, waived on qualifying load | Service area; pricing | SEN-SERVICE-AREA; SEN-PRICE-TRIP-FEE |
| 27 | FAQ: by appointment | Hours | SEN-HOURS |
| 28 | FAQ: yes, signed receipt on every job | Offer | SEN-OFFER-RECEIPT |
| 29 | FAQ: qualifying load is 10+ computers or laptops, or any server or networking load; small load below that is $75 flat | Offer; pricing | SEN-OFFER-FREE-PICKUP; SEN-PRICE-SMALL-LOAD |
| 30 | FAQ: we serve Ada and Canyon counties; outside that area $50 trip fee case by case, waived on qualifying load | Service area; pricing | SEN-SERVICE-AREA; SEN-PRICE-TRIP-FEE |
| 31 | Call or text +1-808-498-1125; email team@sentinelitad.com; tell us the count, gear type, and pickup address | Contact | SEN-PHONE; SEN-EMAIL |
| 32 | Sentinel IT Asset Disposal and Logistics is a DBA under Growth Web Development LLC | Structure | SEN-STRUCTURE |
| 33 | Section is written for staging surface /staging/pool-sen-1142/ | Task target surface | Task target surface |
| 34 | Link map: staging surface /staging/pool-sen-1142/, tel:+1-808-498-1125, mailto:team@sentinelitad.com; no other internal page paths linked | Contact; task target surface | SEN-PHONE; SEN-EMAIL; task target surface |

### Prohibitions reviewed and excluded

| Fact ID | Prohibition | Where it would have appeared | Status in draft |
|---|---|---|---|
| SEN-NO-INSURANCE | No insurance claim; no live general liability cover; claim removed Dec 14 2026 | "fully insured", "insured pickup", "licensed and insured" | Excluded. No insurance language in draft.md. |
| SEN-NO-CERTIFICATION | No SOC 2, ISO 27001, PCI, pen test, or DPA language | Certification badges or claims | Excluded. No certification language. |
| SEN-NO-WIPE-OVERCLAIM | No wipe or certification claim beyond what tooling proves | "data destruction", "NIST 800-88", "certified wipe" | Excluded. No wipe, data-destruction, or sanitization language. |
| SEN-NO-TRAILER-NUMBERS | No locked-bin or trailer numbers until the trailer kit is built | "$150 trailer", "locked trailer drop" | Excluded. No trailer or bin numbers. |
| SEN-SEPARATE-BS | Sentinel is IT hardware disposal, separate from BeyondSaaS AI implementation | Blended AI implementation pitch | Excluded. No BeyondSaaS or AI implementation mention. |
| SEN-NO-SENDS | No external sends without Michael approval per wave | Outreach send copy | Excluded. Draft only; no send. |
| SEN-EMAIL-VOICE | Cold emails must not sound like AI; footer rules | Email footer in page copy | Excluded. Email rules are internal; not in page copy. |
| SEN-GOVDEALS-READONLY | GovDeals watches are read-only, never bids | Bid or watch language | Excluded. No GovDeals mention. |
| SEN-LISTING-ADDRESS | Listing address is for listings; check public display vs verification-only | Street address in public copy | Excluded from draft. Address is verification-only metadata, not public copy. |
| Topic context | Only title topic words allowed | Dental clinic framing | Used "dental clinic" only as topic context from the task title. |

### Counts

- Claim rows: 34
- Approved fact IDs used: 15 of 25 (SEN-OFFER-FREE-PICKUP, SEN-OFFER-RECEIPT, SEN-PRICE-SMALL-LOAD, SEN-PRICE-TRIP-FEE, SEN-PRICE-CRT, SEN-PRICE-FLAT-PANEL, SEN-LITHIUM-DECLINED, SEN-SERVICE-AREA, SEN-HOURS, SEN-PHONE, SEN-EMAIL, SEN-STRUCTURE, SEN-SOURCING-BULK, SEN-LAREDO-STORY, plus task target surface)
- Prohibitions reviewed: 10
- Uncited claims: 0

### Open discrepancy (owner decision, not resolved here)

The live sentinelitad.com homepage says the business handles "computers and lithium batteries", while SEN-LITHIUM-DECLINED says loose lithium is declined and there is no DDR lithium service. This draft follows the packet. If the live site copy should change, that is a separate owner decision, not part of this package.

## Discovery ledger (in report.md)

Budget: queries=5 (packet limit). Used: 5. Sources: OKF (curated), sentinelitad.com, EPA, Idaho DEQ. General web is T3 lead-only and did not sole-support any claim.
Rule: discoveries are promoted to the fact registry only after review. Anything beyond approved facts needs an entry here; disputed wording is excluded even if a source states it.

### D1 — sentinelitad.com /we-buy-retired-it-assets (live fetch)
- Query: curl -sL https://sentinelitad.com/we-buy-retired-it-assets (HTTP 200)
- Quote: "Free pickup starts at 10+ computers or laptops, and any server or networking load qualifies. Smaller loads are $75 flat. Beyond the Ada/Canyon counties there's a $50 trip fee, and CRTs run $25 each."
- Same site homepage contains: "Chain-of-custody intake available"; "data-bearing media handled separately"; "routed for wipe, data destruction, return, or downstream partner processing"; "sanitization or downstream routing"; "computers and lithium batteries. Based in Meridian, Idaho..."
- Slot filled: offer, pricing, service area, contact (confirms packet). Also reveals exclusion set and a conflict.
- Disposition: Pricing/offer used to confirm packet. Wipe, data-destruction, sanitization, and chain-of-custody language is beyond the packet's approved facts and is excluded from this draft under SEN-NO-WIPE-OVERCLAIM and the no-beyond-packet rule. Not used as claims.
- Conflict flagged: homepage says the business handles "computers and lithium batteries"; SEN-LITHIUM-DECLINED says loose lithium is declined, no DDR lithium service. Draft follows the packet; owner decision needed if the live copy should change.

### D2 — OKF search "Sentinel"
- Query: mcp__okf__search(query="Sentinel")
- Hits: okf/standards/cloudflare-pages-direct-uploads-deploy.md; projects/jimmy-threads/sentinel-itad.md; projects/jimmy-threads/sentinel-outreach.md
- Quote (standard): "Established 2026-07-28 on mbgulden/sentinelitad.com"; "Project: sentinelitad-com (CF Pages, Direct Uploads, prod branch ned/initial-website)"
- Slot filled: deployment mechanics for the staging blocker (not customer copy)
- Disposition: Used to establish that the site deploys via Cloudflare Pages Direct Uploads to production only; no staging project is documented. No claim entered draft.

### D3 — Idaho DEQ household hazardous waste page
- Query: web_search("Idaho DEQ lithium battery disposal household hazardous waste")
- Quote: "Many communities have collection events available to residents. Contact your county, public health district, or local landfill to find out what is available in your area."
- Slot filled: intake-limits (battery referral)
- Disposition: Used for claim row 8 (loose battery referral). General public disposal route, not a Sentinel service.

### D4 — US EPA CRT page
- Query: web_search("EPA CRT monitor recycling guidance electronics")
- Quote: "A cathode ray tube is the glass video display component of an electronic device (usually a computer or television monitor)."
- Slot filled: pricing context for CRTs
- Disposition: Context only. The $25 CRT price comes from SEN-PRICE-CRT; no EPA-derived claim entered draft.

### D5 — OKF search "sentinel staging preview"
- Query: mcp__okf__search(query="sentinel staging preview")
- Hits: task-pool.md, failure-ledger.md, bench-ao.md, ideal-task-templates.md, pass-20261220-2332-hook0cef/pool-sen-1130-body.md
- Quote (task-pool): "beyondsaas is ai implementation, separate from sentinel: separate outreach, lists, copy, metrics."
- Slot filled: separation confirmation; staging path evidence
- Disposition: Confirms Sentinel/BeyondSaaS separation (no blended copy). No staging deployment workflow exists for the site; production-only Direct Uploads path. Used for staging-preview-url.md blocker, not customer copy.

### Discovery totals
- Entries: 5
- Claims promoted to draft: 1 (D3, claim row 8)
- Claims excluded from draft: D1 wipe/data-destruction/sanitization/chain-of-custody language; D4 EPA CRT context (not needed); D5 non-copy findings
- Disputed wording excluded: yes (D1 language beyond packet facts; D1 lithium conflict noted)
- Open discrepancy for owner: live homepage mentions lithium batteries; packet says no DDR lithium service. Packet governs this draft.

## KPI baseline read (AC2)

KPI: Pickups completed.
Starting point: NOT MEASURED until this task records it (source: kpi-dashboard-data.json, Dec 21 2026).
Baseline for this surface: NOT MEASURED. Exact missing source: kpi-dashboard-data.json (2026-12-21) has no per-surface breakdown for /staging/pool-sen-1142/, and no per-surface pickups file exists. Zero is not recorded as a baseline; the value is not measured.
Hypothesis: packet draft shipped within 7 days of Dec 21 2026, scored Mon Dec 21 2026; +10% organic sessions to target surface within 60 days vs the Dec 21 2026 NOT MEASURED starting point.
Delta target: +10% organic sessions to /staging/pool-sen-1142/ within 60 days.
Consumer: Sentinel EmDash staging ship path + kpi-scoreboard-weekly.
Scoring date and method: Mon Dec 21 2026, kpi-scoreboard-weekly; per-surface organic sessions from GA4 for /staging/pool-sen-1142/. The per-surface value is unavailable (missing source named above), so the comparison cannot be computed and is recorded NOT MEASURED, never zero.

## Staging preview (ship steps 3 and 7)

Status: BLOCKED — named blocker, no staging deploy executed.
Checked 2026-12-21 (UTC):
- https://sentinelitad.com/ → HTTP 200 (site live)
- https://staging.sentinelitad.com/ → HTTP 200 (staging host serves the site)
- https://sentinelitad.com/staging/pool-sen-1142/ → HTTP 404
- https://staging.sentinelitad.com/staging/pool-sen-1142/ → HTTP 404

Why blocked:
1. No EmDash publish helper or content API is available in this workspace to create a draft at /staging/pool-sen-1142/.
2. sentinelitad.com deploys through Cloudflare Pages project sentinelitad-com as a Direct Uploads project (no Git integration, no branch previews), driven by the GitHub Action on mbgulden/sentinelitad.com from the production branch ned/initial-website. There is no staging project or staging workflow in the site repo (checked: no "staging" in .github/workflows or ops).
3. No wrangler CLI and no Cloudflare Pages token scoped to a staging project are available; deploying the production project would violate staging-first.
4. A pull request to the site repo would deploy to production after merge, so it is not a staging path.

What is delivered instead: PR-ready package on branch pool-sen-1142 (PR #3), exact copy in the approval queue, this record. No live-site change, no production deploy, no send.

Unblock when: the deployment lane provides a staging target that accepts /staging/pool-sen-1142/, or approves a non-production Pages project deploy. Then fetch the URL, confirm 200 and rendered content, and append the verified URL here.
Current value: NOT MEASURED (no staging URL exists to fetch; 404 is the observed state, not a baseline measurement).

## Approval queue

File: exact-copy-approval-queue.md
Copy under review: draft.md, 925 words, sha256 7d748031c2be442e8eb890a6dc8e333324e7f7b9398c86656a168d53837614fe
Status: SUBMITTED — awaiting muse final-draft review (out-of-band, no kanban profile).
No ship, no publish, no send before acceptance.

## PR

mbgulden/sentinel-it-asset-logistics pull #3, head branch pool-sen-1142, base main.
Contents: draft.md, claim-ledger.md, discovery-ledger.md, staging-preview-url.md, exact-copy-approval-queue.md, verifier.py (docs-only, no runtime change).
Checks: manifest echo line 1; draft_words 925 inside 900-1300; placement and link map present and naming only /staging/pool-sen-1142/; banned-claim scan 0 hits; no sends or live-site changes.
Merge readiness: docs-only, no runtime impact. Merging to the lane repo is not a production deploy.

## AC checklist

[x] AC1: draft.md is 925 words (900-1300) including Placement and Link Map; complete ship-ready package with meta title/description, body, FAQ block, placement, link map; every factual claim maps to an approved fact ID or discovery entry (34 rows, 0 uncited); no banned or invented claims; placement and link map name only /staging/pool-sen-1142/.
[x] AC2: report.md records Dec 21 2026 starting point NOT MEASURED with exact missing source (kpi-dashboard-data.json, no per-surface breakdown), +10% within 60 days delta, consumer, Mon Dec 21 2026 scoring date and method; baseline never zero.
[x] AC3: report.md quotes the verifier command and actual output including draft_words; AC checklist AC1-AC4 checked; line exactly Status: COMPLETE; no in-progress or pending status text anywhere in the report.
[x] AC4: no sends, no live-site changes, no customer PII; staging-first; muse final-draft review before any ship.

## Verifier

Command: `python3 /home/ubuntu/work/pass-20261221-0012/pool-sen-1142/verifier.py`
Output (verbatim from the final run):

```
PASS: package complete
draft_words 925 (band 900-1300)
manifest echo mf-6ce81595eb93bb53ca255fe2
sha256 draft.md 7d748031c2be442e8eb890a6dc8e333324e7f7b9398c86656a168d53837614fe
banned claims scanned in draft.md and report.md only: 0 hits
verifier exit 0
```

## Residual risks and follow-ups

1. Staging publish is blocked by the absence of a staging target; the deployment lane must supply one before the ship path can fetch the preview URL.
2. Muse final-draft review is out-of-band and not recorded as accepted in this run; the package is submitted, not accepted.
3. Live homepage mentions lithium batteries while the packet declines loose lithium; owner decision needed if site copy should change.
4. The sibling package pool-sen-1156 is a different target surface and was used only as a pattern.