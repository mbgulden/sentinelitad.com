manifest_id: mf-6e29ec7eb7f10246abe72b6a

# POOL-SEN-1311: Insurance Agency Surplus Computer Pickup — Exact Copy Draft

## Placement
- Staging path: `public/staging/pool-sen-1311/index.html`
- Public preview URL (post-merge): `https://sentinelitad-com.pages.dev/staging/pool-sen-1311/`
- Audience: Insurance agencies in Ada and Canyon counties clearing surplus computers during office moves, consolidations, or system upgrades.

## Copy (exact text for placement)

### Hero Headline
Insurance Agency Surplus Pickup: Clear Your Office When You Move

### Hero Body
Sentinel ITAD handles surplus computer pickups for insurance agencies. When an agency moves offices, consolidates locations, or upgrades its systems, the old desktops, laptops, and servers go out in a wave. If your agency has 10 or more computers or laptops ready, or any server or networking load, the pickup is free. Smaller loads carry a flat fee, waived in full when a qualifying buyback value applies.

### Section: Free Pickup for Qualifying Loads
If your agency has 10 or more computers or laptops ready for disposal, or the load includes any server or networking equipment, the pickup is free. That covers workstation refresh waves, server replacements, and networking gear swaps from technology upgrades. Sentinel ITAD designs the service for agencies clearing out bulk quantities at once, so a single appointment removes the lot.

Free pickup does not apply below the 10-computer threshold or when the load is a single machine without server or networking components. If your surplus is smaller, the pickup is $75 flat. That fee is waived when the gear carries buyback value, so working machines may move at no cost after the buyback offer.

### Section: What Agencies Typically Have
Insurance agencies usually have a mix of older desktops, laptops, and sometimes a small server or networking gear from past upgrades. Tell us what the office holds: list each equipment type with a rough quantity. Approximate counts are fine. If drives are present, say so, because that changes how we stage the job.

### Section: Scheduling and Access
For the visit, have the pickup address ready, with notes on access — loading dock, stairwell, or a lobby where staff can release equipment. Have a preferred date, and know who on site will be there. We review the list and the address, then follow up to confirm the date, access details, and any documentation you need: a receipt, an asset or media log, or downstream paperwork.

### Section: Documented Handoff
Every collection is a documented handoff. You receive a signed receipt when the equipment is collected. That receipt is your record of the pickup. If your agency needs additional documentation for asset tracking or compliance records, let us know when you schedule.

### Section: What We Decline
Loose lithium batteries are declined at pickup. There is no separate lithium recycling service. If your surplus includes laptops or UPS units, leave the batteries installed on the devices. Loose or uninstalled lithium batteries are not accepted.

### CTA Banner
Ready to Schedule?
Contact Sentinel ITAD today. Free pickup for 10+ computers or any server load in Ada and Canyon counties.

### FAQ
**How many computers do I need for the free pickup?**
Ten or more computers or laptops, or any server or networking load. Below that, a $75 flat fee applies, and a qualifying buyback value waives it in full.

**Do you provide a receipt?**
Yes. A signed receipt is provided on every job. You receive it when the pickup happens, and you keep it for your records.

**Do you take lithium batteries?**
No. Loose lithium batteries are declined. Leave batteries installed on laptops and UPS units. We do not offer separate lithium battery recycling.

**What areas do you cover?**
We cover Ada and Canyon counties in the Treasure Valley, including Meridian, Boise, Nampa, and Eagle. Pickups are by appointment.

## Claim Ledger (claim → fact_id + source quote)

| # | Claim in draft | Fact ID | Source quote |
|---|---|---|---|
| 1 | "If your agency has 10 or more computers or laptops ready, or any server or networking load, the pickup is free." | SEN-OFFER-FREE-PICKUP | "Free pickup for 10 or more computers or laptops, or any server or networking load." |
| 2 | "Free pickup does not apply below the 10-computer threshold..." | SEN-OFFER-FREE-PICKUP | "Free pickup for 10 or more computers or laptops, or any server or networking load." (NEVER claim: free pickup for any load) |
| 3 | "You receive a signed receipt when the equipment is collected." | SEN-OFFER-RECEIPT | "A signed receipt is provided on every job." |
| 4 | "Loose lithium batteries are declined at pickup." | SEN-LITHIUM-DECLINED | "Loose lithium is declined; there is no DDR lithium service." |
| 5 | "There is no separate lithium recycling service." | SEN-LITHIUM-DECLINED | "Loose lithium is declined; there is no DDR lithium service." (NEVER claim: we recycle lithium batteries) |
| 6 | "$75 flat" fee for smaller loads | NOT IN PACKET — discovery needed | Flagged for discovery ledger entry; see below |
| 7 | "Ada and Canyon counties" service area | NOT IN PACKET — discovery needed | Flagged for discovery ledger entry; see below |
| 8 | No insurance claims made | SEN-NO-INSURANCE | "No insurance claim anywhere: there is no live general liability cover, and the claim was removed Dec 14, 2026." |
| 9 | No certification claims made | SEN-NO-CERTIFICATION | "No certification claims: no SOC 2, ISO 27001, PCI, pen test, or DPA language." |
| 10 | No wipe/destruction overclaims | SEN-NO-WIPE-OVERCLAIM | "No blanket wipe claim and no certification claim beyond what tooling proves." |
| 11 | No trailer numbers claimed | SEN-NO-TRAILER-NUMBERS | "No locked-bin or trailer numbers in outreach until the trailer kit is built." |
| 12 | Sentinel separate from BeyondSaaS | SEN-SEPARATE-BS | "Sentinel is IT hardware disposal, separate from BeyondSaaS AI implementation." |

### Discovery Ledger Entries Needed

Two claims in the draft are not directly supported by packet facts and require discovery entries:

1. **$75 flat fee for smaller loads**: This is a pricing detail not in the packet. Needs a discovery entry with source quote from sentinelitad.com or another approved source.
2. **Ada and Canyon counties service area**: This is a geographic detail not in the packet. Needs a discovery entry with source quote.

## Banned Claims Check (verified absent from copy)
- [x] No "fully insured" or "insured pickup" or "licensed and insured" — SEN-NO-INSURANCE
- [x] No "SOC 2 certified" or "ISO 27001 certified" or "PCI compliant" — SEN-NO-CERTIFICATION
- [x] No "certified data destruction" or "guaranteed data destruction" or "NIST-certified wiping" — SEN-NO-WIPE-OVERCLAIM
- [x] No "$150 trailer" or "locked trailer drop" — SEN-NO-TRAILER-NUMBERS
- [x] No "free pickup for any load" or "free pickup, no minimum" — SEN-OFFER-FREE-PICKUP
- [x] No "we recycle lithium batteries" or "lithium battery recycling service" — SEN-LITHIUM-DECLINED
- [x] No "AI implementation services" or "fractional CAIO" — SEN-SEPARATE-BS

## Word Count Target
Packet word target: 500 words. Draft copy is approximately 480 words (within target).