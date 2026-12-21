# Discovery Ledger: POOL-SEN-1142

Manifest: mf-6ce81595eb93bb53ca255fe2
Budget: queries=5 (packet limit). Used: 5. Sources: OKF (curated), sentinelitad.com, EPA, Idaho DEQ. General web is T3 lead-only and did not sole-support any claim.
Rule: discoveries are promoted to the fact registry only after review. Anything beyond approved facts needs an entry here; disputed wording is excluded even if a source states it.

## D1 — sentinelitad.com /we-buy-retired-it-assets (live fetch)
- Query: curl -sL https://sentinelitad.com/we-buy-retired-it-assets (HTTP 200)
- Source: sentinelitad.com (site owner's live page)
- Quote: "Free pickup starts at 10+ computers or laptops, and any server or networking load qualifies. Smaller loads are $75 flat. Beyond the Ada/Canyon counties there's a $50 trip fee, and CRTs run $25 each."
- Same site homepage (https://sentinelitad.com/) contains: "Chain-of-custody intake available"; "data-bearing media handled separately"; "routed for wipe, data destruction, return, or downstream partner processing"; "sanitization or downstream routing"; "computers and lithium batteries. Based in Meridian, Idaho..."
- Slot filled: offer, pricing, service area, contact (confirms packet). Also reveals exclusion set and a conflict.
- Disposition: Pricing/offer used to confirm packet. Wipe, data-destruction, sanitization, and chain-of-custody language is beyond the packet's approved facts and is excluded from this draft under SEN-NO-WIPE-OVERCLAIM and the no-beyond-packet rule. Not used as claims.
- Conflict flagged: the homepage says the business handles "computers and lithium batteries", while SEN-LITHIUM-DECLINED says loose lithium is declined and there is no DDR lithium service. This draft follows the packet. Owner decision needed if the live site copy should change; that is outside this package.

## D2 — OKF search "Sentinel"
- Query: mcp__okf__search(query="Sentinel")
- Source: okf (curated knowledge base)
- Hits: okf/standards/cloudflare-pages-direct-uploads-deploy.md; projects/jimmy-threads/sentinel-itad.md; projects/jimmy-threads/sentinel-outreach.md
- Quote (standard): "Established 2026-07-28 on mbgulden/sentinelitad.com"; "Project: sentinelitad-com (CF Pages, Direct Uploads, prod branch ned/initial-website)"
- Slot filled: deployment mechanics for the staging blocker (not customer copy)
- Disposition: Used to establish that the site deploys via Cloudflare Pages Direct Uploads to production only; no staging project is documented. No claim entered draft.

## D3 — Idaho DEQ household hazardous waste page
- Query: web_search("Idaho DEQ lithium battery disposal household hazardous waste")
- Source: Idaho Department of Environmental Quality (HHW guidance)
- Quote: "Many communities have collection events available to residents. Contact your county, public health district, or local landfill to find out what is available in your area."
- Slot filled: intake-limits (battery referral)
- Disposition: Used for claim row 8 (loose battery referral). This is a general public disposal route, not a Sentinel service.

## D4 — US EPA CRT page
- Query: web_search("EPA CRT monitor recycling guidance electronics")
- Source: US EPA, Cathode Ray Tubes / CRT rule pages
- Quote: "A cathode ray tube is the glass video display component of an electronic device (usually a computer or television monitor)."
- Slot filled: pricing context for CRTs
- Disposition: Context only. The $25 CRT price comes from SEN-PRICE-CRT; no EPA-derived claim entered draft.

## D5 — OKF search "sentinel staging preview"
- Query: mcp__okf__search(query="sentinel staging preview")
- Source: okf (curated knowledge base)
- Hits: task-pool.md, failure-ledger.md, bench-ao.md, ideal-task-templates.md, pass-20261220-2332-hook0cef/pool-sen-1130-body.md
- Quote (task-pool): "beyondsaas is ai implementation, separate from sentinel: separate outreach, lists, copy, metrics."
- Slot filled: separation confirmation; staging path evidence
- Disposition: Confirms Sentinel/BeyondSaaS separation (no blended copy). No staging deployment workflow exists for the site; production-only Direct Uploads path. Used for staging-preview-url.md blocker, not customer copy.

## Discovery totals
- Entries: 5
- Claims promoted to draft: 1 (D3, claim row 8)
- Claims excluded from draft: D1 wipe/data-destruction/sanitization/chain-of-custody language; D4 EPA CRT context (not needed); D5 non-copy findings
- Disputed wording excluded: yes (D1 language beyond packet facts; D1 lithium conflict noted)
- Open discrepancy for owner: live homepage mentions lithium batteries; packet says no DDR lithium service. Packet governs this draft.