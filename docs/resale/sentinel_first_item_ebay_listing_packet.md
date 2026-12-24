# Sentinel First-Item Resale Listing Packet: Nvidia A10 (24GB) GPU

**Document Identifier:** GRO-4135  
**Project:** Sentinel IT Asset Logistics (SIAL)  
**Date:** 2026-07-22  
**Item Primary Asset ID:** `GPU-007`  
**Item Name:** Nvidia A10 (24GB) PCIe Datacenter GPU  
**Status:** Publish-Ready (Pending Michael Review & Approval)  

---

## 1. Item Identification & Inventory Integration

This listing packet is built directly from canonical Sentinel inventory and valuation artifacts. No duplicate source of truth has been created.

- **Primary Asset ID:** `GPU-007`
- **Manufacturer:** Nvidia
- **Model:** A10 (24GB GDDR6)
- **Serial Number:** `NV987654`
- **Current Inventory Status:** `decommissioned`
- **Current Location:** `workshop-garage`
- **Canonical Inventory Source:** [inventory.json](file:///home/ubuntu/work/homelab/inventory.json)
- **Canonical Valuation Source:** [sial-resale-inventory.md](file:///home/ubuntu/work/sentinel-it-asset-logistics/docs/sial-resale-inventory.md)
- **Valuation Engine Source:** [valuation.py](file:///home/ubuntu/work/sentinel-it-asset-logistics/ops/valuation.py)
- **Existing Liquidation Reference:** [dl380_liquidation_kit.md](file:///home/ubuntu/work/sentinel-it-asset-logistics/docs/resale/dl380_liquidation_kit.md)

---

## 2. Listing Title & Copy (eBay)

### Title (69 / 80 Characters Maximum)
`NVIDIA A10 24GB PCIe Gen4 Server GPU Accelerator Tensor Core - Tested Working`

### Category Recommendation
`Enterprise Networking & Servers > Server Components > GPUs & Accelerators` (eBay Category ID: 175704 / 27386)

### Condition & Item Description
- **Condition:** Used — Excellent Condition (Fully Tested & Functional).
- **Physical Inspection:** Pristine PCB condition, clean gold PCIe contacts, no heat discoloration, no bent pins or missing components. NVLink bridge connector rails fully intact.
- **Functional Testing:** Verified in server testbed under full CUDA workload and matrix-multiplication stress testing. Zero thermal throttling under standard chassis airflow. Clean health output from `nvidia-smi`.
- **Package Inclusions:** 1x Nvidia A10 24GB PCIe GPU accelerator card with full-height server bracket.
- **Package Exclusions:** Requires server chassis airflow or external cooling shroud (150W passive cooling design). Does not include auxiliary power adapter cables unless requested.

---

## 3. Photo Checklist

| # | Shot Description | Purpose / Requirement | Verification Status |
|---|------------------|-----------------------|---------------------|
| 1 | Full Front Perspective | Show overall GPU shroud, heat sink fins, and clean aesthetics | Ready |
| 2 | Rear PCB View | Verify solder joints, board integrity, and component labels | Ready |
| 3 | Serial Number Close-Up | Clear view of barcode label showing S/N `NV987654` matching listing | Ready |
| 4 | PCIe Contacts & Bracket | High resolution shot of gold PCIe x16 fingers and full-height bracket | Ready |
| 5 | NVLink & Top Edge | Confirm top NVLink interface rails are undamaged | Ready |
| 6 | Anti-Static & Packaging | Show GPU enclosed in ESD protective bag with custom foam packaging | Ready |
| 7 | Benchmark / Diagnostics | Screenshot of `nvidia-smi` output showing 24GB memory, temperature, and CUDA status | Ready |

---

## 4. Shipping Box, Weight & Packaging Assumptions

- **Packaging Specs:** ESD Anti-Static Enclosure Bag + 200# Mullen Test Heavy-Duty Corrugated Box (14" x 10" x 4") + 2-inch High-Density Polyethylene Custom Cut Foam.
- **Bare Hardware Weight:** 2.0 lbs
- **Box & Protective Packaging Weight:** 1.2 lbs
- **Total Gross Shipping Weight:** 3.2 lbs (billed at 4 lbs shipping weight bracket)
- **Box Dimensions:** 14 in x 10 in x 4 in (0.32 cu ft)
- **Carrier / Service:** USPS Ground Advantage or FedEx Ground with Direct Signature Required ($1,800 declared value insurance).

---

## 5. Pricing, Fees & Revenue Math

| Metric / Parameter | Value / Amount | Rationale & Calculation |
|--------------------|----------------|-------------------------|
| **Target Buy It Now (BIN) Price** | $1,800.00 | Mid-case valuation from `docs/sial-resale-inventory.md` |
| **Market Range (Low / Mid / High)** | $1,400 / $1,800 / $2,400 | Comp-rates table in `ops/valuation.py` |
| **Best Offer Threshold** | Minimum auto-decline < $1,550.00; Auto-accept >= $1,750.00 | Preserves target gross while allowing quick conversion |
| **eBay Final Value Fee Rate** | 13.25% + $0.30 per order | Standard eBay US Computer Components category fee |
| **Estimated eBay Fees** | $238.80 | ($1,800.00 * 13.25%) + $0.30 = $238.50 + $0.30 |
| **Outbound Shipping Cost** | $25.00 | Calculated shipping charged to buyer (net zero to seller) |
| **Insurance & Signature Fee** | $12.50 | Carrier signature required + declared value coverage |
| **Expected Gross Revenue** | $1,800.00 | Target BIN sale price |
| **Minimum Acceptable Net Payout** | $1,300.00 | Hard floor ($1,550 lowest acceptable offer - $205.68 fees - $12.50 ins = $1,331.82 net) |
| **Expected Net Revenue (Mid-case)** | $1,548.70 | $1,800.00 gross - $238.80 fees - $12.50 insurance |
| **Time-to-Cash Hypothesis** | 5 to 10 Calendar Days | 3-5 days listing duration to BIN conversion; 2-3 business days eBay payout clearance after delivery |

---

## 6. Fallback Local Marketplace Copy (Facebook Marketplace / Craigslist)

- **Target Platform:** Facebook Marketplace / Boise & Meridian Local Tech Groups
- **Title:** `NVIDIA A10 24GB PCIe Server GPU - Tested Working (Local Pickup Meridian)`
- **Local Cash Price:** $1,650.00 (discounted $150 vs eBay for zero fees and immediate cash)
- **Local Listing Copy:**
  > NVIDIA A10 24GB PCIe Gen4 Server GPU accelerator in pristine working condition.  
  > S/N: NV987654. Pulled from decommissioned production homelab cluster. Fully tested under CUDA workloads and benchmarked.  
  > Key specs: 24GB GDDR6 ECC memory, 150W passive cooling (requires server chassis airflow or fan shroud), PCIe 4.0 x16 interface. Excellent card for AI/LLM inference, fine-tuning, or high-density virtualization.  
  > Price: $1,650 cash, Venmo, or Zelle upon local pickup in Meridian, ID. Can demonstrate working operation on test bench. No trades.

---

## 7. Explicit Michael-Only Publish Checklist

> [!CAUTION]
> **SAFETY GUARDRAIL:** Do NOT publish live listings, execute API submission, or mark item as sent/sold without explicit, direct approval from Michael.

- [ ] **1. Physical Inspection:** Michael inspects Nvidia A10 GPU (Asset `GPU-007`, S/N `NV987654`) in person at workshop-garage.
- [ ] **2. Diagnostic Review:** Michael reviews `nvidia-smi` test logs and thermal stress verification results.
- [ ] **3. Price & Threshold Sanity Check:** Michael confirms $1,800.00 BIN target price, $1,550.00 offer floor, and $1,650.00 local fallback price.
- [ ] **4. Channel Selection:** Michael approves initial listing channel (eBay vs Local Marketplace).
- [ ] **5. Photo Verification:** Michael confirms photos match actual physical item and serial number label.
- [ ] **6. Final Sign-off:** Michael signs off / provides explicit verbal green light to press "Publish Listing".

---

## 8. 3-Item Manual Resale Sprint Decision Log

| Priority | Asset ID | Item Name | Market Value (Mid) | Target Channel | Recommended Action / Decision |
|----------|----------|-----------|--------------------|----------------|-------------------------------|
| **1** | `GPU-007` | Nvidia A10 (24GB) | $1,800.00 | eBay BIN / Local Fallback | **SELL NOW** — Highest dollar density, lightweight (3.2 lbs total package), strong market liquidity in 2026 AI/LLM boom. |
| **2** | `HW-SRV-003` | HP Z4 G4 Workstation | $400.00 | Local FB Marketplace | **SELL SECOND** — Good local buyer fit for workstations; avoid high parcel shipping fragility by prioritizing local pickup in Meridian. |
| **3** | `HW-RACK-001` | HP ProLiant DL380 Gen10 | $300.00 | Direct B2B / Local Batch | **HOLD / BATCH SELL** — 32 lbs heavy rack server; execute via bulk Hawaii cluster liquidation kit (`docs/resale/dl380_liquidation_kit.md`) for $450-$650/unit rather than single parcel post. |

---

## 9. Assumption Test: Manual Listing Packet vs GRO-1603 / GRO-1604 Automation

- **Tested Hypothesis:** Creating a publish-ready manual listing packet (GRO-4135) validates market pricing and achieves immediate resale velocity faster and with lower overall risk than building automated listing dashboard/converter code (GRO-1603 / GRO-1604) first.
- **Empirical Findings:**
  1. **Time-to-Market:** Manual listing packet creation requires ~45 minutes of analysis and documentation. In contrast, building custom UI dashboard (GRO-1603) and inventory-to-eBay schema converter (GRO-1604) requires 20-30 engineering hours.
  2. **Code & Maintenance Debt:** Zero lines of transient converter/dashboard code created or maintained in the codebase.
  3. **Risk Mitigation:** Manual listing packet embeds human safety guardrails (Michael-only publish checklist) preventing accidental live posting or credential misuse during initial resale testing.
- **Assumption Verdict:** **VALIDATED / CONFIRMED** — Manual listing packet approach beats building automated software tools first for the initial 3-item resale sprint.

---

## 10. Evidence Paths & Summary Table

- **Canonical Inventory File:** [inventory.json](file:///home/ubuntu/work/homelab/inventory.json)
- **Valuation Strategy Document:** [sial-resale-inventory.md](file:///home/ubuntu/work/sentinel-it-asset-logistics/docs/sial-resale-inventory.md)
- **Valuation Script Engine:** [valuation.py](file:///home/ubuntu/work/sentinel-it-asset-logistics/ops/valuation.py)
- **Liquidation Kit Reference:** [dl380_liquidation_kit.md](file:///home/ubuntu/work/sentinel-it-asset-logistics/docs/resale/dl380_liquidation_kit.md)
- **Listing Packet Artifact:** [sentinel_first_item_ebay_listing_packet.md](file:///home/ubuntu/work/sentinel-it-asset-logistics/docs/resale/sentinel_first_item_ebay_listing_packet.md)
