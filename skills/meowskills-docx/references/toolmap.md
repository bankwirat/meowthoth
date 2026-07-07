# docx-surgeon — Tool Map & Roadmap (brainstorm)

Full inventory of **commands** and **ops** for docx-surgeon: what exists today, what to
build, and the design rules every addition must obey. This is the planning doc — nothing
here is implemented until moved to "Built". Implement in the priority order below.

## Design invariants (every new tool must honor these)

1. **Docx is the source of formatting.** Text ops never invent formatting — inserted text
   inherits the run/cell it lands in. Markdown marks (`**`, `#`, `` ` ``, `|`, `-`) are
   characters to strip, never formatting to apply.
2. **Style editing is opt-in and separate.** Ops that *deliberately* change formatting
   (bold, color, style) live in their own family (`set_run_format`, `set_paragraph_style`),
   never folded into `replace`/`set_cell`. The safe default stays text-only.
3. **Stop on ambiguity.** Any op that resolves a target by text must reuse `resolve()`
   (scope/near/occurrence). Not-unique ⇒ `SurgeonStop` (exit 1), nothing saved.
4. **Deterministic, explicit args.** Sizes in explicit units (`_cm/_pt/_in/_emu`), anchors
   explicit, no inference. Same input ⇒ same bytes.
5. **Coordinate-addressed when text is non-unique.** Tables use `(row, col)`; prefer this
   over text `replace` for repeated values.
6. **TDD lock.** Each new op ships with tests in `tests/` and a playbook schema entry.
   Rules are exit codes and assertions, not prose.

---

## Commands (top-level `agent.py` verbs)

### Built
| Command | Purpose |
|---------|---------|
| `read -r --in [--grep]` | Dump structure (paragraphs/tables/headers) to pick a unique target |
| `find --in --target [--scope]` | Confirm a target resolves to exactly one location (exit 2 if not) |
| `diff --in --md [--strict]` | Deterministic md↔docx divergence report (exit 3 if not in sync) |
| `apply --in --ops [--out --dry-run --verify]` | Apply an ops batch; STOP on ambiguity |
| `emit --in --out` | Byte-for-byte copy of a finished doc |

### Proposed
| Command | Purpose | Priority |
|---------|---------|----------|
| `read --format` | Extend `read` to report **run-level formatting** (font/size/bold/italic/underline/color) per run, plus paragraph style/alignment/numbering. **Biggest current blind spot** — the agent can't see styles it might edit. | **P0** |
| `styles --in` | List the doc's defined paragraph/character/table styles + theme fonts, so ops can reference valid style names. | P2 |
| `validate --in --ops` | Static lint of an ops file (schema, unit keys, known op names) before `apply`. | P2 |

---

## Ops

### Built (text-preserving)
| Op | What it does |
|----|--------------|
| `replace` | Run-split-aware text replace at a resolved target; reports MIXED-FORMAT |
| `append_run` | Add a run to a paragraph, cloning a ref run's `rPr` |
| `append_paragraph_after` | Clone an anchor paragraph, retext it |
| `append_row` | Clone the last table row, fill it |
| `set_cell` | Coordinate-addressed cell overwrite (no uniqueness needed) |
| `insert_row_at` | Insert a row at an index, cloning a body row's structure |
| `delete_row` | Remove a row (refuses header 0 unless `allow_header`) |
| `insert_table` | Clone an existing table's style into a new table |
| `insert_heading` | Clone an existing `Heading N` paragraph's style |
| `insert_image` | Real inline picture at an anchor (`after`/`replace`, explicit size) |

### Proposed — Structure / deletion (symmetry gaps)
| Op | What it does | Priority |
|----|--------------|----------|
| `delete_paragraph` | Remove a resolved paragraph (guard: refuse last-in-cell, refuse empty target) | **P0** |
| `delete_table` | Remove a whole table by header/near resolution | P1 |
| `delete_run` | Remove a specific run within a resolved paragraph (by text or index) | P2 |
| `move_paragraph` | Relocate a paragraph before/after another anchor | P3 |

### Proposed — Style editing (opt-in family; the "style editing" ask)
| Op | What it does | Priority |
|----|--------------|----------|
| `set_run_format` | On a resolved target span: set/clear `bold/italic/underline/strike/color_rgb/highlight/size_pt/font_name`. Only the keys given change; others untouched. | **P1** |
| `set_paragraph_style` | Change a paragraph's named style (`Normal`→`Heading 2`, apply a list style). Validated against `styles` list. | P1 |
| `set_paragraph_format` | Alignment (`left/center/right/justify`), space before/after, line spacing, indent (explicit units). | P2 |
| `set_cell_format` | Cell shading (fill color), vertical alignment, cell text color/bold via first run. | P2 |
| `clear_direct_format` | Strip direct run formatting so text falls back to its style (the inverse tool). | P3 |

### Proposed — Tables (beyond clone)
| Op | What it does | Priority |
|----|--------------|----------|
| `merge_cells` | Merge a `(r1,c1)`–`(r2,c2)` rectangle (horizontal/vertical span) | P2 |
| `set_column_width` | Explicit column width in units | P2 |
| `set_table_style` | Apply a named table style to an existing table | P2 |
| `insert_column` / `delete_column` | Column-level structural edits | P3 |
| `sort_rows` | Reorder body rows by a key column (deterministic) | P3 |

### Proposed — Rich content
| Op | What it does | Priority |
|----|--------------|----------|
| `insert_list` | Insert bullet/numbered list items after an anchor, cloning an existing list paragraph's numbering (needs a list to clone, like tables/headings) | P1 |
| `insert_hyperlink` | Add a real `w:hyperlink` run (display text + URL) at an anchor | P2 |
| `insert_page_break` / `insert_section_break` | Structural breaks at an anchor | P3 |
| `insert_footnote` | Add a footnote reference + body | P4 |
| `insert_toc_field` | Insert/refresh a Table-of-Contents field | P4 |
| `set_bookmark` / `insert_cross_reference` | Bookmarks and refs | P4 |

### Proposed — Document-level
| Op | What it does | Priority |
|----|--------------|----------|
| `set_header_text` / `set_footer_text` | Resolve + retext header/footer runs (extends current text ops to a first-class op) | P2 |
| `set_core_property` | Title/author/subject/keywords metadata | P3 |
| `replace_all` | Batch text replace across whole doc (guarded, reports every hit) | P3 |
| `set_page_setup` | Margins/orientation/size (explicit units) | P4 |

---

## Cross-cutting reader upgrade (do first — unblocks style ops)

`reader.read_structure` currently returns per paragraph: `{index, style, runs (count), text}`
and per table: `{index, rows, cols, header, data}`. To edit styles the agent must first *see*
them. Add (behind a `--format` flag so default output stays lean):

- **per run**: `{text, font, size_pt, bold, italic, underline, color, highlight}`
- **per paragraph**: `alignment`, `numbering` (list id/level if any), `is_empty`
- **per cell**: shading fill, first-run format
- keep `RunFmt` as the single formatting struct; extend it (`underline`, `strike`,
  `highlight`) rather than adding a parallel type.

---

## Suggested build order (waves)

- **Wave 1 (P0 — visibility & symmetry):** `read --format`, extend `RunFmt`,
  `delete_paragraph`. Small, high leverage, unblocks the rest.
- **Wave 2 (P1 — the style-editing ask):** `set_run_format`, `set_paragraph_style`,
  `insert_list`, `delete_table`.
- **Wave 3 (P2 — layout & tables):** `set_paragraph_format`, `set_cell_format`,
  `merge_cells`, `set_column_width`, `set_table_style`, `insert_hyperlink`, `styles`
  command, `set_header_text`/`set_footer_text`.
- **Wave 4 (P3+):** breaks, columns, metadata, footnotes, TOC, bookmarks.

Each wave: add op → playbook schema entry → tests → update `SKILL.md` op list.
