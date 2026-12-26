#!/bin/bash
# Formats everything; `./format.sh --check` only reports what is unformatted.
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$HOME/.cargo/bin:$PATH"

case "${1:-}" in
  "") cargo_args=() prettier_mode=--write ;;
  --check) cargo_args=(--check) prettier_mode=--check ;;
  *)
    echo "usage: $0 [--check]" >&2
    exit 2
    ;;
esac

# ${a[@]+...}: macOS bash 3.2 treats an empty array as unbound under `set -u`.
(cd sdm-core && cargo fmt --all ${cargo_args[@]+"${cargo_args[@]}"})
# The web project's own prettier: a global one cannot find prettier-plugin-svelte.
(cd sdm-tauri/web && pnpm exec prettier "$prettier_mode" . ../../SDMChromeExtension)
