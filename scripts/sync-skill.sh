#!/usr/bin/env bash
# Sync the canonical skill assets (root SKILL.md, references/, gallery/,
# examples/INDEX.md) into the Claude plugin skill folder.
#
# usage: scripts/sync-skill.sh
# CI check:
#   scripts/sync-skill.sh && git diff --exit-code -- plugins/pagola/skills/pagola
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DST="$ROOT/plugins/pagola/skills/pagola"

mkdir -p "$DST/examples"
rm -rf "$DST/references" "$DST/gallery"
cp "$ROOT/SKILL.md" "$DST/SKILL.md"
cp -R "$ROOT/references" "$DST/references"
cp -R "$ROOT/gallery" "$DST/gallery"
cp "$ROOT/examples/INDEX.md" "$DST/examples/INDEX.md"

echo "synced skill -> ${DST#$ROOT/}"
