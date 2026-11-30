#!/usr/bin/env bash
set -euo pipefail

REPO_URL="https://github.com/bynextex/beyond-prototype-skill.git"
TARGET_DIR="${1:-$HOME/.agents/skills}"

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

echo "Cloning beyond-prototype-skill..."
git clone --depth 1 "$REPO_URL" "$TMP_DIR/repo" >/dev/null 2>&1

SKILL_SRC="$TMP_DIR/repo/plugin/skills/beyond-prototype"
DEST="$TARGET_DIR/beyond-prototype"

mkdir -p "$DEST"
rm -rf "$DEST"
cp -R "$SKILL_SRC" "$DEST"
echo "Installed: beyond-prototype -> $DEST"
echo "Done!"
