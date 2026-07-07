# docx-surgeon — Feature SSOT (`tools.md`)

**This file is the single source of truth (SSOT) for every command and op in docx-surgeon.**
Status lives here and nowhere else. `SKILL.md`, `references/playbook.md`, tests, and commits
reference a feature by its **ID**, never by name. If reality and this file disagree, this file
is the bug report.

## Notation

Each feature is one checklist line + a detail block.

- **ID** — immutable. `DS-CMD-NNN` (command) or `DS-OP-NNN` (op). Never renumber, never reuse a
  retired ID; deprecate in place.
- **Status glyph** in the checkbox:
  - `[x]` **Built** — implemented, tests green, in playbook.
  - `[~]` **In Progress** — code and/or tests being written.
  - `[ ]` **Planned** — specified here, not started.
  - `[-]` **Deprecated** — kept for ID stability; do not use.
- **Priority** `P0`(now) … `P4`(someday) — importance, independent of status.
- **Detail block fields** (a feature is not "spec-complete" until all are filled):
  - **Contract** — inputs → output; the happy path in one line.
  - **STOP** — every condition that raises `SurgeonStop` (exit 1, nothing saved).
  - **Preserves** — what formatting/structure is guaranteed untouched (the safety promise).
  - **Accept** — testable assertions that define "done."
  - **Test** — the `tests/` file that locks it (⟶ TBD until written).
  - **Deps** — feature IDs that must ship first.

**Rules of the SSOT**
1. New feature ⇒ new ID appended (never inserted mid-sequence).
2. A feature flips to `[x]` only when its **Test** exists and passes.
3. Changing behavior of a built feature ⇒ update its detail block **and** its test in the same change.
4. Removing a feature ⇒ set `[-]` Deprecated + one-line reason; never delete the line.

---

## Commands

- [x] **DS-CMD-001** `read` — dump structure to pick a unique target · P0
  - **Contract:** `read -r --in FILE [--grep TEXT]` → JSON of paragraphs/tables/headers_footers.
  - **STOP:** file not found / not a .docx.
  - **Preserves:** read-only.
  - **Accept:** every body paragraph, table (header+data), and non-empty header/footer listed; `--grep` filters all three sections.
  - **Test:** `tests/test_fixture.py`, `tests/test_locate.py`.
  - **Deps:** —

- [x] **DS-CMD-002** `find` — confirm a target is unique · P0
  - **Contract:** `find --in --target TEXT [--scope heading|table|body|header|footer]` → JSON + exit 0/2.
  - **STOP:** exit 2 (not exception) on not_found/ambiguous.
  - **Preserves:** read-only.
  - **Accept:** exit 0 iff exactly one match; scope narrows correctly.
  - **Test:** `tests/test_locate.py`.
  - **Deps:** DS-CMD-001

- [x] **DS-CMD-003** `diff` — md↔docx divergence report · P0
  - **Contract:** `diff --in --md SRC.md [--strict]` → report; `--strict` exits 3 if not in_sync.
  - **Preserves:** read-only.
  - **Accept:** tables paired by header order, rows by ID key, headings as sets; in_sync ⇒ exit 0.
  - **Test:** `tests/test_diff.py`.
  - **Deps:** DS-CMD-001

- [x] **DS-CMD-004** `apply` — apply an ops batch · P0
  - **Contract:** `apply --in --ops OPS.yaml [--out --dry-run --verify]` → per-op report; saves to `--out`.
  - **STOP:** any op's STOP aborts the whole batch, exit 1, nothing saved.
  - **Preserves:** source file never overwritten (writes `--out`).
  - **Accept:** dry-run mutates nothing; `--verify` re-opens output and checks each op landed.
  - **Test:** `tests/test_apply_ops.py`, `tests/test_verify.py`.
  - **Deps:** DS-CMD-001

- [x] **DS-CMD-005** `emit` — byte-faithful copy · P1
  - **Contract:** `emit --in --out` → resaved doc.
  - **Accept:** output opens; content identical.
  - **Test:** `tests/test_apply_ops.py` (smoke).
  - **Deps:** —

- [ ] **DS-CMD-006** `read --format` — report run-level formatting · **P0**
  - **Contract:** `read --in FILE --format` → `read` JSON **plus** per-run `{font,size_pt,bold,italic,underline,strike,color,highlight}`, per-paragraph `{alignment,numbering,is_empty}`, per-cell `{shading,first_run_fmt}`.
  - **Preserves:** read-only.
  - **Accept:** every run of every paragraph carries all 8 format keys; default `read` (no flag) output unchanged.
  - **Test:** ⟶ TBD `tests/test_read_format.py`.
  - **Deps:** DS-CMD-001, DS-OP-020 (RunFmt extension)

- [ ] **DS-CMD-007** `styles` — list defined styles + theme fonts · P2
  - **Contract:** `styles --in FILE` → JSON of paragraph/character/table style names + theme major/minor fonts.
  - **Accept:** names usable as `set_paragraph_style.style` values.
  - **Test:** ⟶ TBD `tests/test_styles.py`.
  - **Deps:** —

- [ ] **DS-CMD-008** `validate` — static lint an ops file · P2
  - **Contract:** `validate --in --ops` → OK / list of schema errors, no mutation.
  - **Accept:** catches unknown op names, missing required keys, bad unit suffixes before `apply`.
  - **Test:** ⟶ TBD `tests/test_validate.py`.
  - **Deps:** DS-CMD-004

---

## Ops — Built (text-preserving)

- [x] **DS-OP-001** `replace` — run-split-aware text replace · P0
  - **Contract:** `{op, target, new, scope?, near?, occurrence?, strip_markdown?}` → replaces span, keeps run[0] format.
  - **STOP:** target not found / ambiguous (no near/occurrence).
  - **Preserves:** first run's `rPr`; reports `⚠ MIXED-FORMAT` when span crosses differing runs.
  - **Accept:** single-run and multi-run spans replaced; format of first run intact.
  - **Test:** `tests/test_replace.py`.
  - **Deps:** —

- [x] **DS-OP-002** `append_run` — add a run cloning a ref's rPr · P1
  - **Contract:** `{op, target, text}` → new run appended with cloned formatting.
  - **Test:** `tests/test_append.py`. **Deps:** —

- [x] **DS-OP-003** `append_paragraph_after` — clone+retext a paragraph · P1
  - **Contract:** `{op, anchor, text}` → new paragraph after anchor, anchor's style.
  - **Test:** `tests/test_append.py`. **Deps:** —

- [x] **DS-OP-004** `append_row` — clone last row, fill · P0
  - **Contract:** `{op, table:{header?,near?}, cells[]}`.
  - **STOP:** cell count ≠ columns; table ambiguous without near.
  - **Test:** `tests/test_tables_ops.py`. **Deps:** —

- [x] **DS-OP-005** `set_cell` — coordinate-addressed overwrite · P0
  - **Contract:** `{op, table, row, col, value, strip_markdown?}`.
  - **STOP:** row/col out of range.
  - **Preserves:** cell's first-run format; no uniqueness needed.
  - **Test:** `tests/test_tables_ops.py`. **Deps:** —

- [x] **DS-OP-006** `insert_row_at` — insert at index, clone body row · P1
  - **Contract:** `{op, table, index(1..len), cells[]}`. **STOP:** index/cell-count errors.
  - **Test:** `tests/test_tables_ops.py`. **Deps:** —

- [x] **DS-OP-007** `delete_row` — remove a row · P1
  - **Contract:** `{op, table, row, allow_header?}`. **STOP:** refuses header 0 unless `allow_header`; refuses only-row.
  - **Test:** `tests/test_tables_ops.py`. **Deps:** —

- [x] **DS-OP-008** `insert_table` — clone a table's style · P1
  - **Contract:** `{op, anchor, header[], rows[][], template_table_index?, strip_markdown?}`.
  - **STOP:** no table to clone; column-count mismatch.
  - **Test:** `tests/test_tables_ops.py`. **Deps:** DS-OP-004

- [x] **DS-OP-009** `insert_heading` — clone a `Heading N` style · P1
  - **Contract:** `{op, anchor, text, level}`. Falls back to named style if none present.
  - **Test:** `tests/test_insert_heading.py`. **Deps:** —

- [x] **DS-OP-010** `insert_image` — real inline picture · P1
  - **Contract:** `{op, anchor, image, mode:after|replace, width_*?, height_*?}`.
  - **STOP:** bad mode; image file missing.
  - **Test:** `tests/test_insert_image.py`. **Deps:** —

## Ops — Planned: structure / deletion

- [ ] **DS-OP-011** `delete_paragraph` — remove a resolved paragraph · **P0**
  - **Contract:** `{op, target, scope?, near?, occurrence?}` → removes the paragraph.
  - **STOP:** not found / ambiguous; refuse removing the only paragraph in a cell.
  - **Preserves:** surrounding paragraphs and their numbering.
  - **Accept:** paragraph gone; sibling count −1; cell never left empty.
  - **Test:** ⟶ TBD `tests/test_delete_paragraph.py`. **Deps:** DS-OP-001 (resolve)

- [ ] **DS-OP-012** `delete_table` — remove a whole table · P1
  - **Contract:** `{op, table:{header?,near?}}`. **STOP:** table not found / ambiguous.
  - **Accept:** `doc.tables` count −1; targeted table matched by header.
  - **Test:** ⟶ TBD `tests/test_delete_table.py`. **Deps:** DS-OP-004

- [ ] **DS-OP-013** `delete_run` — remove one run in a paragraph · P2
  - **Contract:** `{op, target, run_index|run_text}`. **STOP:** run not uniquely identified.
  - **Test:** ⟶ TBD. **Deps:** DS-OP-001

- [ ] **DS-OP-014** `move_paragraph` — relocate before/after an anchor · P3
  - **Contract:** `{op, target, to_anchor, position:before|after}`.
  - **Test:** ⟶ TBD. **Deps:** DS-OP-011

## Ops — Planned: style editing (opt-in family)

- [ ] **DS-OP-020** `RunFmt` extension (internal) — add `underline/strike/highlight` · **P0**
  - **Contract:** extend `model.RunFmt` + `RunFmt.of()`/`describe()`; no new op surface.
  - **Accept:** existing equality/describe tests still pass; new keys read correctly.
  - **Test:** ⟶ TBD `tests/test_runfmt.py`. **Deps:** —

- [ ] **DS-OP-021** `set_run_format` — deliberate run formatting · **P1**
  - **Contract:** `{op, target, scope?/near?/occurrence?, bold?, italic?, underline?, strike?, color_rgb?, highlight?, size_pt?, font_name?}` → only supplied keys change on the resolved span.
  - **STOP:** target not found / ambiguous; bad color hex.
  - **Preserves:** text content and every unspecified format key.
  - **Accept:** setting `bold:true` flips only bold; `color_rgb:"FF0000"` sets red; omitted keys untouched.
  - **Test:** ⟶ TBD `tests/test_set_run_format.py`. **Deps:** DS-OP-020, DS-OP-001

- [ ] **DS-OP-022** `set_paragraph_style` — change a paragraph's named style · P1
  - **Contract:** `{op, target/anchor, style}`. **STOP:** style name not defined in doc (check via DS-CMD-007).
  - **Accept:** `p.style.name == style`; runs' direct formatting untouched.
  - **Test:** ⟶ TBD. **Deps:** DS-CMD-007

- [ ] **DS-OP-023** `set_paragraph_format` — alignment/spacing/indent · P2
  - **Contract:** `{op, target, alignment?, space_before_pt?, space_after_pt?, line_spacing?, indent_*?}`.
  - **Test:** ⟶ TBD. **Deps:** DS-OP-001

- [ ] **DS-OP-024** `set_cell_format` — shading / valign / cell text format · P2
  - **Contract:** `{op, table, row, col, fill_rgb?, valign?, bold?, color_rgb?}`.
  - **Test:** ⟶ TBD. **Deps:** DS-OP-005

- [ ] **DS-OP-025** `clear_direct_format` — strip direct run formatting · P3
  - **Contract:** `{op, target}` → runs fall back to their style. **Test:** ⟶ TBD. **Deps:** DS-OP-020

## Ops — Planned: tables (beyond clone)

- [ ] **DS-OP-030** `merge_cells` — span a rectangle · P2 · Deps DS-OP-005
- [ ] **DS-OP-031** `set_column_width` — explicit width · P2 · Deps DS-OP-005
- [ ] **DS-OP-032** `set_table_style` — apply named table style · P2 · Deps DS-CMD-007
- [ ] **DS-OP-033** `insert_column` / **DS-OP-034** `delete_column` · P3 · Deps DS-OP-005
- [ ] **DS-OP-035** `sort_rows` — reorder body rows by key column · P3 · Deps DS-OP-004
  - *(each expands to a full detail block when promoted to a build wave)*

## Ops — Planned: rich content

- [ ] **DS-OP-040** `insert_list` — bullet/numbered items, clone existing list numbering · **P1**
  - **Contract:** `{op, anchor, items[], style:bullet|number}`. **STOP:** no list paragraph to clone.
  - **Test:** ⟶ TBD `tests/test_insert_list.py`. **Deps:** DS-OP-009 (clone technique)
- [ ] **DS-OP-041** `insert_hyperlink` — real `w:hyperlink` run · P2 · Deps DS-OP-002
- [ ] **DS-OP-042** `insert_page_break` / **DS-OP-043** `insert_section_break` · P3
- [ ] **DS-OP-044** `insert_footnote` · P4
- [ ] **DS-OP-045** `insert_toc_field` · P4
- [ ] **DS-OP-046** `set_bookmark` / **DS-OP-047** `insert_cross_reference` · P4

## Ops — Planned: document-level

- [ ] **DS-OP-050** `set_header_text` / **DS-OP-051** `set_footer_text` · P2 · Deps DS-OP-001
- [ ] **DS-OP-052** `set_core_property` — title/author/subject/keywords · P3
- [ ] **DS-OP-053** `replace_all` — guarded whole-doc text replace · P3 · Deps DS-OP-001
- [ ] **DS-OP-054** `set_page_setup` — margins/orientation/size · P4

---

## Build waves (derived from Priority + Deps — not a second status)

- **Wave 1 (P0):** DS-OP-020 → DS-CMD-006 → DS-OP-011.
- **Wave 2 (P1):** DS-OP-021, DS-OP-022, DS-OP-040, DS-OP-012.
- **Wave 3 (P2):** DS-OP-023/024/030/031/032, DS-OP-041, DS-CMD-007/008, DS-OP-050/051.
- **Wave 4 (P3+):** remaining.

## Progress
Built: 15 · In Progress: 0 · Planned: 26 · Deprecated: 0.
*(Update this line whenever a glyph changes.)*
