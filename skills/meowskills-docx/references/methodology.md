# Skill Design Methodology — how docx-surgeon was built (and how to build the next one)

> A transferable reference. `design.md` is the *internals of this skill*; this file is the *method*
> that produced it — the principles and the process you can reuse to grow docx-surgeon or author a
> new "master" skill of the same shape. Written from the actual build of the `diff` command and the
> `set_cell` / `insert_row_at` / `delete_row` / `insert_table` / `insert_heading` ops.

## 0. What kind of skill this is

A **deterministic capability skill**: a thin agent-facing contract (`SKILL.md`) over a real,
tested executable (`agent.py` + `docx_surgeon/`). The LLM decides *what* to change; the code decides
*how*, and enforces the rules. The skill is trustworthy because its guarantees are **exit codes and
assertions**, not prose the model may ignore. If a rule matters, it lives in code and a test —
never only in a paragraph.

## 1. Prime directive first

Every skill needs one non-negotiable invariant that outranks helpfulness. Here it is
**formatting preservation**: the Word doc is the only source of formatting; inserted text inherits
the run/cell it lands in; Markdown marks are plain characters, never formatting. Name yours
explicitly and let it settle every judgment call. When a feature can't honor it, the feature is
wrong — not the directive. (`insert_table`/`insert_heading` *clone* an existing element rather than
building one from defaults precisely because of this.)

## 2. Determinism over inference (the core mandate)

Prefer, in order: **exact string / coordinate → regex → set operations / structural diff → cloning
existing XML → (only if unavoidable) model inference.** The edit path has **no LLM in it**. Concretely:

- **Parse with regex, not a model.** `mdtable.py` reads Markdown tables/headings with pure line
  scanning: escaped-pipe aware, ragged-row normalizing, fenced-code aware. One parser feeds both
  `diff` and table ingest, so the two can never disagree about the source.
- **Compare with set math, not judgment.** `diff.py` pairs md↔doc tables by *header signature in
  document order* and diffs rows by an *ID key* (first column when unique), falling back to a
  full-row multiset. The result is reproducible byte-for-byte across runs.
- **Address by coordinate to kill ambiguity.** `replace` STOPs when the target text isn't unique
  (e.g. `IconButton` appears 40×). `set_cell {table,row,col}` sidesteps that entirely — a coordinate
  is always unique. Add the deterministic addressing path rather than making the fuzzy one smarter.
- **Preserve by cloning, not by re-authoring.** New rows/tables/headings are `copy.deepcopy` of an
  existing `<w:tr>`/`<w:tbl>`/`<w:p>`, so borders, widths, styles, and `rPr` come along for free.

Inference is a last resort, and when used it must be *checked* by deterministic code afterward.

## 3. Ops-as-data

Edits are a declarative YAML list, applied top-to-bottom, printing a per-op report. This makes work
**auditable** (read the diff before it runs), **re-runnable** (same ops → same doc), and **safe**
(all-or-nothing: any op STOPs → exit 1, nothing saved). When you add a capability, add an **op**, not
a bespoke script — it inherits the dry-run, the report, and the atomic-save guarantee automatically.
New verbs slot into the same `_apply` dispatch and the same `verify()` re-check.

## 4. Stop on ambiguity — never guess

`find`/`resolve` count *all* matches. 0 → STOP (not found). >1 → STOP and list candidates, unless the
op disambiguates (`scope` / `near` / `occurrence`, or a coordinate). Guardrails refuse dangerous moves
outright: `delete_row` won't drop the header row (without `allow_header`); `insert_row_at` won't go
before the header; bounds are checked and STOP out of range. A skill that guesses is a skill that
silently corrupts. Make the failure loud and empty-handed.

## 5. Two-way tooling: mutate *and* observe

A capability skill needs both a way to change state and a way to *verify* state independently.
docx-surgeon pairs every mutation with an observation command: `read` (structure), `find` (locate),
and — added in this build — **`diff`** (is the doc still faithful to the source?). The diff is what
turns "I think it's synced" into "exit 0 / exit 3." Build the observer even when only the mutator was
requested; it's how you (and the agent) know the mutator worked.

## 6. Process: the loop that produced these tools

1. **Ground in the real artifact.** Read the actual `.docx`/`.md` before designing. The 78-table,
   run-split reality dictated the design; assumptions would have missed it.
2. **Let the workaround name the tool.** Each new command came from a friction point hit in real use:
   a hand-written ID set-diff → `diff`; ambiguous `replace` on repeated cells → `set_cell`; "can't
   build a table" → `insert_table`. Ship the tool that removes the workaround you actually did.
3. **TDD, fixture-based.** Every op has a test built on a synthetic `.docx` with deliberately split
   runs. Write the test, watch it fail for the *right* reason, then implement. Two failures in this
   build were *correct signals* (a stripper eating heading numbers; a test doc missing a heading) —
   the tests earned their keep before the feature shipped.
4. **Prove on the real doc, not just the fixture.** Every op was dry-run and applied against the
   actual 78-table template, reopened, and verified — that's how the `near`-ranking bug surfaced
   (comparing table-list index vs paragraph-list index; fixed with a unified document-order map).
5. **Fix latent bugs you cross.** A "master" skill is reliable end-to-end; when a pre-existing defect
   undermines a new op, fix it and add a regression test rather than working around it.
6. **Document by delta.** Update `SKILL.md` (agent contract), `references/playbook.md` (ops schema +
   report), and `README.md` (human quickstart) in lockstep with the code, so the three never drift.

## 7. Checklist for the next capability

- [ ] Does it honor the prime directive? If not, redesign it so it does (clone, don't author).
- [ ] Is there a deterministic addressing/parsing path (coordinate/regex/set) before any inference?
- [ ] Is it an **op** (auditable, dry-runnable, atomic) — not a side script?
- [ ] Does it STOP loudly on ambiguity / out-of-bounds, with candidates listed?
- [ ] Is there an **observer** (`read`/`find`/`diff`) that proves it worked?
- [ ] Fixture test written first, failing for the right reason, then green?
- [ ] Proven on a real document, not only the synthetic fixture?
- [ ] `SKILL.md` + `playbook.md` + `README.md` updated in the same change?
- [ ] `PYTHONPATH=. pytest` green?
