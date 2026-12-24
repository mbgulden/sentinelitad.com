# Staging Preview URL: POOL-SEN-1142

Manifest: mf-6ce81595eb93bb53ca255fe2
Target surface: /staging/pool-sen-1142/ (staging only, never production)

## Status: BLOCKED — staging publish not executed

Checked 2026-12-21 (UTC):
- https://sentinelitad.com/ → HTTP 200 (site live)
- https://staging.sentinelitad.com/ → HTTP 200 (staging host serves the site)
- https://sentinelitad.com/staging/pool-sen-1142/ → HTTP 404
- https://staging.sentinelitad.com/staging/pool-sen-1142/ → HTTP 404

## Why blocked
1. No EmDash publish helper or content API is available in this workspace to create a draft at /staging/pool-sen-1142/.
2. sentinelitad.com deploys through Cloudflare Pages project sentinelitad-com as a Direct Uploads project (no Git integration, no branch previews), driven by the GitHub Action on mbgulden/sentinelitad.com from the production branch ned/initial-website. There is no staging project or staging workflow in the site repo (checked: no "staging" in .github/workflows or ops).
3. No wrangler CLI and no Cloudflare Pages token scoped to a staging project are available in this workspace; deploying the production project would violate staging-first.
4. A pull request to the site repo would deploy to production after merge, so it is not a staging path.

## What is delivered instead
- PR-ready branch package in the lane repo: branch pool-sen-1142 with draft.md, report.md, claim-ledger.md, discovery-ledger.md, staging-preview-url.md, exact-copy-approval-queue.md, verifier.py and this record.
- Exact copy in the approval queue for muse/Michael final-draft review.
- No live-site changes, no production deploy, no sends.

## Unblock when
The deployment lane either (a) provides a staging target/helper that accepts /staging/pool-sen-1142/, or (b) approves a staging deploy of the merged PR to a non-production project. Then fetch the URL, confirm 200 and rendered content, and append the verified URL here.

## Current value
NOT MEASURED (no staging URL exists to fetch; 404 is the observed state, not a baseline measurement)