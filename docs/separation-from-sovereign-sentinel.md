# Separation from Sovereign Sentinel

## Sovereign Sentinel

Sovereign Sentinel is the infrastructure source-of-truth for Michael's homelab and GPU/server fleet:

- hardware inventory
- network topology
- Proxmox/K3s placement
- GPU observability
- model-serving maps
- generated inventory facts
- listing/pricing/shipping tooling primitives

## Sentinel IT Asset Logistics

Sentinel IT Asset Logistics is the commercial business track:

- decommissioned IT asset intake
- resale/part-out decisions
- customer/vendor workflows
- business documentation
- operating procedures
- profit/loss and sell-through tracking
- listing/fulfillment workflows

## Relationship

SIAL should consume reusable data/tooling from Sovereign Sentinel without mixing business documents into homelab infrastructure docs.

```text
Sovereign Sentinel
  generated inventory + pricing/listing/shipping tools
      ↓
Sentinel IT Asset Logistics
  business workflows + sales operations + SOPs
```
