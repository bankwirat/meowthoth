#!/usr/bin/env bash
#
# prepare.sh — convert each app's output/*.docx into a sibling .md via pandoc
# so that changes to the binary .docx show up as a readable git diff.
#
# Layout this expects (the .backbone/ project SSOT, with legacy <app>/output/
# still supported during migration):
#   .backbone/artifacts/<ID>/<something>.docx  ->  sibling .md   (SSOT)
#   <app>/output/<something>.docx              ->  sibling .md   (legacy)
#
# This script ships inside the backbone plugin (skills/prepare/). It scans the
# TARGET PROJECT, not the plugin — so resolve the root from the working dir, not
# from ${BASH_SOURCE}.
#
# Usage (run from the target project root):
#   "${CLAUDE_PLUGIN_ROOT}/skills/prepare/prepare.sh"           # convert stale/missing .md
#   "${CLAUDE_PLUGIN_ROOT}/skills/prepare/prepare.sh" --force   # always reconvert
#   PREPARE_ROOT=/path/to/project .../prepare.sh                # explicit project root
#
set -euo pipefail

FORCE=0
[[ "${1:-}" == "--force" || "${1:-}" == "-f" ]] && FORCE=1

# Scan the target project: explicit PREPARE_ROOT, else the current git repo root
# (git hooks run at repo root), else the current working directory.
ROOT="${PREPARE_ROOT:-$(git rev-parse --show-toplevel 2>/dev/null || pwd)}"
cd "$ROOT"

if ! command -v pandoc >/dev/null 2>&1; then
  echo "prepare: pandoc not found on PATH. Install it (e.g. brew install pandoc)." >&2
  exit 1
fi

converted=0
total=0

# Pick up every deliverable .docx: the .backbone/artifacts/ SSOT first, and the
# legacy <app>/output/ layout during migration.
while IFS= read -r -d '' docx; do
  total=$((total + 1))
  md="${docx%.docx}.md"

  if [[ "$FORCE" -eq 0 && -f "$md" && "$md" -nt "$docx" ]]; then
    # The .md is already newer than its .docx — nothing to do.
    continue
  fi

  echo "prepare: $docx -> $md"
  # Skip unconvertible files (e.g. a partially-written or locked docx) without
  # aborting the whole hook.
  if ! pandoc \
    --from=docx \
    --to=gfm \
    --wrap=none \
    --extract-media="$(dirname "$docx")/.media" \
    --output="$md" \
    "$docx"; then
    echo "prepare: WARNING — could not convert $docx (skipped)"
    continue
  fi
  converted=$((converted + 1))
done < <(find . -type d -name .git -prune -o \
              -type f -name '*.docx' ! -name '~$*' \
              \( -path '*/.backbone/artifacts/*.docx' -o -path '*/output/*.docx' \) -print0)

echo "prepare: $converted of $total .docx file(s) converted."
