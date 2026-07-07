# docx-surgeon — Run-split-aware surgical Word editor (design)

**Date:** 2026-07-04
**Status:** Approved design → ready for implementation plan
**Author:** Wirat Phapisarn (with Claude)

## 1. Problem & goal

We are converting the AI-part FSD content (`agent-workflow/deliverable-fsd/artifact/ai-fsd.md`,
1362 lines of Markdown) into an existing, professionally-styled Word document
(`agent-workflow/deliverable-fsd/artifact/ai-fsd-superpower.docx`).

The `.docx` is a **mid-conversion copy of the CS (storefront) FSD**: its title/Document
Information already say "for AI Part / FSD-20260704", but the body sections
(`2.1 [CS] Product Catalog`, `2.2 [CS] Product Detail (S5)`, …) still hold storefront
content. Its styled skeleton (Heading 1/2/3, `Browallia New`, `Table Grid` tables, figures,
headers/footers) is exactly the target formatting; only the **text** must change to the AI content.

**Goal:** a **surgical REPLACE/APPEND toolkit** that edits text inside the `.docx` while
preserving every run's formatting, driven by a declarative operations file, with
STOP-on-ambiguity safety. This is **working model (B)** + **driver (1)** from brainstorming:
the user authors an ordered ops file; one run applies it and prints a per-edit report.

### Non-goals
- No Markdown rendering. `**`, `#`, `|`, `` ` ``, `-`, `1.`, links are plain characters; the
  engine never turns Markdown syntax into Word formatting, headings, lists, or tables.
- No one-shot auto-conversion / fuzzy CS→AI mapping (explicitly rejected in brainstorming).
- No re-styling, re-flowing, resizing, or "improving" untargeted content.
- No deleting/re-inserting tables, rows, columns, or cells.

## 2. Core technical risk: run splitting (verified)

Word shreds a single logical line into many runs. Verified in the target doc:
- `FSD-20260704` → runs `['\tFSD-2026070', '4']` (value split across 2 runs).
- `B2B` → `['B','2','B']`; `BRD` is its own run; every Latin token inside a Thai sentence
  becomes a separate run.

Therefore a naïve `run.text.replace()` misses most targets. REPLACE **must** operate on the
concatenated paragraph text with a char→run boundary map, then act on the run span the match covers.

### Verified python-docx mechanics (research probes, on a temp copy)
1. Setting `run.text = "..."` **keeps** the run's `<w:rPr>` (font/size/bold/italic/color). ✅
   → REPLACE rewrites a run's text; it never creates a new run or a default-styled run.
2. A target can span runs; we can map char offset → run index. ✅
3. `copy.deepcopy(anchor._p)` + `anchor._p.addnext(new_p)` yields a new paragraph that inherits
   the anchor's `pPr` (style) and runs' `rPr`. ✅ → APPEND-paragraph.
4. `copy.deepcopy(row._tr)` + `row._tr.addnext(new_tr)` clones a table row with borders/shading/
   widths intact. ✅ → APPEND-row (needed: AI pages have more FR/field rows than CS).
5. Targets can also live in **section headers/footers** (5 header paragraphs exist). Search scope
   must include them. No nested tables in the sampled tables.

## 3. Architecture (isolated units)

1. **`docx_surgeon.py` — engine.** Pure python-docx; no Markdown, no I/O side effects beyond the
   `Document` it is handed. Public API:
   - `find(doc, target, scope=None, near=None, occurrence=None) -> list[Location]`
     Searches: body paragraphs, every table cell's paragraphs (recursively), and each section's
     header/footer paragraphs. A `Location` records the paragraph, its container label
     (e.g. `Heading 3 '2.0.1 Overview'`, `table[4] r3c0`, `header`), and the run span of the match.
   - `replace(location, new, strip_markdown=False) -> ReplaceResult` — span-aware, format-preserving.
   - `append_run(location, text, ref_run=None)` — new run, rPr deep-copied from a reference run.
   - `append_paragraph_after(anchor_location, text)` — deepcopy anchor `<w:p>`, keep style+rPr.
   - `append_row(table_location, cells: list[str])` — deepcopy last/template `<w:tr>`, keep formatting.
2. **`ops.yaml` — driver input.** Ordered list of operations (schema in §5). Human-auditable, re-runnable.
3. **`apply_ops.py` — runner.** Loads the doc → executes ops in order → prints the per-op report
   (§6) → writes to a **new** file (`--out`, default `<input>.built.docx`); never overwrites the
   input. `--dry-run` prints the report and the formatting it *would* preserve, without saving.

## 4. Behavior rules (from the user's instruction set)

- **REPLACE** rewrites the matched span in place. New text lands in the run where the match
  **starts** and inherits that run's rPr. Prefix (text before the match in the first run) and
  suffix (text after the match in the last run) are retained; fully-covered middle runs are blanked.
- **APPEND** continues the existing run/paragraph/row style; never starts a default-styled paragraph.
- Text length may differ; the engine never resizes cells, changes column widths, or alters wrapping.
- **Tables:** edit only characters inside the target cell. Never change row/column count except via
  the explicit `append_row` op. Never touch merged-cell structure, borders, or shading.
- **Ambiguity:** `find` counts all matches in scope. **0 matches → STOP** (report "not found").
  **>1 matches → STOP** and list every candidate with its location, unless the op disambiguates via
  `scope` (`heading|table|body|header|footer`), `near` (nearest to a given anchor text), or
  `occurrence: n`.
- **Report only real success:** after a REPLACE, re-read the run's rPr and assert font/size/bold/
  italic/color are unchanged from the original snapshot; only then mark the op `OK`. If the matched
  span crossed runs with **different** formatting, apply using the first run's format and emit a
  `⚠ MIXED-FORMAT` warning (the op is flagged for human eyeball, not silently "successful").

## 5. Ops file schema (YAML)

```yaml
# each entry is one surgical edit, applied top-to-bottom
- op: replace
  target: "2.1 [CS] Product Catalog"
  new:    "2.0 [Chatbot] Customer Chat"
  scope:  heading          # optional disambiguator: heading|table|body|header|footer
  # near / occurrence also available

- op: append_paragraph_after
  anchor: "2.0.1 Overview"           # existing paragraph text (must be unique in scope)
  text:   "หน้าจอ Customer Chat ใช้สำหรับ..."   # plain text; no markdown

- op: append_run
  target: "Prepared By\t\tWirat Phapisarn"   # paragraph to extend
  text:   " (AI Part)"

- op: append_row
  table:  { header: ["ID", "Requirement"], near: "2.0.2 Functional Requirement" }
  cells:  ["FR-CC-01", "ผู้ใช้ที่ล็อกอินสามารถส่งข้อความ..."]

# global options may be set via CLI flags or a leading `config:` block:
#   strip_markdown: true   -> remove **,#,`,-,| marks from inserted text (never adds formatting)
```

Rules: `target`/`anchor` must resolve to exactly one location (after disambiguators) or the op
STOPs. `append_row.table` is located by its header row (and optional `near`). `cells` length must
equal the table's column count.

## 6. Per-op report format

```
[3] REPLACE  OK
    where:    Heading 2  '2.1 [CS] Product Catalog'  (para 22)
    span:     runs [0]        (single run)
    changed:  "2.1 [CS] Product Catalog" -> "2.0 [Chatbot] Customer Chat"
    preserved: Browallia New 14pt, bold, theme-default color

[7] REPLACE  ⚠ MIXED-FORMAT (verify)
    where:    Normal 'เอกสาร...BRD' (para 16), span runs [4,5] (formats differ: normal|bold)
    applied first-run format (Browallia New 14pt, normal)

[9] REPLACE  STOP: target "Overview" found 13 times — add scope/near/occurrence
```

`apply_ops.py` exits non-zero if any op STOPs (nothing is saved), so a broken ops file never
produces a half-written document.

## 7. Testing & validation

- **Synthetic fixture:** build a small `.docx` in code with deliberately split runs (mimic
  `B/2/B`, `\tFSD-2026070`+`4`) covering: single-run replace, cross-run replace, mixed-format span
  (asserts warning), header/footer replace, table-cell replace, and all three APPEND forms.
- **Round-trip invariant:** a `target == new` no-op must leave the run's `<w:rPr>` XML byte-identical.
- **Post-apply validation** (runner `--verify`): reopen the output and assert — targets gone / new
  text present; paragraph **style names unchanged**; table row/col counts changed **only** where an
  `append_row` ran; document opens without repair prompt (valid OOXML).
- All work happens on a copy; the source `.docx` is never edited in place.

## 8. Deliverables

All tooling lives under `meowskills-docx/` (repo root):

- `meowskills-docx/docx_surgeon.py` (engine)
- `meowskills-docx/apply_ops.py` (runner, `--dry-run`/`--out`/`--verify`)
- `meowskills-docx/tests/` (synthetic-fixture unit tests)
- `meowskills-docx/ai-fsd.ops.yaml` (the actual conversion ops for
  `agent-workflow/deliverable-fsd/artifact/ai-fsd-superpower.docx` — authored iteratively; out of
  scope for the engine implementation itself)
- `meowskills-docx/README.md` (usage: authoring ops, dry-run, apply, verify)
