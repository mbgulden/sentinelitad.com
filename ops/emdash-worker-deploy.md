# Sentinel EmDash worker deploy — ASSETS binding is required

`sentinelitad-emdash` (prod) and `sentinelitad-emdash-staging` are EmDash
Workers, not the static Pages project. Their handler falls back to
`env.ASSETS.fetch(...)` for unmatched routes.

## The 2026-12-24 bare-API 500 (error 1101)

Both workers were redeployed with `unsafe.metadata.keep_assets: true` and
no `assets.binding`. That keeps the uploaded asset files but drops the
`ASSETS` binding, so `fallbackToAssets` threw
`TypeError: Cannot read properties of undefined (reading 'fetch')`.
Matched API routes (e.g. `/_emdash/api/content/pages?limit=1`,
`/_emdash/api/auth/me`) still returned 401; unmatched routes such as bare
`/_emdash/api/` returned 500 error 1101. Sibling EmDash workers
(sheplantedatree, yourhawaiiguide) kept the binding and returned 401.

## Required config

Every wrangler config used to deploy either worker MUST contain:

```jsonc
"assets": { "binding": "ASSETS", "directory": "<client assets dir>" },
"workers_dev": false
```

`keep_assets` is not a substitute for the binding. Staging deploys only to
`sentinelitad-emdash-staging`; verify bare `/_emdash/api/` returns 401 (not
500), `/_emdash/api/content/pages?limit=1` returns 401, and staging `/`
still 302s to Cloudflare Access before any prod deploy.

## Guard

```bash
python3 scripts/check-emdash-assets-binding.py <wrangler.jsonc>
python3 scripts/test-check-emdash-assets-binding.py
```

Rollback for a bad deploy: redeploy the previous worker version
(`wrangler versions deploy <version-id>` or the Cloudflare deployments API)
— the version before the 2026-12-24 favicon deploy still carried `ASSETS`.
