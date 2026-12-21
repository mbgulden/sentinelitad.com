# Claim Ledger: POOL-SEN-1142

Manifest: mf-6ce81595eb93bb53ca255fe2
Draft: draft.md (927 words at last count; word count re-measured in report.md)
Rule: every factual claim in draft.md maps to an approved fact ID or a discovery-ledger entry. Uncited claims fail.

## Claim rows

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
| 33 | Section is written for staging surface /staging/pool-sen-1142/ on sentinelitad.com | Site; task target surface | SEN-SITE-LIVE; task target surface |
| 34 | Link map: staging surface /staging/pool-sen-1142/, tel:+1-808-498-1125, mailto:team@sentinelitad.com; no other internal page paths linked | Contact; task target surface | SEN-PHONE; SEN-EMAIL; task target surface |

## Prohibitions reviewed and excluded from draft

| Fact ID | Prohibition | Where it would have appeared | Status in draft |
|---|---|---|---|
| SEN-NO-INSURANCE | No insurance claim; no live general liability cover; claim removed Dec 14 2026 | "fully insured", "insured pickup", "licensed and insured" | Excluded. No insurance language anywhere in draft. |
| SEN-NO-CERTIFICATION | No SOC 2, ISO 27001, PCI, pen test, or DPA language | Certification badges or claims | Excluded. No certification language. |
| SEN-NO-WIPE-OVERCLAIM | No wipe or certification claim beyond what tooling proves | "data destruction", "NIST 800-88", "certified wipe" | Excluded. No wipe, data-destruction, or sanitization language. |
| SEN-NO-TRAILER-NUMBERS | No locked-bin or trailer numbers until the trailer kit is built | "$150 trailer", "locked trailer drop" | Excluded. No trailer or bin numbers. |
| SEN-SEPARATE-BS | Sentinel is IT hardware disposal, separate from BeyondSaaS AI implementation | Blended AI implementation pitch | Excluded. No BeyondSaaS or AI implementation mention. |
| SEN-NO-SENDS | No external sends without Michael approval per wave | Outreach send copy | Excluded. Draft only; no send. |
| SEN-EMAIL-VOICE | Cold emails must not sound like AI; footer rules | Email footer in page copy | Excluded. Email rules are internal; not in page copy. |
| SEN-GOVDEALS-READONLY | GovDeals watches are read-only, never bids | Bid or watch language | Excluded. No GovDeals mention. |
| SEN-LISTING-ADDRESS | Listing address is for listings; check public display vs verification-only | Street address in public copy | Excluded from draft. Address is verification-only metadata, not public copy. |
| Topic context | Only title topic words allowed | Dental clinic framing | Used "dental clinic" only as topic context from the task title. |

## Counts

- Claim rows: 34
- Fact IDs used: SEN-OFFER-FREE-PICKUP, SEN-OFFER-RECEIPT, SEN-PRICE-SMALL-LOAD, SEN-PRICE-TRIP-FEE, SEN-PRICE-CRT, SEN-PRICE-FLAT-PANEL, SEN-LITHIUM-DECLINED, SEN-SERVICE-AREA, SEN-HOURS, SEN-PHONE, SEN-EMAIL, SEN-STRUCTURE, SEN-SOURCING-BULK, SEN-LAREDO-STORY, SEN-SITE-LIVE (15 of 25)
- Prohibitions reviewed: 10
- Uncited claims: 0

## Open discrepancy (owner decision, not resolved here)

- The live sentinelitad.com homepage says the business handles "computers and lithium batteries", while SEN-LITHIUM-DECLINED says loose lithium is declined and there is no DDR lithium service. This draft follows the packet. If the live site copy should change, that is a separate owner decision, not part of this package.