---
name: meowskills-docx
description: Surgically edit an existing Word (.docx) while preserving every run's formatting. Use when inserting, replacing, appending, restructuring, or syncing content in a styled .docx — filling a template, retargeting a document, building/removing rows/tables/headings, or diffing it against a Markdown source — and the fonts, tables, headers, and styles must be kept exactly. Run-split-aware REPLACE / APPEND / SET-CELL / INSERT (rows, tables, headings, images) / DELETE ops plus a deterministic md↔docx diff, driven by a declarative YAML ops file, with stop-on-ambiguity safety. Do NOT render Markdown as formatting.
---

# docx-surgeon

## Project SSOT — `.backbone/` (READ FIRST — overrides the "Folders" section below)

For project work, operate on the single source of truth at **`<project>/.backbone/`**, not this
skill's local `input/`/`output/`:
- **Source `.docx`** (the doc to edit) → `.backbone/materials/source-docx/` — discover with
  `ls .backbone/materials/source-docx/`. If the doc you need isn't there, **STOP and ask** the user
  where it is (or to drop it there) — never guess a filename.
- **Source `.md`** (for `diff`/sync) → the matching `.backbone/artifacts/<ID>/…md` (or
  `.backbone/materials/specs/`).
- **Ops YAML** → write under `.backbone/work/ops/`.
- **Results** → `--out .backbone/artifacts/<ID>/<file>.docx` (the source is never overwritten).

Record each edited deliverable (path + `sha256`, `"generated_by": "backbone:meowskills-docx"`) in
`.backbone/index.json`. The skill-local `input/`/`output/` folders remain only for isolated ad-hoc
runs outside a project.

Edit the **text** inside an existing `.docx` without changing its **formatting**. The Word document
is the only source of formatting — inserted text inherits the run/cell it lands in. Markdown marks
(`**`, `#`, `` ` ``, `|`, `-`) are plain characters to strip, never formatting to apply.

## When to use
- Filling or retargeting a styled Word template/document from Markdown or other text.
- Any "replace X with Y" / "append Z" inside a `.docx` where fonts, tables, headers, and paragraph
  styles must survive exactly.

## The tool — `agent.py` (every command prints JSON)
Run from this skill's root with `PYTHONPATH=.` and **`python3`** (first run: `pip install -r requirements.txt`).

- `python3 agent.py -r --in <FILE> [--grep TEXT]` — read the doc structure (paragraphs/tables/headers)
  so you can pick an exact, unique target string.
- `python3 agent.py find --in <FILE> --target TEXT [--scope heading|table|body|header|footer]` —
  confirm a target resolves to exactly one location (exit 2 if not_found/ambiguous).
- `python3 agent.py diff --in <FILE> --md <SRC.md> [--strict]` — deterministic md↔docx divergence
  report (tables paired by header-order, rows diffed by ID key; headings diffed as sets). `--strict`
  exits 3 when not in sync. Answers "is the doc still faithful to the source?" in one command.
- `python3 agent.py apply --in <FILE> --ops OPS.yaml [--out OUT] [--dry-run] [--verify]` — apply the
  ops; on ambiguity it STOPs (exit 1) and saves nothing.
- `python3 agent.py emit --in <FILE> --out <OUT>` — write a byte-for-byte copy of a finished doc.

**Ops** (YAML, one small batch at a time — see playbook for the schema):
`replace` · `append_run` · `append_paragraph_after` · `append_row` · `set_cell` (coordinate-addressed
overwrite, no uniqueness needed) · `insert_row_at` · `delete_row` · `insert_table` (clones an existing
table's style) · `insert_heading` (clones an existing heading's style) · `insert_image` (real inline
picture at an anchor; `mode: after|replace`, explicit `width_cm|_in|_pt|_emu`).

## Folders (never hard-code filenames)
- `input/` — drop the source `.docx` and the source `.md` here; discover them with `ls input/`.
- `output/` — every result is written here (`--out output/<name>.docx`); the source is never overwritten.

## Workflow
`read`/`--grep` → `find` (confirm unique; add `scope`/`near`/`occurrence` if ambiguous) → author a
**small batch** of ops (one section) → `apply --dry-run` and read the report (a `⚠ MIXED-FORMAT` line
means a human must eyeball it) → `apply --out output/… --verify`. Never attempt the whole document in
one blind pass.

## Rebuild / sync workflow
To retarget or resync a doc from a `.md` source deterministically: `diff` first to see exactly what
diverges, then patch only the deltas — `set_cell`/`insert_row_at`/`delete_row` for row-level fixes,
`insert_heading`+`insert_table` to add whole missing sections. Re-run `diff --strict` until `in_sync`.
Note: `insert_table`/`insert_heading` clone formatting from an existing table/heading, so the doc must
already contain one of that kind (a true from-blank build needs a styled skeleton to clone from).

## Details (load on demand)
- **`references/playbook.md`** — full operator rules, the YAML ops schema (`replace` / `append_run` /
  `append_paragraph_after` / `append_row` / `set_cell` / `insert_row_at` / `delete_row` /
  `insert_table` / `insert_heading` / `insert_image`), the `diff` report shape, and how to react to
  STOP / MIXED-FORMAT.
- **`references/design.md`** — design & internals: why run-splitting matters and how the engine handles it.
- **`references/methodology.md`** — the transferable skill-design method (deterministic-first, ops-as-data,
  stop-on-ambiguity, TDD lock) — read before extending this skill or authoring a new "master" skill.
- Behavior is enforced in code (`agent.py`, `apply_ops.py`, `docx_surgeon/`) and locked by tests
  (`PYTHONPATH=. pytest`). The rules aren't hopes — they're exit codes and assertions.
