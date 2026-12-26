#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$HOME/.cargo/bin:$PATH"
(cd sdm-core && cargo test --workspace --exclude sdm-tauri)
(cd sdm-core && cargo test -p sdm-tauri)
(cd sdm-tauri/web && pnpm test)
# Needs `pnpm exec playwright install chromium` once, or PW_CHANNEL=chrome.
(cd sdm-tauri/web && pnpm exec playwright test)
node --test SDMChromeExtension/*.test.js
python3 -m unittest scripts/test_version.py scripts/test_bundle_resources.py scripts/test_release_notes.py
./scripts/check-windows.sh
./scripts/check-linux.sh
