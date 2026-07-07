---
name: write-td
description: Use when writing, drafting, or completing a PTTEP SAP S/4HANA Technical Design (TD / Technical Specification) document from a functional spec or WRICEF requirement. Routes by WRICEF type (Report / Interface / Enhancement / Form / Workflow / Conversion) and sub-variant (Fiori-RAP / SAC / ALV report; inbound/outbound iDoc/CPI-REST/proxy/file interface; Adobe/Smartform; BAdI/user-exit/custom-field enhancement) to the matching instruction module + fill-in skeleton. Trigger on "write a TD", "draft the technical design", "create the WRICEF spec", or when given a WRICEF ID like XX-Y-NNN.
---

Returning the markdown body directly (not writing a file, per instructions).

# write-td — PTTEP SAP S/4HANA Technical Design Authoring

## Project SSOT — `.backbone/` (READ FIRST — overrides the output-path text below)

Every project material and deliverable lives under **`<project>/.backbone/`**, the single
source of truth. This **overrides** every `<app>/output/…` path mentioned later in this file —
read those as the mapped `.backbone/` path below.

**Inputs (resolve from here; if missing → STOP and ask, never invent):**
- Functional Spec / WRICEF requirement → `.backbone/materials/specs/`
- House-style / reference docs → `.backbone/materials/refs/`

> If the functional spec for the WRICEF ID is **not** in `.backbone/materials/specs/`, do not
> guess or fabricate content — stop and ask: *"I need the functional spec for `<WRICEF-ID>`.
> Point me to it or paste it and I'll save it to `.backbone/materials/specs/`."*

**Outputs (write ONLY here — one folder per deliverable):**
```
.backbone/artifacts/<WRICEF-ID>/
├── sections/NN-name.md        # per-section SSOT   (was <app>/output/sections/)
├── media/*.png                # rendered diagrams
├── manifest.json              # section contract
└── PTTEP_SHANA_TD_<...>.md    # assembled deliverable (was <app>/output/…)
```
Wherever this file says `<app>/output/…`, substitute `.backbone/artifacts/<WRICEF-ID>/…`, and run
`assemble-md.py` against that folder.

**Manifest:** after writing, record the deliverable + its source spec (path + `sha256`) +
`"generated_by": "backbone:write-td"` in `.backbone/index.json`.

> Skill knowledge (`agents/td-authoring/`, `variant-*.md`, `skeletons/`, the helper scripts) is
> **not** project material and does **not** live in `.backbone/`.

## When to use this skill

Invoke this skill whenever the user wants to **write, draft, author, or generate a Technical Design (TD) / Technical Specification document** for the PTTEP SAP S/4HANA (SHANA) implementation — typically translating a Functional Spec (FD), BPE/Blueprint, or a WRICEF request into the standard PTTEP TD deliverable.

Trigger phrases include: "write a TD", "draft the technical design", "turn this FD into a technical spec", "create the TD for FIAP-I-001", "technical spec for this report/interface/enhancement/form/conversion/workflow", or pasting a functional spec and asking for the design document.

Do **not** use this skill for: writing the Functional Spec itself, unit-test workbooks, or Blueprint/BPE PDFs (those are separate deliverables with their own templates).

## Execution model (READ FIRST)

The **authoritative, evidence-extracted section instructions** live in the repo at
**`agents/td-authoring/`** (mined from 230 delivered TDs; see `agents/td-authoring/METHODOLOGY.md`
and `_shared/census.md`). Treat **`agents/td-authoring/AGENT.md` as the routing + composition
source of truth** — the `variant-*.md` / `common-sections.md` / `skeletons/` files in this skill
remain as supporting reference, but when they conflict with `agents/td-authoring/`, the latter wins.

**Default to a parallel workflow fan-out** — one subagent per in-scope section — unless the user
asks for inline/sequential. Steps:

1. **Read `agents/td-authoring/AGENT.md`** first. Detect the WRICEF type (ID letter) + sub-variant +
   document variant (standard / SAC / interface) using its routing tables.
2. **Determine which sections fire** for this WRICEF type (the 7 constant envelope sections + the one
   variant middle block; for SAC reports use `SAC-report-dashboard/` instead of Report Details).
3. **Compose each section's subagent prompt** per AGENT.md's 3-layer rule:
   `_shared/conventions.md` + `<section>/base.md` + `[WRICEF overlay]` + `[UI overlay]`
   (overlays only where they exist — see each folder).
4. **Run a Workflow** that dispatches one subagent per firing section in parallel, each handed its
   composed prompt + the functional-spec inputs, writing its section's markdown.
5. **Assemble** the section outputs into the full TD ordered per the template, then apply the global
   conventions and filename rule below. **The assembled Markdown (`.md`) is the deliverable.**
6. **Do NOT generate the `.docx`.** ⚠ Word/`.docx` output is **currently disabled (the pipeline is
   broken)** — see **"⚠ Output is MARKDOWN ONLY"** below.

> Honest limitation carried over from the corpus: **Workflow (S7) and Conversion (S8) have zero sample
> evidence** — their instruction files are template-only stubs flagged `⚠ NO SAMPLE EVIDENCE`. Author
> them best-effort from the template and tell the user they are unvalidated.

The detailed routing/convention reference below still applies and is consistent with the new system;
use it when you need the specifics inline.

## Authoring workflow

1. **Identify the WRICEF type and sub-variant** using the VARIANT ROUTING table below (from the request, the FD, or the WRICEF ID letter).
2. **Load `common-sections.md`** — it governs S1, S2, S3, S10, S11, S12, S13 for every TD regardless of type.
3. **Load the matching `variant-*.md`** module for the type-specific block (exactly one of S4–S9).
4. **Load the matching skeleton** from `skeletons/` (`common.md` plus the one variant skeleton) and fill it.
5. **Apply global conventions** (filenames, versioning, namespaces, placeholders) throughout.
6. Emit the TD as Markdown named `PTTEP_SHANA_TD_<WRICEF ID>_<Description>_V<x.y>_<YYYYMMDD>.md`. **This `.md` is the final deliverable.**
7. **Do NOT produce a `.docx`.** ⚠ Word generation is currently disabled (broken) — see **"⚠ Output is MARKDOWN ONLY"** below.

## ⚠ Output is MARKDOWN ONLY — `.docx` generation is DISABLED (not working)

> **Status (as of 2026-06-30): the `.docx` pipeline is broken — do NOT run it.** The deliverable is the
> assembled **Markdown** TD `<app>/output/PTTEP_SHANA_TD_<...>_V<x.y>_<YYYYMMDD>.md`, built from the
> per-section `.md` files in `<app>/output/sections/`. **Those section `.md` files are the single source of
> truth** (not the `.docx`).
>
> - **Do NOT run** `render-engine/run.py`, `compile-output.sh`, or `fill_template.py`, and do **not** build
>   per-section or full `.docx` files until the pipeline is fixed.
> - **Diagrams:** keep them as fenced ```mermaid blocks directly inside the section `.md` (they render in
>   GitHub / VS Code / any mermaid-aware viewer). Do **not** convert them to PNG image refs and do **not**
>   round-trip them through `.docx`.
> - **To produce/refresh the deliverable:** edit the section `.md` files, then assemble (front matter +
>   sections in manifest order, leading per-section H1 stripped, `na` sections stubbed) into the full `.md`.
>   No diagram pre-render and no docx step are needed. Use the helper:
>   `python3 ${CLAUDE_PLUGIN_ROOT}/skills/write-td/assemble-md.py <app-dir> ["<base name>"]` — it preserves existing
>   hand-tuned front matter (or synthesizes it from `manifest.json` cover) and rebuilds the section bodies
>   from `<app>/output/sections/`.
> - **Known breakage (why it is disabled):** `render-engine/run.py` injection drops the embedded diagrams
>   from the compiled Word file, and round-tripping a section through `.docx` corrupts its markdown —
>   fenced ```mermaid blocks become indented code and image links become broken `.media/media/rIdNN.png`
>   artifacts.
>
> Everything below in this section and the next is the **archived (disabled) docx route**, kept for when the
> pipeline is repaired. Ignore it for now.

### Archived (disabled): producing the final `.docx` (fill the REAL template)

Do **not** use `pandoc --reference-doc` to make the Word file — it only copies styles and rebuilds the body, losing the cover page, boilerplate, and table layout. Instead fill the actual template with `fill_template.py` (uses python-docx; install with `pip install python-docx`).

```bash
# 1. Discover the exact fillable keys for the template you were given:
python3 fill_template.py --template <TEMPLATE>.docx --inspect > schema.json
#    -> lists every table label (+columns/row-labels) and every <Content> heading path

# 2. Emit a content.json matching those keys (see schema below), then:
python3 fill_template.py --template <TEMPLATE>.docx --content content.json --out <TD>.docx
```

**content.json schema** (every key optional — only what you supply is written; unfilled `<Content>` slots stay as template placeholders):
- `wricef_type` — ticks/sets the Object Overview "WRICEF Type".
- `overview` — `{row label: value}` for the Object Overview key/value table.
- `kv` — `{table_label: {row label: value}}` for other key/value tables (e.g. `enh_header`, `iface_systems`, `form_info`).
- `rows` — `{table_label: [{column: value}, ...]}` for list tables (e.g. `related_documents`, `terminology`, `report_selection_screen`, `data_new`). Body rows are overwritten top-down.
- `sections` — `{"H1 > H2 > H3": "narrative text"}` for the `<Content>` slots; a leaf heading name works when unambiguous. Newlines become line breaks.

The instruction modules tell you WHAT each table/section needs; `--inspect` tells you the exact KEY names for the specific template file. Match the WRICEF type's variant tables (Report → `report_*`, Interface → `iface_*`, Enhancement → `enh_*`, Form → `form_*`, Workflow → `wf_*`, Conversion → `conv_*`) plus the common tables (`object_overview`, `document_approval`, `revision_history`, `related_documents`, `terminology`, `data_*`).

> The template-index → label map in `fill_template.py` (`TABLE_LABELS`) is specific to the shipped PTTEP WRICEF template. If a different template revision is used, re-run `--inspect`; if labels read as `table_<n>`, update the map.

## Archived (disabled): output layout & docx compilation rule

**Layout — each section exists as BOTH a `.md` and a `.docx` in
`<app>/output/sections/`:**

```
<app>/output/sections/NN-name.md     # readable / git-diff mirror (working draft)
<app>/output/sections/NN-name.docx   # the SINGLE SOURCE OF TRUTH (deliverable)
<app>/output/sections/media/*.png     # rendered diagrams
<app>/output/PTTEP_SHANA_TD_<...>.docx # compiled full TD
```

> ⚠ **Superseded / disabled:** the `.docx` was previously the single source of truth and was rebuilt
> after every section change. That pipeline is **disabled** (see the banner above). The **section `.md`
> files are now the single source of truth**; after editing them, only **re-assemble the full `.md`** —
> do not render or rebuild any `.docx`.

### Renderers

There are two, in increasing fidelity:

1. **`compile-output.sh`** (pandoc) — fast; renders diagrams + per-section docx +
   a compiled body. **Does not keep the template cover page / TOC / doc-control
   tables.** Use for quick per-section previews.
2. **`render-engine/run.py`** (template-preserving, **deterministic, preferred for
   the deliverable**) — injects the authored sections into the REAL
   `template.docx`, keeping the cover page, Document Control / Revision History,
   and TOC. Driven by a JSON contract:
   - `render-engine/template-schema.json` — generated from the template by
     `extract-schema.py` (ground truth: valid section titles + fillable cover
     tables). Re-run `extract-schema.py` whenever the template changes.
   - `<app>/output/manifest.json` — authored contract: which sections fire, order,
     canonical `no`+`title`, source files, `na` status, and cover/doc-control
     values. Section headings come from the manifest (so numbering never drifts);
     the markdown's own leading H1 is stripped on inject.

   ```bash
   # diagrams first (B/W + ELK PNGs into sections/media/):
   ${CLAUDE_PLUGIN_ROOT}/skills/write-td/compile-output.sh <app-dir> "<base name>"
   # then the deterministic, template-preserving render:
   python render-engine/run.py <app-dir> "PTTEP_SHANA_TD_<WRICEF ID>_<Description>"
   ```

   `run.py` validates the manifest against the schema and fails loudly on an
   unknown section title or a missing author file. See `render-engine/README.md`.

Run the helper from the repo root:

```bash
${CLAUDE_PLUGIN_ROOT}/skills/write-td/compile-output.sh <app-dir> "PTTEP_SHANA_TD_<WRICEF ID>_<Description>"
# e.g.
${CLAUDE_PLUGIN_ROOT}/skills/write-td/compile-output.sh zscmime084 "PTTEP_SHANA_TD_IM-E-084_Upload Physical Inventory Count"
```

It (1) re-renders every ```mermaid block to `sections/media/*.png` using the
**B/W + ELK** `mermaid-config.json` (see `mermaid-config.md`), (2) builds a
per-section `.docx`, and (3) compiles the full TD `.docx` into `<app>/output/`.
All `.docx` use the **Arial 9** default body font. Diagram label / terseness
rules: see `terseness.md`. After running, confirm the compiled `.docx` exists and
report its path.

Every PTTEP TD is built from the **same 13-section spine**. The following are **COMMON** and authored identically across all WRICEF types (governed by `common-sections.md`):

- **S1** Object Overview (incl. 1.1 Related Documents, 1.2 Assumptions *(business)*, 1.3 Dependencies/Constraints *(business)*)
- **S2** Functional Overview (2.1)
- **S3** Technical Attributes (3.1 Attributes, 3.3 Dependencies/Pre-requisites *(technical S/N table)*, 3.4 Assumptions *(technical S/N table)*, 3.5 Technical Flow Diagram)
- **S10** Data Descriptions
- **S11** Usage Details
- **S12** Unit Test Specifications
- **S13** Appendix

**Exactly ONE** of the following is the **VARIANT block** for a given TD — author only the one that matches the WRICEF type, and mark the rest **N/A** (never delete their headings or empty template tables):

| Section | Variant | WRICEF letter |
|---|---|---|
| **S4** | Report | R |
| **S5** | Enhancement | E |
| **S6** | Form | F |
| **S7** | Workflow | W |
| **S8** | Conversion | C |
| **S9** | Interface | I |

> The Object Overview "WRICEF Type" row always lists **all six** types; the variant in scope is the one selected/bolded.
>
> The **SAC-Report** sub-variant renumbers the common 10-block: Data Descriptions → **Section 5**, Usage Details → **Section 6**, Unit Test Specs → **Section 7**, Appendix → **Section 8**; and inside Section 3 it renames 3.1.2 "Logical Database" → "Dataset / Datamart" and expands 3.1.4 Security into 3.1.4.1–3.1.4.4 (S/4HANA / FIORI Catalogue / BTP / GRC Access Risk). See `variant-report.md`.
>
> The **Conversion** variant carries its core metadata in **Section 8** (8.1 File Information, 8.2 File Structure, 8.3 Source/Target System, 8.4 Data Mapping). See `variant-conversion.md`.

## Authoritative rules (read first — these override any module if they conflict)

These resolve ambiguities found across the variant modules. When a module disagrees, follow this section.

1. **Keep the whole 13-section spine; stub what's out of scope with N/A at every subitem.** Every TD physically contains Sections 1–13. The **one in-scope variant section** (4/5/6/7/8/9) is authored with its **full sub-tree**. The **other five** variant sections are **generated in full too** — reproduce every sub-heading from that section's template and write an explicit **`N/A`** under each subitem — **no explanatory note**, just `N/A`. **Do NOT collapse an out-of-scope section to a single section-level N/A** — a downstream LLM parsing the `.md`/`.docx` must see `N/A` at *each* subitem so it does not hallucinate content into an empty sub-heading. Generate these stubs deterministically with `stub-na-section.py <stem> <no> "<ID>" "<active ref>"` (reads `templates/<stem>.md`). Never delete a common-section (1,2,3,10,11,12,13) heading or its empty template table.

   **Structure is test-enforced.** Per-section templates live in `templates/NN-*.md` (split from the master template by `split-template.py`; re-run it when the master changes). Validate any app's sections with `python3 validate_td.py <app-dir>` (unit + integration tests in `tests/test_validate_td.py`, run `PYTHONPATH=. pytest`): it fails if a section is missing any template heading, or if an out-of-scope section has a subitem not marked N/A.

2. **RAP architecture is documented once, in the in-scope section — never scattered into an out-of-scope Section 4.** Reports put the RAP/CDS design in **4.4.1/4.4.2**; Fiori-RAP **Enhancements** put it under **5.x**; Form RAP data sources go under **6.6.1**. A non-Report TD must not open Section 4 just to hold CDS-view design. If the WRICEF genuinely *is* a Report, author the complete Section 4 sub-tree (4.1 Selection-Screen, 4.2 Selection Validation, 4.3 Field Mapping, 4.4 Program Flow, 4.5–4.15) — do not cherry-pick.

3. **Document Approval table — reconciliation.** Two row-sets exist in the source material and the modules reflect both: the blank **master template** uses **Prepared by / Reviewed by / Endorsed by / Approved by** (columns `Action | Name | Position | Signature | Date`), while most **filled PTTEP docs** use **Prepared by / Validated by `<ACN Team Lead>` / Reviewed by `<PTTEP Tech Team>` / Endorsed by `<PTTEP Tech Lead>`**. Pick the row-set your current project control standard mandates and keep it consistent across the document; if unspecified, default to the filled-doc set (it is what the corpus overwhelmingly uses). Either way: columns include Signature, dates are `DD/MM/YYYY`, add rows for extra reviewers, and leave the role placeholders verbatim until signed.

4. **Section numbering — one decision rule.** Default = canonical **1–13** for every variant. The **only** sanctioned renumbering is the **SAC-Report** scheme (10→5, 11→6, 12→7, 13→8; 3.1.2→"Dataset/Datamart"; 3.1.4→3.1.4.1–4). Do **not** invent other renumberings. For a consolidated BTP/Interface-Application document covering several WRICEFs, keep the 1–13 spine and repeat the variant block per WRICEF.

5. **Appendix (S13)** is the holder for the **Transport Request(s)** (`S4DK######`), screenshots, emails, and cutover evidence — record TR numbers here.

6. **API Management (9.15)** is an accepted PTTEP **addition** beyond the base template for APIM-fronted interfaces — include it when relevant, but know it is an extension, not a template section.

## Variant routing

Detect the WRICEF type primarily from the **letter** in the WRICEF ID `<MODULE>-<LETTER>-<NNN>` (hyphens/underscores interchangeable, e.g. `FIAP-I-001` = `FIAP_I_074`). If no ID is given, infer the type from the FD/request signals, then pick the sub-variant.

| WRICEF letter | Type | Sub-variant detection signals | Sub-variant | Module file | Skeleton |
|---|---|---|---|---|---|
| **R** | Report | ID is `SAC-R-1nn` (written `SACR-R-1nn` in Object Overview); consumes a single CDS `ZBIFNAGRI<nnn>` via BW query `<CDS>_Q<nnn>`; package `ZBW`; "Dataset/Datamart", BTP/SAC, GRC Access Risk language | **SAC analytics report** | `variant-report.md` | `skeletons/report.md` |
| **R** | Report | RAP-based: CDS interface view `ZI_*`/`Z<MOD>I<nnn>_*` + consumption view `ZC_*`/`Z<MOD>C<nnn>_*`, behavior definition, service definition/binding, Fiori elements / OData UI | **Fiori-RAP report** | `variant-report.md` | `skeletons/report.md` |
| **R** | Report | Classic dialog/list output, ALV grid, package `ZFNA`/`ZSCM`, "Logical Database" usually N/A | **ALV / classic report** | `variant-report.md` | `skeletons/report.md` |
| **I** | Interface | Direction = inbound (3rd-party → S/4); mediated by **SAP CPI** (Cloud Integration); APIM → CPI → Cloud Connector `PTTEPRISESCC` → S/4 | **Inbound CPI** | `variant-interface.md` | `skeletons/interface.md` |
| **I** | Interface | Direction = outbound (S/4 → 3rd-party); CPI flow, OData/proxy egress | **Outbound CPI** | `variant-interface.md` | `skeletons/interface.md` |
| **I** | Interface | iDoc-based exchange (no/partial CPI) | **iDoc** | `variant-interface.md` | `skeletons/interface.md` |
| **I** | Interface | ABAP proxy (`Z<MOD>_CO_*` / `Z<MOD>II*`) consumer/provider proxy classes | **Proxy** | `variant-interface.md` | `skeletons/interface.md` |
| **I** | Interface | SFTP / flat-file exchange via `SM_S4D_SFTP_BASIC`, logical file via tcode FILE | **File** | `variant-interface.md` | `skeletons/interface.md` |
| **E** | Enhancement | Delivered as a Fiori/RAP key-user or developer extension (clean-core; CDS + behavior + service binding) | **Fiori-app / RAP** | `variant-enhancement.md` | `skeletons/enhancement.md` |
| **E** | Enhancement | Implemented via a customer-exit / user-exit (SMOD/CMOD, includes) | **User-exit** | `variant-enhancement.md` | `skeletons/enhancement.md` |
| **E** | Enhancement | Implemented via a BAdI (enhancement spot / implementation class `Z<MOD>CL_*`) | **BAdI** | `variant-enhancement.md` | `skeletons/enhancement.md` |
| **F** | Form | Adobe Forms (interactive/print PDF) + driver program | **Adobe Form** | `variant-form.md` | `skeletons/form.md` |
| **F** | Form | SAP Smartform + driver program | **Smartform** | `variant-form.md` | `skeletons/form.md` |
| **W** | Workflow | SAP Business Workflow / Flexible Workflow / BTP Workflow approval routing | **Workflow** | `variant-workflow.md` | `skeletons/workflow.md` |
| **C** | Conversion | Data migration/load; Migration Cockpit object, BAPI/staging/LSMW; ID in `-C-` form (e.g. `FIAA-C-012`) | **Conversion** | `variant-conversion.md` | `skeletons/conversion.md` |

When the letter and the content disagree, the **letter in the WRICEF ID wins** for section routing; flag the discrepancy to the user. When a single WRICEF spans two natures (e.g. an Interface *delivered through* a BAdI/user-exit), author the primary variant block fully and fill the secondary section only where it carries real design (e.g. Interface S9 primary, with S5 filled because a user-exit delivers it).

## Global authoring conventions

**File naming**
- TD: `PTTEP_SHANA_TD_<WRICEF ID>_<Description>_V<x.y>_<YYYYMMDD>.{docx|md}`
- The FD counterpart swaps `TD` → `FD`; the Unit Test workbook is `PTTEP_SHANA_UT_<...>.xlsx`; BPE/Blueprint docs are `[SHANA]_D2.1_Blueprint|BPE_<code> <name>_VF_<date>.pdf`.
- Links resolve to the PTTEP SharePoint **S4Xplore-ProjectDocuments** site.

**WRICEF ID**
- Format `<MODULE>-<LETTER>-<NNN>`, LETTER ∈ R/I/C/E/F/W. Module codes: FNA, FIAP, SCM, IM, PM/MNT, PS, PPM, CO, HR, GRCAC, BCM, TAX, SD, BW (plus FIAA, etc.).
- Hyphens and underscores are interchangeable. SAC reports are `SAC-R-1nn` but written **`SACR-R-1nn`** inside the Object Overview table.
- The **identical** WRICEF ID must appear in the filename, the cover, and Section 1.

**Versioning & dates**
- Document Revision History row 1 is always **`1.0 | Creation of document`**.
- Draft/release tokens `V0.1` / `V1.0` / `VF` appear in filenames.
- All Document Control dates are **DD/MM/YYYY**.

**Placeholders & template integrity**
- The literal token `\<Content\>` (angle brackets escaped) marks expected-but-unauthored content.
- `N/A` or `NA` marks not-applicable sections.
- Angle-bracket role tokens `<ACN Team Lead>`, `<PTTEP Tech Team>`, `<PTTEP Tech Lead>` are left **verbatim** in the approval table.
- **Never delete** a common-section heading or its empty template table.
- Cover-page boilerplate is **fixed and must not be edited**: the numbered "Guideline to update this document" block (with its "common sections = 1,2,3 and 10,11,12" statement), the BTP/Interface Application consolidation table (Module | WRICEF No | Description), and the four-row Document Approval table (Prepared / Validated / Reviewed / Endorsed by).

**Z-namespace ABAP naming (clean-core / RAP first)**
- Packages `Z<DOMAIN>` (ZFNA, ZSCM, ZMNT, ZPPM, ZBW).
- CDS interface views `ZI_*` / `Z<MOD>I<nnn>_*`; consumption views `ZC_*` / `Z<MOD>C<nnn>_*`; classes `ZCL_*` / `Z<MOD>CL_*`; service definitions `ZSRV_*` / `Z<MOD>UI_*`; service bindings `Z<MOD>API_*`; proxy classes `Z<MOD>_CO_*` / `Z<MOD>II*`.
- SAC consumes a **single** CDS `ZBIFNAGRI<nnn>` via a BW query `<CDS>_Q<nnn>` (no `ZI_`/`ZC_` split).
- Prefer **RAP + key-user/developer extensibility** over core modifications. The RAP design lives in **3.4.1 "Architecture for RAP Based Model (If used)"** and **3.4.2 "CDS View Design"** (Report variant: section 4.4.x) when applicable.

**Distinct recurring sub-sections — never merge**
- **1.2 Assumptions (business)** vs **3.4 Assumptions (technical, S/N table)**.
- **1.3 Dependencies/Constraints (business)** vs **3.3 Dependencies/Pre-requisites (technical, S/N table)**.

**Interface connectivity constants (reuse verbatim)**
- Cloud Connector Location ID `PTTEPRISESCC`.
- CPI runtime host `integration-suite-dev-3ywew9sp.it-cpi004-rt.cfapps.ap11.hana.ondemand.com`.
- APIM host `pttepapim.test01.apimanagement.ap11.hana.ondemand.com/v1/`.
- S/4 on-prem host token `http://s4dhttps:443` with `sap-client=120`.
- Credential aliases `SM_S4D_HTTP_BASIC` / `SM_S4D_SFTP_BASIC`; OAuth2 `client_credentials`.

## Module & skeleton file map (relative to this skill)

- `common-sections.md` — S1, S2, S3, S10–S13 rules + front matter (cover, Guideline block, BTP/Interface consolidation table, Approval table, Revision History, ToC).
- `variant-report.md` — S4 Report (ALV/classic, Fiori-RAP, SAC) → `skeletons/report.md`
- `variant-enhancement.md` — S5 Enhancement (Fiori-RAP, user-exit, BAdI) → `skeletons/enhancement.md`
- `variant-form.md` — S6 Form (Adobe, Smartform) → `skeletons/form.md`
- `variant-workflow.md` — S7 Workflow → `skeletons/workflow.md`
- `variant-conversion.md` — S8 Conversion → `skeletons/conversion.md`
- `variant-interface.md` — S9 Interface (inbound/outbound CPI, iDoc, proxy, file) → `skeletons/interface.md`
- `skeletons/common.md` — fill-in spine loaded for **every** TD, combined with the one variant skeleton above.

## Per-variant must-haves (quick checklist)

**Report** — Front matter complete (PTTEP cover: logo + 3 title lines, numbered Guideline block, BTP/Interface consolidation table, Approval table with Prepared-by filled / Signature N/A, Revision History row 1.0); S1 Object Overview as a two-column table with all 12 rows; WRICEF Type lists all six with Report intended; correct ID (`MODULE-R-nnn` / `SAC-R-nnn` / `RBInnn`); Priority **P1**; Complexity set; 1.1 Related Documents has the BPE/SAC-TD row and a Previous FD row (or `N/A (New WRICEF)`); 2.1 Overview states report purpose; retrofit reports include a Current-vs-New-Logic delta table; 3.1 Attributes filled — 3.1.1 Package (`ZFNA*`/`ZSCM` classic, `ZBW` for SAC/BW), 3.1.2 Logical Database (classic, usually N/A) **or** Dataset/Datamart = BW query name (SAC/BW), 3.1.3 Report Category, 3.1.4 Security (classic line **or** the four SAC sub-blocks **or** Report/Data-Level role matrices); 3.5 Technical Flow Diagram present (sentence + embedded diagram).

**Interface** — Filename, cover, and S1 carry the identical `<MODULE>-I-<nnn>` ID; front matter complete (cover line "PTTEP SAP S/4HANA IMPLEMENTATION / Technical Specification Document / `<WRICEF>-<Desc>`", Guideline note, BTP/Interface WRICEFs table, Approval table, Revision History row 1.0, ToC); S1 Object Overview filled (WRICEF Type = Interface; Detail Description = direction + sync/async + source→target + "via SAP CPI"); 1.1 links the FD; 1.3 Dependencies filled (OData URL/Entity/ABAP WRICEF where applicable); 3.1.1 Package gives **both** CPI package `PTTEP/<App>` and ABAP package `Z<DOMAIN>`; 3.1.2/3.1.3 = N/A; 3.5 has an architecture image plus the numbered end-to-end hop narrative using the connectivity constants (APIM → CPI → Cloud Connector `PTTEPRISESCC` → S/4 `http://s4dhttps:443` `sap-client=120`); S4–S8 marked N/A (S5 filled only if a user-exit/BAdI delivers the interface; 4.4 filled only for RAP/OData inbound).

**Enhancement** — Filename + cover show ID + Title; front matter complete (logo/title block, Guideline boilerplate, BTP/Interface WRICEFs consolidation table, Approval table, Revision History row 1.0, before ToC); S1 Object Overview fully filled (WRICEF Type lists all six, Enhancement marked/bolded; Nature, Business Process (dotted code+name), Complexity, Priority **P1**, SI Functional, SI Developer, Business Owner populated); 1.1 lists BPE Blueprint + Previous FD with links; 1.2 Assumptions and 1.3 Dependencies/Constraints filled (or N/A) with sibling WRICEF IDs cross-referenced where prerequisite objects come from other WRICEFs.

**Form** — Filename + ID use `<MODULE>-F-NNN`; front matter complete (Guideline block, BTP/Interface note, Approval table with `<ACN Team Lead>` / `<PTTEP Tech Lead>` placeholders, Revision History, ToC); S1 Object Overview has all 12 fields; WRICEF Type lists all six with Form selected; WRICEF Nature is a controlled value (New / Print Form and Driver Program / Retrofit with change); Business Process dotted code; Complexity + Priority set; 1.1 includes the BPE (D2.1) doc and the Previous FD; 1.2 Assumptions and 1.3 Dependencies/Constraints filled (at minimum "Not Applicable" / "Printer Configuration is in place"); 2.1 Development Description states the generated document, the trigger, PDF output, and downstream flow.

**Conversion** — Object Overview complete with WRICEF Type = Conversion and ID in `-C-` form (e.g. `FIAA-C-012`); **Section 8** metadata table fully filled (Program Name, Transaction Code, Type [one ticked], Transfer Mechanism [one ticked], Project, Object); 8.1 File Information bullets present (or justified N/A for staging/direct-BAPI loads) with logical file name resolved via tcode **FILE** and no hard-coded paths; 8.2 File Structure documents the record layout (Header/Detail split for multi-record files, or an explicit single-flat-structure statement); 8.3 Source/Target System identifies both systems/clients, the handover path, and names the S/4HANA target objects (tables/BAPIs/migration object); 8.4 Data Mapping matrix present with a row per target field, every mandatory target field mapped, conversion/value-mapping rules and cross-reference tables named, and unmapped legacy fields / source-less S/4 fields flagged.

**Workflow** — Author S7 per `variant-workflow.md`: trigger event, agent/role determination, step/decision flow, deadline/escalation, and the approval routing diagram in 3.5; all other variant sections N/A.

## Reference: full corpus-extracted conventions

*(Detailed source list backing the summary above — includes verbatim connectivity constants and naming rules mined from the 227-doc corpus.)*

1. File naming: PTTEP_SHANA_TD_<WRICEF ID>_<Description>_V<x.y>_<YYYYMMDD>.{docx|md}; the Functional Spec counterpart swaps TD->FD, the Unit Test workbook uses PTTEP_SHANA_UT_<...>.xlsx, and BPE/Blueprint docs are [SHANA]_D2.1_Blueprint|BPE_<code> <name>_VF_<date>.pdf. Links resolve to the PTTEP SharePoint S4Xplore-ProjectDocuments site.
2. WRICEF ID format is <MODULE>-<LETTER>-<NNN> where LETTER is one of R(eport)/I(nterface)/C(onversion)/E(nhancement)/F(orm)/W(orkflow); module codes include FNA, FIAP, SCM, IM, PM/MNT, PS, PPM, CO, HR, GRCAC, BCM, TAX, SD, BW. Hyphens and underscores are used interchangeably (FIAP-I-001 vs FIAP_I_074). SAC reports are SAC-R-1nn but are written 'SACR-R-1nn' inside the Object Overview table.
3. Versioning: cover Document Revision History always starts '1.0 | Creation of document'; draft/release tokens V0.1 / V1.0 / VF appear in filenames; all Document Control dates are DD/MM/YYYY.
4. Placeholder conventions: the literal token \<Content\> (angle brackets escaped) marks expected-but-unauthored content; 'N/A' or 'NA' marks not-applicable sections; angle-bracket role tokens <ACN Team Lead>, <PTTEP Tech Team>, <PTTEP Tech Lead> are left verbatim in the approval table. Never delete a common-section heading or its empty template table.
5. Z-namespace ABAP naming: packages Z<DOMAIN> (ZFNA, ZSCM, ZMNT, ZPPM, ZBW); RAP/CDS interface views ZI_*/Z<MOD>I<nnn>_*, consumption views ZC_*/Z<MOD>C<nnn>_*, classes ZCL_*/Z<MOD>CL_*, service definitions ZSRV_*/Z<MOD>UI_*, service bindings Z<MOD>API_*, proxy classes Z<MOD>_CO_*/Z<MOD>II*. SAC consumes a single CDS ZBIFNAGRI<nnn> via a BW query <CDS>_Q<nnn> (no ZI_/ZC_ split).
6. Clean-core / RAP language: enhancements and reports are expected to follow clean-core principles via RAP (CDS interface + consumption views, behavior definitions, service bindings) and key-user/developer extensibility rather than core modifications; section 4.4.1 'Architecture for RAP Based Model (If used)' and 4.4.2 'CDS View Design' carry the RAP design when applicable.
7. Three common sub-sections recur with DISTINCT meanings and must not be merged: 1.2 Assumptions (business) vs 3.4 Assumptions (technical S/N table); 1.3 Dependencies/Constraints (business) vs 3.3 Dependencies/Pre-requisites (technical S/N table).
8. SAC-Report variant renumbers the common 10-block: Data Descriptions->Section 5, Usage Details->Section 6, Unit Test Specs->Section 7, Appendix->Section 8; and within Section 3 renames 3.1.2 'Logical Database' to 'Dataset / Datamart' and expands 3.1.4 Security into 3.1.4.1-3.1.4.4 (S/4HANA / FIORI Catalogue / BTP / GRC Access Risk controls).
9. Connectivity constants reused verbatim across interfaces: Cloud Connector Location ID PTTEPRISESCC; CPI runtime host integration-suite-dev-3ywew9sp.it-cpi004-rt.cfapps.ap11.hana.ondemand.com; APIM host pttepapim.test01.apimanagement.ap11.hana.ondemand.com/v1/; S/4 on-prem host token http://s4dhttps:443 with sap-client=120; credential aliases SM_S4D_HTTP_BASIC / SM_S4D_SFTP_BASIC; OAuth2 client_credentials.
10. Cover-page boilerplate is fixed and must not be edited: the 'Guideline to update this document' block (with its 'common sections = 1,2,3 and 10,11,12' statement) and the BTP/Interface Application consolidation table. (For the Document Approval table rows, follow Authoritative rule #3 — Prepared/Reviewed/Endorsed/Approved — not the draft "Validated by" wording.)
