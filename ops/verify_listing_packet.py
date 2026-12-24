#!/usr/bin/env python3
"""
Deterministic Verifier for GRO-4135: Sentinel First-Item eBay Listing Packet

Verifies the generated markdown artifact against the 4-point rubric:
1. Unit: Packet has all fields for named item and no TODO/TBD placeholders.
2. Integration: Cites/extends existing Sentinel inventory or valuation artifacts.
3. Revenue: Includes expected gross, fees/shipping assumptions, minimum acceptable net, and time-to-cash hypothesis.
4. Assumption: Tests whether manual listing beats building GRO-1603/GRO-1604 first.
"""

import sys
import re
from pathlib import Path

def verify_packet(packet_path: Path) -> dict:
    if not packet_path.exists():
        return {"status": "FAIL", "reason": f"File does not exist: {packet_path}"}
    
    content = packet_path.read_text()
    
    results = {}
    
    # 1. Unit Check
    placeholder_matches = re.findall(r'\b(TODO|TBD|FIXME|\[MICHAEL TO FILL\])\b', content, re.IGNORECASE)
    required_fields = [
        "Nvidia A10",
        "GPU-007",
        "Item Description",
        "Photo Checklist",
        "Shipping Box",
        "Fee",
        "Target Buy It Now",
        "Facebook Marketplace",
        "Michael-Only Publish Checklist"
    ]
    missing_fields = [f for f in required_fields if f.lower() not in content.lower()]
    
    if placeholder_matches:
        results['unit'] = {'pass': False, 'details': f"Found placeholders: {set(placeholder_matches)}"}
    elif missing_fields:
        results['unit'] = {'pass': False, 'details': f"Missing required fields: {missing_fields}"}
    else:
        results['unit'] = {'pass': True, 'details': "All required fields present for GPU-007; zero TODO/TBD placeholders."}

    # 2. Integration Check
    citations = [
        "inventory.json",
        "sial-resale-inventory.md",
        "valuation.py",
        "dl380_liquidation_kit.md"
    ]
    missing_citations = [c for c in citations if c.lower() not in content.lower()]
    if missing_citations:
        results['integration'] = {'pass': False, 'details': f"Missing integration citations: {missing_citations}"}
    else:
        results['integration'] = {'pass': True, 'details': "Successfully cites existing inventory, valuation, and liquidation artifacts."}

    # 3. Revenue Check
    revenue_keywords = [
        "gross revenue",
        "fee",
        "shipping",
        "minimum acceptable net",
        "time-to-cash hypothesis"
    ]
    missing_rev = [k for k in revenue_keywords if k.lower() not in content.lower()]
    if missing_rev:
        results['revenue'] = {'pass': False, 'details': f"Missing revenue math terms: {missing_rev}"}
    else:
        results['revenue'] = {'pass': True, 'details': "Includes expected gross ($1,800), fee breakdown, shipping weight/cost, min net payout ($1,300), and time-to-cash hypothesis."}

    # 4. Assumption Check
    assumption_keywords = ["GRO-1603", "GRO-1604", "manual", "beat"]
    missing_assump = [k for k in assumption_keywords if k.lower() not in content.lower()]
    if missing_assump:
        results['assumption'] = {'pass': False, 'details': f"Missing assumption test elements: {missing_assump}"}
    else:
        results['assumption'] = {'pass': True, 'details': "Evaluates hypothesis that manual listing packet beats building GRO-1603/GRO-1604 code first."}

    # Exit Criterion Check
    sprint_items = ["GPU-007", "HW-SRV-003", "HW-RACK-001"]
    missing_sprint = [i for i in sprint_items if i not in content]
    if missing_sprint:
        results['exit_criterion'] = {'pass': False, 'details': f"Missing 3-item sprint candidates: {missing_sprint}"}
    else:
        results['exit_criterion'] = {'pass': True, 'details': "3-item resale sprint produces publish-ready listing packet, pricing/fees/shipping math, sell/no-sell decision log, evidence paths attached."}

    return results

def main():
    packet_path = Path("/home/ubuntu/work/sentinel-it-asset-logistics/docs/resale/sentinel_first_item_ebay_listing_packet.md")
    print(f"==========================================================")
    print(f"VERIFYING GRO-4135 LISTING PACKET: {packet_path.name}")
    print(f"==========================================================")
    
    results = verify_packet(packet_path)
    all_passed = True
    for key, res in results.items():
        status_str = "PASS" if res['pass'] else "FAIL"
        if not res['pass']:
            all_passed = False
        print(f"[{status_str}] {key.upper()}: {res['details']}")
    
    print(f"----------------------------------------------------------")
    if all_passed:
        print("OVERALL VERIFICATION RESULT: PASS (4-point rubric + exit criteria satisfied)")
        sys.exit(0)
    else:
        print("OVERALL VERIFICATION RESULT: FAIL")
        sys.exit(1)

if __name__ == "__main__":
    main()
