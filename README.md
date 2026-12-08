# NexDex

Public website: https://rogueminddev-eng.github.io/nexdex/

This repository publishes the compiled NexDex website. `site.zip` contains only browser-ready HTML, CSS, JavaScript, optimized public images and source-linked price-history snapshots. The GitHub Actions workflow extracts that package, moves its links under `/nexdex/`, and publishes it to GitHub Pages.

Application source code, environment files, API keys and the private SQLite database are not included.

The catalogue is still being completed. Unverified prices and specifications remain labelled. Prices and history are dated records, not a live stock or price feed. Product data updates require a new locally built package.

The footer shows an approximate site-visit counter powered by Hits. Repeat visits and automated requests may count; this is not a unique-person count. See the website privacy page for details.

## Updating the site

Build NexDex locally as before and replace `site.zip`. The package is still built for `/`; `tools/rebase.py` rewrites its links for `/nexdex/` during publishing. If a future build changes shape and the script cannot patch it, the publish fails rather than going live broken. The lasting fix is to build with Vite `base: '/nexdex/'` and have the router strip that prefix, then drop the rebase step.

Old links such as `rogueminddev-eng.github.io/products/...` are forwarded here by the home page repository, `rogueminddev-eng.github.io`.
