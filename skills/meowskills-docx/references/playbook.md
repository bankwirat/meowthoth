# Playbook — how to drive docx-surgeon

> Detailed operator reference for the `docx-surgeon` skill (see `../SKILL.md` for the summary).
> Run commands from the skill root (the folder containing `agent.py`).

You (the Claude CLI agent) are the operator of this toolkit. Read this before editing any `.docx`.

## Prime directive

**Formatting preservation overrides everything, including helpfulness.** You edit *text* inside an
existing Word document; you never restyle it. The Word document is the ONLY source of formatting —
new text inherits bold/italic/color/font/size from the Word run or cell it lands in, never from the
Markdown source.

## What this repo does

`docx_surgeon` performs run-split-aware, format-preserving **REPLACE** and **APPEND** on a `.docx`,
driven by a declarative YAML ops file (`apply_ops.py`). Background + rationale:
`../docs/superpowers/specs/2026-07-04-docx-surgeon-design.md`.

Current job: the source `.docx` in `input/` is a **styled copy of the CS (storefront) FSD** being
retargeted to the **AI part**. Its skeleton (Heading 1/2/3, `Browallia New`, `Table Grid`, figures,
headers/footers) is the desired formatting; only the body *text* must become the AI content from the
`.md` in `input/`. (Read both from `input/`; write results to `output/`.)

## Non-negotiable rules

1. **No Markdown rendering.** `**`, `#`, `|`, `` ` ``, `-`, `1.`, links are plain characters. Strip the
   marks and insert the underlying words (use `strip_markdown: true` on an op, or `strip_md()`).
   Never turn Markdown syntax into a heading, list, bold, or table.
2. **Scope = REPLACE and APPEND only.** Do not fix, rephrase, reformat, or "improve" anything you were
   not explicitly told to change.
3. **REPLACE** rewrites the matched run span in place → inherits the first run's format. **APPEND**
   continues the existing run/paragraph/row style; never a default-styled paragraph.
4. **Tables:** edit only characters inside the target cell. Never delete/re-insert a table, row,
   column, or cell. Add rows only via the `append_row` op. Never change row/col count, merged cells,
   borders, shading, or dimensions. Text length may differ — do not resize/rewrap to compensate.
5. **Ambiguity → STOP.** If a target is not found or matches more than once, the tool raises and
   nothing is saved. Do NOT guess. Report the candidates and ask which one (or add a disambiguator).
6. **Never edit the source in place.** Always `--out` to a new file; keep the original intact.
7. **Report only real success.** After a REPLACE the tool re-reads rPr and only reports `OK` if the
   formatting survived. A `⚠ MIXED-FORMAT` line means the match crossed runs with different formats —
   surface it to the human to eyeball; do not silently call it done.

## The tool: `agent.py`

You drive everything through one CLI, `agent.py`. **Every command prints JSON to stdout** — call it
with the Bash tool and parse the JSON, exactly like a LangChain/function-calling tool. Run from
`meowskills-docx/` with `PYTHONPATH=.` (or `cd meowskills-docx-surgeon` first). First run: `pip install -r requirements.txt`.

### Folders — always use `input/` and `output/`

- **`input/`** holds the source files for the job: the `.docx` you edit and the source text (`.md`)
  whose content you insert. **Do not assume filenames — discover them:** `ls input/`. Whatever `.docx`
  is in `input/` is the source doc; whatever `.md` is in `input/` is the content to insert.
- **`output/`** is where every built result is written (`--out output/<name>.docx`). Never write back
  into `input/`; never overwrite the source.
- `.docx` files in both folders are git-ignored (large binaries); the folders themselves are tracked.

### Tool registry (invoke via Bash; consume the JSON result)

```
TOOL  read   —  inspect the document so you can choose exact targets/anchors
  cmd:    python agent.py -r --in <FILE> [--grep <TEXT>]
  params: in (required) = path to the .docx ; grep (optional) = only items containing this text
  returns:{ paragraphs:[{index,style,runs,text}], tables:[{index,rows,cols,header,data}],
            headers_footers:[{where,text}] }
  use:    ALWAYS read (or grep) first to find the unique string you will target. `runs` tells you
          how badly a line is split; the engine handles the split, you just need the visible text.

TOOL  find   —  check a target resolves to exactly one location before you edit
  cmd:    python agent.py find --in <FILE> --target <TEXT> [--scope heading|table|body|header|footer]
  returns:{ target, count, status: ok|not_found|ambiguous, matches:[{container,kind,start}] }
  exit:   2 when status != ok. If ambiguous -> narrow with --scope, or add near/occurrence in the op.

TOOL  diff   —  deterministic md<->docx divergence report (no LLM, pure regex + set ops)
  cmd:    python agent.py diff --in <FILE> --md <SRC.md> [--strict]
  returns:{ in_sync, summary:{...counts...}, tables:[{header,doc_index,status,only_in_md,
            only_in_doc,changed:[{key,md,doc}]}], extra_doc_tables:[...], headings:{only_in_md,only_in_doc} }
  exit:   3 when --strict and not in_sync (else 0).
  how:    md tables pair to doc tables by header signature in document order (k-th md table with
          header H -> k-th doc table with header H). Rows diff by ID key (first column when unique),
          else by full-row multiset. Headings diff as (level,text) sets. Use it BEFORE a resync to
          see exactly what to patch, and AFTER to confirm you reached in_sync.

TOOL  apply  —  apply a YAML ops file (the actual edits)
  cmd:    python agent.py apply --in <FILE> --ops <OPS.yaml> [--out <OUT>] [--dry-run] [--verify]
  returns:{ status: ok|STOP, report:[...lines...], verify_issues:[...] }   (STOP -> exit 1, nothing saved)
  use:    ALWAYS --dry-run first, read the report, then re-run with --out (+ --verify) to write.

TOOL  emit   —  write a byte-for-byte copy of a finished doc to output/
  cmd:    python agent.py emit --in <FILE> --out <OUT>
```

> Invoke with **`python3`** (the shebang is `python3`; a bare `python` may not exist on the host).

### Loop you follow every time

1. `agent.py -r --grep "<section>"` → find the unique target/anchor strings.
2. (optional) `agent.py find --target "<t>"` → confirm exactly one match; if `ambiguous`, add
   `scope`/`near`/`occurrence`.
3. Write/extend `ai-fsd.ops.yaml` for **one small batch** (e.g. a single FSD section).
4. `agent.py apply --ops ai-fsd.ops.yaml --dry-run` → read the report. Any `STOP` → fix the ops.
   Any `⚠ MIXED-FORMAT` → flag it to the human before applying.
5. `agent.py apply --ops ai-fsd.ops.yaml --out output/<name>.docx --verify` → write + validate.
6. Repeat for the next batch. **Never attempt the whole document in one blind pass.**

Concretely — discover the files first, then use them (never hard-code names):
```bash
ls input/                                   # see what's there
SRC=$(ls input/*.docx | head -1)            # the source .docx
MD=$(ls input/*.md | head -1)               # the content to insert
OUT="output/$(basename "${SRC%.docx}").built.docx"

python agent.py -r    --in "$SRC" --grep "Product Catalog"
python agent.py apply --in "$SRC" --ops ai-fsd.ops.yaml --dry-run
python agent.py apply --in "$SRC" --ops ai-fsd.ops.yaml --out "$OUT" --verify
```
Results go to `output/`; the source in `input/` is never overwritten.

## Ops schema (`ai-fsd.ops.yaml`)

```yaml
- op: replace
  target: "2.1 [CS] Product Catalog"          # exact current text; must resolve to ONE location
  new:    "2.0 [Chatbot] Customer Chat"        # plain text (already Markdown-stripped)
  scope:  heading            # optional: heading|table|body|header|footer
  # near: "2.0.1 Overview"   # optional: pick the match nearest this anchor text
  # occurrence: 2            # optional: pick the Nth match
  # strip_markdown: true     # optional: strip md marks from `new` before inserting

- op: append_run                 # extend a paragraph/cell, inheriting its last run's format
  target: "Prepared By\t\tWirat Phapisarn"
  text:   " (AI Part)"

- op: append_paragraph_after     # new paragraph after an anchor, same style as the anchor
  anchor: "2.0.1 Overview"
  text:   "หน้าจอ Customer Chat ใช้สำหรับ..."

- op: append_row                 # clone the table's last row, keep borders/widths, fill cells
  table: { header: ["ID", "Requirement"], near: "2.0.2 Functional Requirement" }
  cells: ["FR-CC-01", "ผู้ใช้ที่ล็อกอินสามารถส่งข้อความ..."]

- op: set_cell                   # overwrite ONE cell by coordinate — no target-uniqueness needed
  table: { header: ["ID", "Requirement"], near: "2.0.2 Functional Requirement" }
  row: 1                         # 0 = header row
  col: 1
  value: "ผู้ใช้ที่ล็อกอิน..."
  # strip_markdown: true         # optional

- op: insert_row_at              # insert a body row at index (1..len), cloning a body row's format
  table: { header: ["ID", "Requirement"], near: "2.0.2 Functional Requirement" }
  index: 1                       # >=1 (never before the header); == len appends
  cells: ["FR-CC-00", "..."]

- op: delete_row                 # remove one row; refuses header row 0 unless allow_header: true
  table: { header: ["ID", "Requirement"], near: "2.0.2 Functional Requirement" }
  row: 3

- op: insert_table               # NEW table after an anchor, CLONING an existing table's style
  anchor: "2.0.2 Functional Requirement"
  header: ["ID", "Requirement"]
  rows:
    - ["FR-CC-01", "..."]
    - ["FR-CC-02", "..."]
  # template_table_index: 2      # optional: which table to clone style from (default: first w/ same col count)
  # strip_markdown: true

- op: insert_heading             # NEW heading after an anchor, CLONING an existing heading's style
  anchor: "2.0.1 Overview"
  text:   "2.0.2 Functional Requirement"
  level:  3                      # clones the first existing "Heading 3"

- op: insert_image               # a REAL inline picture at an anchor (deterministic: fixed bytes + size)
  anchor: "(รูปที่ n หน้าแชทฝั่งลูกค้า — แนบภายหลัง)"
  image:  "input/fig-customer-chat.png"
  mode:   replace                # replace = fill the placeholder in place (keeps its pPr);
                                 # after = add the figure in a cloned paragraph below the anchor (default)
  width_cm: 15                   # one of width_{cm|in|pt|emu}; height_* optional (else auto-scales)
```

Rules: `target`/`anchor` must be unique in scope (else STOP). `cells` length must equal the table's
column count. A `table:` spec is found by its header row (add `near` if the header is not unique) or
you may pass a bare integer table index. `set_cell`/`delete_row`/`insert_row_at` guard their bounds
and STOP out of range. `insert_image` STOPs if the image file is missing or `mode` is not after|replace;
sizes are explicit lengths only (never guessed). `insert_table`/`insert_heading` CLONE formatting from an existing table/heading
in the doc, so one of that kind must already exist (a from-blank build needs a styled skeleton).
`near` ranks tables against the anchor in a **unified document-order index**, so "nearest table to
this heading" is exact even when many tables share a header.

## Reading the report

```
[3] REPLACE  OK
    where:    Heading 2 '2.1 [CS] Product Catalog' (para 22)
    changed:  '2.1 [CS] Product Catalog' -> '2.0 [Chatbot] Customer Chat'
    preserved: Browallia New, 14pt, bold           <- success only if formatting carried over

[7] REPLACE  ⚠ MIXED-FORMAT (verify)                <- span crossed differing formats; human-check
[9] REPLACE  STOP: target 'Overview' found 13 times <- add scope/near/occurrence; nothing saved
```

`apply_ops.py` exits non-zero if any op STOPs, and saves nothing — so a broken ops file never
produces a half-written document.

## When you get stuck

- **Target not unique / not found** → do NOT guess. Show the human the candidate locations
  (`python -c` a quick `find(doc, target)` if needed) and ask, or add `scope`/`near`/`occurrence`.
- **Run-split surprise** → the engine already handles targets split across runs; if a target still
  isn't found, the visible text may contain a hidden character (non-breaking space, soft hyphen) —
  inspect the runs before assuming the tool is wrong.
- **Tests** (`PYTHONPATH=. pytest -v`) are the spec of behavior; if you change the engine, keep them green.

## Files

- `agent.py` — the tool CLI you invoke (read/find/apply, JSON out). **This is your entrypoint.**
- `apply_ops.py` — library the `apply` command uses (`run`, `verify`).
- `docx_surgeon/` — engine: `reader` (read), `locate` (find/resolve), `edit` (replace/append), `tables`.
- `ai-fsd.ops.yaml` — the ops you author for the current conversion.
- `input/` — source `.docx` + `ai-fsd.md` you read/edit from. `output/` — where built results are written.
