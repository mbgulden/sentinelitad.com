#!/usr/bin/env python3
"""
Homelab Resale Valuation — GRO-603
====================================

Reads ~/work/homelab/inventory.json, joins each asset to a comp-rates table
(based on prior Ned analysis + public eBay sold-comps knowledge), ranks
decommissioned/resellable items by current market value, and writes a
markdown report.

Deterministic — no network required. The comp-rates table is the canonical
truth source; refresh by updating COMP_RATES below when fresh sold-comps
data is gathered.

Usage:
    python3 valuation.py [--inventory PATH] [--out PATH] [--top N]
    python3 valuation.py --list-comps
"""
from __future__ import annotations
import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

# ---------------------------------------------------------------------------
# Canonical comp-rates table
# ---------------------------------------------------------------------------
# Keys are normalized tokens that appear in asset model strings.
# Values: (low_USD, mid_USD, high_USD, weight_lbs, notes)
#
# Source lineage:
#   - June 8 2026 Ned analysis (~/work/homelab-liquidation-analysis-2025-06-08.md)
#   - Public eBay sold-comps knowledge for enterprise IT hardware
# Update with `--refresh` flag once eBay Browse API credentials land (GRO-654).
COMP_RATES: list[dict] = [
    {
        "match": ["dl380 gen10", "dl380g10"],
        "category": "rack_server",
        "label": "HP ProLiant DL380 Gen10 (barebone)",
        "price_low": 220, "price_mid": 300, "price_high": 450,
        "weight_lbs": 32,
        "notes": "Barebone premium; +$40–60 with drive trays, +$30–50 with rails. SFF more desirable than LFF.",
    },
    {
        "match": ["dl360 gen9", "dl360g9", "proliant dl360 g9"],
        "category": "rack_server",
        "label": "HP ProLiant DL360 Gen9",
        "price_low": 80, "price_mid": 140, "price_high": 240,
        "weight_lbs": 28,
        "notes": "1U Gen9 server. Value depends heavily on CPU/RAM/trays; rails help local sale.",
    },
    {
        "match": ["r710", "poweredge r710"],
        "category": "rack_server",
        "label": "Dell PowerEdge R710",
        "price_low": 40, "price_mid": 80, "price_high": 150,
        "weight_lbs": 55,
        "notes": "Older 11th-gen homelab server. Prefer local pickup; part-out RAM/CPUs/NICs if complete unit does not move.",
    },
    {
        "match": ["t430", "poweredge t430"],
        "category": "tower_server",
        "label": "Dell PowerEdge T430",
        "price_low": 180, "price_mid": 300, "price_high": 500,
        "weight_lbs": 65,
        "notes": "Tower server has better SMB/local buyer fit than rack gear; advertise quiet office/server-room use.",
    },
    {
        "match": ["r740", "poweredge r740"],
        "category": "rack_server",
        "label": "Dell PowerEdge R740",
        "price_low": 280, "price_mid": 380, "price_high": 550,
        "weight_lbs": 30,
        "notes": "Gen14 Xeon Scalable. Strong enterprise resale market.",
    },
    {
        "match": ["r740xd"],
        "category": "rack_server",
        "label": "Dell PowerEdge R740XD",
        "price_low": 350, "price_mid": 450, "price_high": 650,
        "weight_lbs": 35,
        "notes": "Storage-dense variant commands premium over R740.",
    },
    {
        "match": ["z4 g4", "z4g4"],
        "category": "workstation",
        "label": "HP Z4 G4 Workstation",
        "price_low": 250, "price_mid": 400, "price_high": 700,
        "weight_lbs": 24,
        "notes": "Xeon W + Quadro config commands premium. Test/verify GPU before listing.",
    },
    {
        "match": ["precision t3620", "t3620", "dell 3620", "precision 3620"],
        "category": "workstation",
        "label": "Dell Precision T3620 / 3620 Workstation",
        "price_low": 80, "price_mid": 140, "price_high": 225,
        "weight_lbs": 18,
        "notes": "Steady seller. Xeon E3-v5/v6 + dedicated GPU adds $40–80.",
    },
    {
        "match": ["a100"],
        "category": "gpu",
        "label": "Nvidia A100 (40/80GB)",
        "price_low": 4500, "price_mid": 6500, "price_high": 9000,
        "weight_lbs": 3,
        "notes": "Datacenter flagship. Sells fast when listed. Verify NVLink/SXM form factor.",
    },
    {
        "match": ["nvidia a10", "tesla a10"],
        "category": "gpu",
        "label": "Nvidia A10 (24GB)",
        "price_low": 1400, "price_mid": 1800, "price_high": 2400,
        "weight_lbs": 2,
        "notes": "Datacenter inference card. Strong resale in 2024–2026 LLM boom. Verify NVLink rails included.",
    },
    {
        "match": ["rtx a4000", "nvidia a4000"],
        "category": "gpu",
        "label": "Nvidia RTX A4000 (16GB)",
        "price_low": 600, "price_mid": 750, "price_high": 950,
        "weight_lbs": 1,
        "notes": "Workstation card. Steady B2B demand.",
    },
    {
        "match": ["nvidia a5000"],
        "category": "gpu",
        "label": "Nvidia RTX A5000 (24GB)",
        "price_low": 1100, "price_mid": 1400, "price_high": 1800,
        "weight_lbs": 2,
        "notes": "Premium workstation card.",
    },
    {
        "match": ["40gb nic", "40gbe", "40g nic", "40gb networking", "connectx-3", "connectx-4", "mellanox nic", "mellanox connectx"],
        "category": "nic",
        "label": "40GbE Mellanox/Enterprise NIC",
        "price_low": 25, "price_mid": 45, "price_high": 80,
        "weight_lbs": 1,
        "notes": "Bulk lot economics: 10+ at $30 ea. Match bracket (PCIe x8/x16) to listing.",
    },
    {
        "match": ["10gb nic", "10gbe", "10g nic", "10gb fiber", "x520", "x540", "x710", "intel 10g"],
        "category": "nic",
        "label": "10GbE Fiber/Copper NIC",
        "price_low": 15, "price_mid": 30, "price_high": 60,
        "weight_lbs": 1,
        "notes": "High-volume homelab card. Sell pairs/lots with bracket notes and optics/cables separated.",
    },
    {
        "match": ["16gb fc", "16g fc", "16gb fibre channel", "16g fibre channel", "qle2672", "emulex 16g"],
        "category": "hba",
        "label": "16Gb Fibre Channel HBA",
        "price_low": 12, "price_mid": 25, "price_high": 45,
        "weight_lbs": 1,
        "notes": "Narrower buyer pool than Ethernet; bundle in lots and include full part number/port count.",
    },
    {
        "match": ["sfp+", "sfp transceiver", "10g transceiver", "16g transceiver", "qsfp+", "40g transceiver"],
        "category": "transceiver",
        "label": "SFP+/QSFP+/FC Transceiver Lot",
        "price_low": 5, "price_mid": 12, "price_high": 25,
        "weight_lbs": 1,
        "notes": "Single optics are low-dollar; lot by speed/vendor compatibility. Avoid mixed mystery lots without photos.",
    },
    {
        "match": ["mellanox switch", "sn2000", "sn2700", "sn2100"],
        "category": "switch",
        "label": "Mellanox 100G Switch (SN2000 series)",
        "price_low": 400, "price_mid": 600, "price_high": 900,
        "weight_lbs": 22,
        "notes": "Enterprise networking. Slower sale cycle (~30–60 days). Patient listings win.",
    },
    {
        "match": ["brocade 40g"],
        "category": "switch",
        "label": "Brocade 40G Switch",
        "price_low": 100, "price_mid": 180, "price_high": 280,
        "weight_lbs": 18,
        "notes": "Smaller buyer pool but steady demand.",
    },
    {
        "match": ["catalyst 2960"],
        "category": "switch",
        "label": "Cisco Catalyst 2960 (1G)",
        "price_low": 25, "price_mid": 60, "price_high": 120,
        "weight_lbs": 10,
        "notes": "End-of-life line; bulk lots move. Single-unit price soft.",
    },
    {
        "match": ["870 evo", "samsung 870"],
        "category": "ssd",
        "label": "Samsung 870 EVO SSD",
        "price_low": 25, "price_mid": 50, "price_high": 90,
        "weight_lbs": 1,
        "notes": "Consumer SATA SSD. Low dollar per unit — sell in bulk (5+ packs).",
    },
    {
        "match": ["enterprise 200gb ssd", "200gb ssd", "200 gb ssd", "s3700 200gb", "s3610 200gb"],
        "category": "ssd",
        "label": "Enterprise 200GB SATA/SAS SSD",
        "price_low": 8, "price_mid": 15, "price_high": 30,
        "weight_lbs": 1,
        "notes": "Low-capacity enterprise SSD. Sell in tested lots after sanitization; individual shipping eats margin.",
    },
    {
        "match": ["m.2 nvme", "nvme m.2", "m2 nvme", "nvme drive", "nvme ssd"],
        "category": "ssd",
        "label": "M.2 NVMe SSD",
        "price_low": 20, "price_mid": 45, "price_high": 90,
        "weight_lbs": 1,
        "notes": "Capacity/model-sensitive. Must sanitize and SMART-test; lot same capacities together.",
    },
    {
        "match": ["hgst sn200"],
        "category": "ssd",
        "label": "HGST SN200 (NVMe)",
        "price_low": 80, "price_mid": 140, "price_high": 220,
        "weight_lbs": 1,
        "notes": "Enterprise NVMe. Higher $/unit than consumer SATA.",
    },
    {
        "match": ["ddr4 ecc", "ddr4 server", "32gb ddr4"],
        "category": "ram",
        "label": "DDR4 ECC RDIMM 32GB",
        "price_low": 25, "price_mid": 40, "price_high": 65,
        "weight_lbs": 1,
        "notes": "Bulk economics: lots of 8 at $30/stick. Verify speed (2400/2666/2933).",
    },
    {
        "match": ["ddr4 16gb ecc", "16gb ddr4", "16gb server ram ddr4"],
        "category": "ram",
        "label": "DDR4 ECC RDIMM 16GB",
        "price_low": 12, "price_mid": 22, "price_high": 35,
        "weight_lbs": 1,
        "notes": "Bulk economics: lots of 16 at $18/stick.",
    },
    {
        "match": ["ddr3 16gb ecc", "16gb ddr3", "16gb server ram", "16gb rdimm"],
        "category": "ram",
        "label": "16GB Server RAM Stick",
        "price_low": 4, "price_mid": 8, "price_high": 15,
        "weight_lbs": 1,
        "notes": "Generation/speed matters. DDR3 is low-dollar; DDR4/DDR5 should use the more specific comp rows.",
    },
    {
        "match": ["hp 4k monitor", "4k hp monitor", "z27", "z27s", "z27n", "elitedisplay 4k"],
        "category": "monitor",
        "label": "HP 4K Monitor",
        "price_low": 60, "price_mid": 100, "price_high": 160,
        "weight_lbs": 16,
        "notes": "Local sale preferred. Include panel size, input ports, stand condition, and dead-pixel photo.",
    },
    {
        "match": ["smart-ups 1500", "apc 1500"],
        "category": "ups",
        "label": "APC Smart-UPS 1500VA",
        "price_low": 50, "price_mid": 90, "price_high": 150,
        "weight_lbs": 50,
        "notes": "Local pickup only — too heavy to ship economically. New batteries = full ask.",
    },
]


def normalize(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "").strip().lower())


def match_comp(asset: dict) -> dict | None:
    """Find best comp-rate entry for a given inventory asset.
    Iterates in declared order; first token match wins. So list MORE SPECIFIC
    entries before GENERIC ones (e.g. "a100" before "a10").
    """
    haystack = normalize(f"{asset.get('manufacturer','')} {asset.get('model','')}")
    if not haystack:
        return None
    for entry in COMP_RATES:
        for token in entry["match"]:
            # word-boundary match so 'a10' doesn't substring-match 'a100'
            if re.search(rf"(^|\W){re.escape(token)}($|\W)", haystack):
                return entry
    return None


def resellable(asset: dict) -> bool:
    """Decommissioned / tested_sanitized / standby assets are resellable candidates.
    Skip active (still in service), scrapped (already gone), transferred (already shipped).
    """
    s = (asset.get("ss_status") or "").lower()
    return s in {"decommissioned", "tested_sanitized", "standby"}


def estimate(asset: dict, comp: dict) -> dict:
    return {
        "asset_id": asset["asset_id"],
        "manufacturer": asset.get("manufacturer", ""),
        "model": asset.get("model", ""),
        "category": comp["category"],
        "label": comp["label"],
        "price_low": comp["price_low"],
        "price_mid": comp["price_mid"],
        "price_high": comp["price_high"],
        "weight_lbs": comp["weight_lbs"],
        "notes": comp["notes"],
        "ss_status": asset.get("ss_status", ""),
        "ss_location": asset.get("ss_location", ""),
    }


def render_comp_table() -> str:
    """Return a deterministic Markdown table of supported comp-rate classes."""
    lines = [
        "| Category | Label | Low | Mid | High | Match tokens |",
        "|---|---|---:|---:|---:|---|",
    ]
    for entry in COMP_RATES:
        tokens = ", ".join(f"`{token}`" for token in entry["match"])
        lines.append(
            f"| {entry['category']} | {entry['label']} | "
            f"${entry['price_low']:,} | ${entry['price_mid']:,} | ${entry['price_high']:,} | {tokens} |"
        )
    return "\n".join(lines)


def render_markdown(rows: list[dict], top_n: int, unmatched: list[dict]) -> str:
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    rows_sorted = sorted(rows, key=lambda r: r["price_mid"], reverse=True)
    top = rows_sorted[:top_n]
    sum_top_low = sum(r["price_low"] for r in top)
    sum_top_mid = sum(r["price_mid"] for r in top)
    sum_top_high = sum(r["price_high"] for r in top)
    sum_all_mid = sum(r["price_mid"] for r in rows_sorted)

    lines: list[str] = []
    lines.append("# SIAL Resale Inventory Valuation")
    lines.append("")
    lines.append(f"**Generated:** {now}")
    lines.append(f"**Source:** `~/work/homelab/inventory.json`")
    lines.append(f"**Linear issue:** [GRO-603](https://linear.app/growthwebdev/issue/GRO-603)")
    lines.append(f"**Generator:** `sentinel-it-asset-logistics/ops/valuation.py`")
    lines.append("")
    lines.append("> Valuation methodology: deterministic comp-rates table (see script header) joined to")
    lines.append("> decommissioned/standby assets from homelab inventory. No network calls; refresh")
    lines.append("> the table once eBay Browse API credentials are configured (GRO-654).")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Executive Summary")
    lines.append("")
    lines.append(f"- **Top {top_n} total estimated value:** ${sum_top_mid:,} (range ${sum_top_low:,}–${sum_top_high:,})")
    lines.append(f"- **All resellable items (n={len(rows_sorted)}):** ${sum_all_mid:,} mid-case")
    if top:
        lines.append(f"- **Highest-value single item:** {top[0]['label']} (asset {top[0]['asset_id']}, ${top[0]['price_mid']:,})")
    else:
        lines.append("- **Highest-value single item:** none matched")
    if unmatched:
        lines.append(f"- **Unmatched items:** {len(unmatched)} (need comp-rate additions; see Appendix)")
    lines.append("")
    lines.append("---")
    lines.append("")
    effective_n = min(top_n, len(rows_sorted))
    if effective_n < top_n:
        lines.append(f"## Top {effective_n} Resale Items (only {effective_n} matched; requested top {top_n})")
    else:
        lines.append(f"## Top {effective_n} Resale Items (ranked by mid-case market value)")
    lines.append("")
    lines.append("| # | Asset | Item | Status | Low | Mid | High | Weight | Location |")
    lines.append("|---|-------|------|--------|----:|----:|-----:|-------:|----------|")
    for i, r in enumerate(top, 1):
        lines.append(
            f"| {i} | `{r['asset_id']}` | {r['label']} | {r['ss_status']} | "
            f"${r['price_low']:,} | ${r['price_mid']:,} | ${r['price_high']:,} | "
            f"{r['weight_lbs']} lbs | {r['ss_location']} |"
        )
    if len(top) < top_n:
        lines.append(f"| — | _only {len(top)} resellable item(s) matched in current inventory_ | | | | | | | |")
    lines.append("")
    lines.append("### Detail Notes (per item)")
    lines.append("")
    for i, r in enumerate(top, 1):
        lines.append(f"**{i}. {r['label']}** (asset `{r['asset_id']}`)")
        lines.append("")
        lines.append(f"- Comp source: {r['notes']}")
        lines.append(f"- Status: {r['ss_status']} (location: {r['ss_location']})")
        lines.append(f"- Estimated value range: ${r['price_low']:,}–${r['price_high']:,} (mid ${r['price_mid']:,})")
        lines.append(f"- Shipping weight: {r['weight_lbs']} lbs")
        lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Recommended Listing Sequence")
    lines.append("")
    lines.append("Per `hardware-flip-protocol` priority order: highest dollar first, easiest to ship,")
    lines.append("most-recent comps as confidence anchor.")
    lines.append("")
    for i, r in enumerate(top, 1):
        ship = "local pickup only" if r["weight_lbs"] >= 40 else f"~{r['weight_lbs']} lbs — calculated shipping"
        lines.append(f"{i}. **{r['label']}** (asset `{r['asset_id']}`) — list at ${r['price_mid']:,} BIN; {ship}")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Risk Notes")
    lines.append("")
    lines.append("- eBay fees: ~13.25% of sale + $0.30. Factor into BIN pricing.")
    lines.append("- High-value electronics: ship to confirmed addresses, signature required.")
    lines.append("- Heavy items (>= 30 lbs): double-box or use instapak to mitigate damage claims.")
    lines.append("- SSDs / storage media: confirm sanitization complete; ship only tested_sanitized units.")
    lines.append("- Network gear: test/working guarantee materially improves sell-through (vs 'for parts').")
    lines.append("")
    if unmatched:
        lines.append("---")
        lines.append("")
        lines.append("## Appendix: Unmatched Inventory Items")
        lines.append("")
        lines.append("These items are in resellable status but the comp-rates table has no entry. Either")
        lines.append("add comp data, or skip these items when sequencing listings.")
        lines.append("")
        lines.append("| Asset | Manufacturer | Model | Status | Location |")
        lines.append("|-------|--------------|-------|--------|----------|")
        for a in unmatched:
            lines.append(
                f"| `{a['asset_id']}` | {a.get('manufacturer','')} | {a.get('model','')} | "
                f"{a.get('ss_status','')} | {a.get('ss_location','')} |"
            )
        lines.append("")
    lines.append("---")
    lines.append("")
    lines.append(f"*Generated by Ned (autonomous task loop) — issue GRO-603.*")
    lines.append("")
    return "\n".join(lines)


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(description="Valuation tool for homelab resale inventory (GRO-603).")
    p.add_argument(
        "--inventory",
        default=str(Path.home() / "work" / "homelab" / "inventory.json"),
        help="Path to homelab inventory.json",
    )
    p.add_argument(
        "--out",
        default=str(Path.home() / "work" / "sentinel-it-asset-logistics" / "docs" / "sial-resale-inventory.md"),
        help="Output markdown path",
    )
    p.add_argument("--top", type=int, default=5, help="How many top items to feature (default: 5)")
    p.add_argument(
        "--list-comps",
        action="store_true",
        help="Print supported comp-rate classes and exit without reading inventory",
    )
    args = p.parse_args(argv)

    if args.list_comps:
        print(render_comp_table())
        return 0

    inv_path = Path(args.inventory)
    if not inv_path.exists():
        print(f"ERROR: inventory not found: {inv_path}", file=sys.stderr)
        return 2

    try:
        inventory = json.loads(inv_path.read_text())
    except Exception as e:
        print(f"ERROR: could not parse {inv_path}: {e}", file=sys.stderr)
        return 2

    if not isinstance(inventory, list):
        print(f"ERROR: inventory should be a JSON array; got {type(inventory).__name__}", file=sys.stderr)
        return 2

    rows: list[dict] = []
    unmatched: list[dict] = []
    for asset in inventory:
        if not resellable(asset):
            continue
        comp = match_comp(asset)
        if comp is None:
            unmatched.append(asset)
            continue
        rows.append(estimate(asset, comp))

    md = render_markdown(rows, args.top, unmatched)

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(md)
    print(f"[valuation] wrote {out_path} ({len(md)} bytes)")
    print(f"[valuation] matched={len(rows)} unmatched={len(unmatched)} top_n={args.top}")
    rows_sorted = sorted(rows, key=lambda r: r["price_mid"], reverse=True)
    for i, r in enumerate(rows_sorted[:args.top], 1):
        print(f"[valuation] #{i} {r['asset_id']:14s} {r['label']:42s} ${r['price_mid']:,}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))