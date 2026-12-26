# POOL-SEN-1387 Claim Ledger

Manifest ID: mf-2735879e1afeb40c4130fb2c

## Approved Facts Used

| Claim | Fact ID | Source Quote |
|-------|---------|--------------|
| Free pickup for 10+ computers/laptops or any server or networking load | SEN-OFFER-FREE-PICKUP | "Free pickup for 10 or more computers or laptops, or any server or networking load." |
| Signed receipt on every job | SEN-OFFER-RECEIPT | "A signed receipt is provided on every job." |
| Service area is Ada and Canyon counties in the Treasure Valley | SEN-SERVICE-AREA | "The service area is Ada and Canyon counties in the Treasure Valley." |
| Hours are by appointment | SEN-HOURS | "Hours are by appointment." |
| Public phone is +1-808-498-1125 | SEN-PHONE | "The public phone is +1-808-498-1125." |
| Public email is team@sentinelitad.com | SEN-EMAIL | "The public email is team@sentinelitad.com." |
| Free secure disposal is documented at collection with a signed receipt | SEN-FREE-SECURE-DISPOSAL | "Free secure disposal is documented at collection with a signed receipt. Sentinel keeps watch over the customer's best interests and makes collection seamless and clear." |

## Prohibition Facts Honored by Omission

| Fact ID | Constraint | Implementation |
|---------|------------|----------------|
| SEN-NO-INSURANCE | No insurance claim anywhere | No insurance claims on page |
| SEN-NO-CERTIFICATION | No SOC 2, ISO 27001, PCI, pen test, or DPA language | No certification claims on page |
| SEN-NO-WIPE-OVERCLAIM | No blanket wipe claim and no certification claim beyond what tooling proves | No wipe overclaims on page |
| SEN-NO-TRAILER-NUMBERS | No locked-bin or trailer numbers in outreach | No trailer numbers on page |

## Verification

- ✓ All 7 claims map to approved fact IDs
- ✓ All 4 prohibition facts honored by omission
- ✓ No disputed facts claimed
- ✓ Exact copy "Sentinel university department surplus computer pickup" present in H1
- ✓ All CTAs tracked with UTM parameters
- ✓ Page committed to branch ned/pool-sen-1387-university-outcome
