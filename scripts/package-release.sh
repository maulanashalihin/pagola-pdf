#!/usr/bin/env bash
# Build release artifacts for THIS platform:
#   dist/pagola-pdf-<version>-<os>-<arch>.tar.gz (+ .sha256)  native CLI binary + payload
#   dist/pagola-skill-<version>.zip (+ .sha256)        Claude / agent skill upload
# Multi-platform releases: Linux/Windows tarballs are built by
# .github/workflows/release.yml on native runners; this script builds the
# local platform's tarball (macOS on the maintainer machine).
# Tarball contents: pagola binary, templates/, examples/, gallery/,
# references/, brand/, committed video/, SKILL.md, README, LICENSE, CHANGELOG,
# SECURITY.md, VERSION
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VERSION="$(tr -d ' \n' < "$ROOT/VERSION")"
OS="$(uname -s)"
ARCH="$(uname -m)"
case "$OS" in
  Darwin) OS=darwin ;;
  Linux) OS=linux ;;
  MINGW*|MSYS*|CYGWIN*) OS=windows ;;
esac
case "$ARCH" in arm64|aarch64) ARCH=arm64 ;; x86_64|amd64) ARCH=x64 ;; esac
BINNAME="pagola"
[ "$OS" = windows ] && BINNAME="pagola.exe"

command -v blood >/dev/null 2>&1 || {
  echo "error: blood compiler not found on PATH (install Blood toolchain 0.0.25)" >&2
  exit 1
}

# Make sure the plugin copy of the skill is current before packaging.
bash "$ROOT/scripts/sync-skill.sh" >/dev/null

WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT
PKG="pagola-pdf-${VERSION}-${OS}-${ARCH}"
STAGE="$WORK/$PKG"
mkdir -p "$STAGE" "$ROOT/dist"

if [ "$OS" = darwin ]; then
  # Blood's default macOS floor is 15.0; 14.4 is the toolchain floor.
  # MACOSX_DEPLOYMENT_TARGET only takes effect together with --target.
  case "$ARCH" in
    arm64) MACTARGET=macos-arm64 ;;
    *) MACTARGET=macos-x64 ;;
  esac
  MACOSX_DEPLOYMENT_TARGET=14.4 blood build --release --target "$MACTARGET" -o "$STAGE/$BINNAME" pagola.main
else
  blood build --release -o "$STAGE/$BINNAME" pagola.main
fi
cp "$ROOT/SKILL.md" "$ROOT/README.md" "$ROOT/LICENSE" "$ROOT/CHANGELOG.md" \
   "$ROOT/SECURITY.md" "$ROOT/VERSION" "$ROOT/pagola.py" "$STAGE/"
cp -R "$ROOT/templates" "$STAGE/templates"
for extra in examples gallery references brand; do
  if [ -d "$ROOT/$extra" ]; then
    cp -R "$ROOT/$extra" "$STAGE/$extra"
  fi
done
if git -C "$ROOT" cat-file -e HEAD:video 2>/dev/null; then
  # Package only committed video files (never untracked/WIP drafts).
  git -C "$ROOT" archive HEAD video | tar -x -C "$STAGE"
fi
[ "$OS" = windows ] || chmod +x "$STAGE/$BINNAME"

tar -czf "$ROOT/dist/${PKG}.tar.gz" -C "$WORK" "$PKG"
cd "$ROOT/dist"
if command -v shasum >/dev/null 2>&1; then
  shasum -a 256 "${PKG}.tar.gz" > "${PKG}.tar.gz.sha256"
else
  sha256sum "${PKG}.tar.gz" > "${PKG}.tar.gz.sha256"
fi

# Skill zip (top-level folder pagola/).
SKILL_ZIP="$ROOT/dist/pagola-skill-${VERSION}.zip"
(cd "$ROOT/plugins/pagola/skills" && zip -qr "$SKILL_ZIP" pagola)
if command -v shasum >/dev/null 2>&1; then
  (cd "$ROOT/dist" && shasum -a 256 "pagola-skill-${VERSION}.zip" > "pagola-skill-${VERSION}.zip.sha256")
else
  (cd "$ROOT/dist" && sha256sum "pagola-skill-${VERSION}.zip" > "pagola-skill-${VERSION}.zip.sha256")
fi

echo "built: dist/${PKG}.tar.gz"
cat "${PKG}.tar.gz.sha256"
echo "built skill zip: pagola-skill-${VERSION}.zip"
cat "pagola-skill-${VERSION}.zip.sha256"
