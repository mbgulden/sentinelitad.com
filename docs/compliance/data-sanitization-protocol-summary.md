# Sentinel ITAD — Data Sanitization Protocol Summary

**Source:** Google Drive document `Sentinel IT: ITAD Data Sanitization & Hardware Disposal Protocol...`
**Drive file ID:** `17mABX7He200snfnoCiR-CVOJ_XZvwcpo6u6ja8E6vZk`
**Canonical repo summary created:** 2026-07-08
**Status:** summarized, not raw-export mirrored

## Purpose

This source document defines the desired future operating standard for a mobile ITAD data-sanitization workflow. It is useful as a requirements baseline, but it is **not evidence that Sentinel currently has all tooling, insurance, certificates, or portal automation operational**.

## Media handling matrix

| Media | Draft standard | Mechanism | Expected destination |
|---|---|---|---|
| NVMe U.2/U.3/M.2 | NIST 800-88 Purge | Cryptographic erase / media encryption key destruction | High-value resale where supported |
| SATA/SAS SSD | NIST 800-88 Purge | ATA Secure Erase / firmware sanitize | High/mid-value resale |
| SATA/SAS HDD | NIST 800-88 Clear | 1-pass zero-fill plus verification | Mid/low-value resale |
| Failed/frozen drives | NIST 800-88 Destroy | Physical crushing/shredding/drilling when software cannot communicate | E-waste scrap |

## Certificate requirements

A real Certificate of Sanitization / Disposition should include, at minimum:

- timestamp
- job/client identifier
- location or custody event location
- drive manufacturer
- model
- firmware version when available
- serial number / WWID
- sanitization method
- NIST 800-88 category applied: Clear, Purge, or Destroy
- verification result
- technician/operator
- exception/failure notes
- digital signature or hash of the certificate artifact

## Verification requirements

The source doc correctly warns that “trust” is not a data-security strategy. Sentinel should not rely on “command completed” as proof. Required verification behavior:

- For erase/wipe jobs, perform a verification pass.
- For zero-fill, sampled sectors must read back as zeros.
- For cryptographic erase/sanitize, software should confirm the command completed successfully and record device-level evidence where available.
- For failed media, document why software sanitization was impossible and route to physical destruction.

## Mobile lab requirements

The target mobile-lab stack described in the source doc includes:

- short-depth 2U server or workstation with enough PCIe lanes
- enterprise sanitization software such as Blancco, BitRaser, KillDisk Industrial, or an equivalent auditable stack
- NVMe hot-swap / PCIe switch / U.2-U.3-M.2 support
- SAS HBA and external SAS JBOD for bulk SATA/SAS drives
- heavy-duty anti-static cart or mobile half-rack
- pure sine wave UPS / LiFePO4 power station
- barcode scanner for asset tags and serials
- Zebra-style label printer for tamper-evident sanitized labels
- portable crusher/drill/destruction fallback for failed media

## Overlooked but critical controls

The source doc’s strongest warning section is operational risk:

1. **ESD protection**
   - M.2/U.2/U.3 drives are easy to damage.
   - Use grounded mat and wrist strap.

2. **Insurance**
   - Cyber liability and E&O are not optional for serious compliance-heavy work.
   - Do not pitch enterprise-grade legal defensibility without coverage.

3. **Client portal / transparency**
   - Future portal should let a client see job status and retrieve certificates.
   - This can start as a controlled Synology Drive share, but should be standardized.

## Current implementation gap

Current Michael-provided operating state:

- hot-swap servers exist and can become wiping stations
- SATA/NVMe wiping tooling is **not installed/configured yet**
- certificate automation is not live
- serial logging/asset tracker is not yet standardized
- insurance/compliance posture is not complete

Therefore: market the current state as **secure asset recovery with responsible handling**, and reserve stronger claims like “certified data destruction,” “R2v3,” “NAID,” or “legally defensible sanitization certificates” until tooling + insurance + partner certificates are actually in place. Boring, but lawsuits are boring with invoices.

## Implementation next steps

1. Pick initial wiping toolchain for the garage lab.
2. Define a CSV/SQLite asset + drive log schema.
3. Build certificate template from the fields above.
4. Test with non-client drives and record sample certificates.
5. Define exception path for failed/frozen drives.
6. Identify downstream partner certificate intake process.
7. Only then publish stronger data-destruction claims on the site/PDF.
