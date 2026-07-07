#!/usr/bin/env bash
#
# compile-output.sh — render diagrams + build per-section .docx + compile the
# full TD .docx into <app>/output/. Run this EVERY TIME a section .md changes.
#
# Usage:
#   compile-output.sh <app-dir> ["<Compiled docx base name>"]
#
# Example:
#   compile-output.sh zscmime084 "PTTEP_SHANA_TD_IM-E-084_Upload Physical Inventory Count"
#
# Layout it expects:
#   <app-dir>/output/sections/NN-*.md      section markdown (source of truth)
#   <app-dir>/output/sections/media/       diagram PNGs (rendered here)
#   <app-dir>/output/                      per-section .docx + compiled .docx land here
#
set -euo pipefail

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
MMCFG="$SKILL_DIR/mermaid-config.json"     # B/W + ELK config (see mermaid-config.md)

APP="${1:?usage: compile-output.sh <app-dir> [\"compiled base name\"]}"
BASENAME="${2:-PTTEP_SHANA_TD_compiled}"

SECTIONS="$APP/output/sections"
OUTDIR="$APP/output"
MEDIA="$SECTIONS/media"
mkdir -p "$MEDIA"

command -v pandoc >/dev/null || { echo "pandoc not found on PATH" >&2; exit 1; }

# --- 1. Build an Arial-9 reference doc for pandoc (default body font) ----------
REF=/tmp/ref-arial9.docx
pandoc --print-default-data-file reference.docx > /tmp/_ref.docx
rm -rf /tmp/_refdoc && mkdir /tmp/_refdoc && (cd /tmp/_refdoc && unzip -q /tmp/_ref.docx)
python3 - <<'PY'
import re
p='/tmp/_refdoc/word/styles.xml'; s=open(p,encoding='utf-8').read()
rpr='<w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:cs="Arial"/><w:sz w:val="18"/><w:szCs w:val="18"/></w:rPr>'
if '<w:rPrDefault>' in s:
    s=re.sub(r'<w:rPrDefault>.*?</w:rPrDefault>','<w:rPrDefault>'+rpr+'</w:rPrDefault>',s,flags=re.S)
else:
    s=s.replace('<w:docDefaults>','<w:docDefaults><w:rPrDefault>'+rpr+'</w:rPrDefault>')
open(p,'w',encoding='utf-8').write(s)
PY
( cd /tmp/_refdoc && zip -q -r -X "$REF" '[Content_Types].xml' _rels docProps word )

# --- 2. Render every ```mermaid block to media/*.png (B/W + ELK) ---------------
# Each section's mermaid blocks render to media/<section-stem>-<n>.png; the
# section .md must reference those names. The .mmd source is extracted to a
# throwaway temp dir (NOT persisted in media/, which holds rendered PNGs only).
TMPMM="$(mktemp -d)"; trap 'rm -rf "$TMPMM"' EXIT
shopt -s nullglob
for md in "$SECTIONS"/*.md; do
  stem="$(basename "${md%.md}")"
  n=$(python3 - "$md" "$TMPMM" "$stem" <<'PY'
import re,sys,os
md,tmp,stem=sys.argv[1],sys.argv[2],sys.argv[3]
blocks=re.findall(r'```mermaid\n(.*?)```', open(md).read(), re.S)
for i,b in enumerate(blocks,1):
    open(os.path.join(tmp,f"{stem}-{i}.mmd"),'w').write(b)
print(len(blocks))
PY
)
  [ "$n" -gt 0 ] && echo "mermaid: $stem -> $n block(s)"
  for mmd in "$TMPMM/$stem"-*.mmd; do
    npx -y -p @mermaid-js/mermaid-cli mmdc -i "$mmd" -o "$MEDIA/$(basename "${mmd%.mmd}").png" \
      -c "$MMCFG" -b white -s 3 2>&1 | grep -iE "error|parse" || true
  done
done

# --- 3. Per-section .docx (Arial 9) — written alongside the .md in sections/ ---
# The .docx is the single source of truth (deliverable); the .md is the
# readable / git-diff mirror kept in sync next to it.
for md in "$SECTIONS"/*.md; do
  out="$SECTIONS/$(basename "${md%.md}").docx"
  pandoc "$md" --from=gfm --to=docx --reference-doc="$REF" \
    --resource-path="$SECTIONS:$MEDIA" -o "$out"
done
echo "per-section docx written to $SECTIONS/"

# --- 4. Compile the full TD .docx (sections in numeric order) -----------------
ORDER=()
while IFS= read -r f; do ORDER+=("$f"); done < <(ls -1 "$SECTIONS"/*.md | sort)
pandoc "${ORDER[@]}" --from=gfm --to=docx --reference-doc="$REF" \
  --resource-path="$SECTIONS:$MEDIA" -o "$OUTDIR/${BASENAME}.docx"
echo "compiled: $OUTDIR/${BASENAME}.docx"
