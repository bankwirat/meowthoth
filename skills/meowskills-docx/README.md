# meowskills-docx — surgical Word editor (Claude skill: `backbone:meowskills-docx`)

Run-split-aware, format-preserving edits for `.docx`, driven by a YAML ops file: REPLACE / APPEND /
SET-CELL / INSERT / DELETE ops, plus a deterministic md↔docx `diff`. All pure Python (regex + XML
cloning + set ops) — no LLM in the edit path.

**This folder is a Claude Agent Skill.**
- `SKILL.md` — the skill entry (frontmatter + how the agent uses it). Start here.
- `references/` — `playbook.md` (full operator rules + ops schema), `design.md` (this skill's
  internals), and `methodology.md` (the transferable design method — how to grow this skill or build
  the next one).
- `agent.py` + `apply_ops.py` + `docx_surgeon/` — the deterministic tool the skill drives.
- `input/` / `output/` — job workspace. `tests/` — behavior lock (`PYTHONPATH=. pytest`).

Discovery: shipped as a skill in the **backbone** plugin (`skills/meowskills-docx/`); loads as
`backbone:meowskills-docx` once the plugin is installed.

## Install
    pip install -r requirements.txt

Source `.docx` + source `.md` live in `input/`; built results go to `output/` (both `.docx` git-ignored).
Discover the files (`ls input/`) — don't hard-code names.

## Use (via the `agent.py` tool — JSON output; run with `python3`)
    SRC=$(ls input/*.docx | head -1); MD=$(ls input/*.md | head -1)
    # inspect the doc to pick exact targets:
    python3 agent.py -r --in "$SRC" --grep "Product Catalog"
    # confirm a target is unique:
    python3 agent.py find --in "$SRC" --target "2.1 [CS] Product Catalog" --scope heading
    # is the doc still faithful to the source? (exit 3 with --strict if not):
    python3 agent.py diff --in "$SRC" --md "$MD"
    # preview (writes nothing):
    python3 agent.py apply --in "$SRC" --ops ai-fsd.ops.yaml --dry-run
    # apply to a NEW file in output/, then validate:
    python3 agent.py apply --in "$SRC" --ops ai-fsd.ops.yaml --out output/result.docx --verify
    # emit a finished copy:
    python3 agent.py emit --in "$SRC" --out output/final.docx

`agent.py` is the entrypoint (see SKILL.md / references/playbook.md); `apply_ops.py` is the library it uses.

## Ops (full schema in references/playbook.md)
- replace {target, new, [scope|near|occurrence], [strip_markdown]}
- append_run {target, text}
- append_paragraph_after {anchor, text}
- append_row {table:{header,[near]}, cells:[...]}
- set_cell {table, row, col, value, [strip_markdown]}       # coordinate overwrite, no uniqueness needed
- insert_row_at {table, index, cells}                        # index >=1; == len appends
- delete_row {table, row, [allow_header]}
- insert_table {anchor, header, rows, [template_table_index], [strip_markdown]}   # clones a table's style
- insert_heading {anchor, text, level}                       # clones a heading's style
- insert_image {anchor, image, [mode: after|replace], [width_cm|_in|_pt|_emu], [height_*]}  # real inline picture

Ambiguous/missing target -> STOP, nothing saved. Mixed-format spans -> ⚠ warning.
The source file is never edited in place.

## Test
    PYTHONPATH=. pytest -v
