# /write-td — Authoring Module: **Conversion** (WRICEF Type "C")

> **Provenance / status:** TEMPLATE-DERIVED. The PTTEP S/4HANA TD corpus (`sample-td-md/`) contains **no** documents whose WRICEF Type is *Conversion*. This module is reconstructed from the **official template** section *"8 Conversion Details"* (present verbatim in every sample, e.g. `PTTEP_SHANA_TD_IM-I-020_Mass Upload MRP Parameter_ZMMIMXI010.md` lines 1469–1556) **plus standard SAP S/4HANA data-migration practice** (LTMC/LTMOM, the Migration Cockpit, LSMW retirement, BAPI/Direct-Input load programs). Field labels, the metadata table layout, the File Information bullet list, and the Selection-Screen column headers are taken **exactly** from the corpus template. Mapping/flow worked examples are illustrative (drawn from the closest real artifacts — mass-upload programs such as `ZMMIMXI010`) and must be replaced with project facts. Where a worked value is invented it is marked *(illustrative)*.

## How to use this module
A Conversion WRICEF documents a **one-time (or repeatable cutover) load of legacy data into S/4HANA** — master data or open transactional data — via a defined tool and transfer mechanism. The authoritative skeleton you must fill is the template's **`# Conversion Details`** block. Author **every** section below in the order given. Use real PTTEP naming conventions: WRICEF IDs of the form `<Module>-C-<nnn>` (e.g. `FIAA-C-012`), program names `Z<MOD>...` (e.g. `ZFIAA_CONV_ASSET`), logical file names `Z_<MODULE>_<OBJECT>_IN`, packages `Z<MOD>_CONV`.

Fill the document's global front matter (`# Object Overview`, `# Development Description`, `# Technical Information`, `# Data Descriptions`, `# Usage Details`, `# Technical Unit Test Specifications`) per the shared template rules — in **Object Overview → WRICEF Type** select **Conversion**; in **WRICEF ID** use the `-C-` form. This module governs only the type-specific `# Conversion Details` block (template section 8) and its interaction with the shared sections.

---

## Section 8 — `# Conversion Details` (the metadata table)  — **MANDATORY**

**Canonical name:** `# Conversion Details`
**Status:** MANDATORY for every Conversion TD. This is the top-level heading; it carries a 2-column metadata table immediately under it (no sub-heading) before subsection 8.1 begins.

**What to write** — reproduce the template's metadata table exactly. Left column = label, right column = value:

| Label (left col, verbatim) | What to put in the value column |
|---|---|
| **Program Name** | The custom load program / migration object, e.g. `ZFIAA_CONV_ASSET` or the LTMC migration object name `Z_FIXED_ASSET`. |
| **Transaction Code (if Any)** | `SE38`/`SA38` for a custom program, `LTMC`/`/LTMC`/`LTMOM` for Migration Cockpit, `LSMW` (legacy only). Put N/A if launched only from a migration project. |
| **Type** | Tick ONE: **LTMC (Migration Cockpit – File/Staging)** / **LSMW** / **BAPI / Custom ABAP Program** / **Direct Input**. (Template renders these as checkbox controls.) |
| **Transfer Mechanism** | Tick ONE: **File (XML/CSV via AL11)** / **Staging Tables (DB)** / **Batch Input (BDC)** / **Direct Input** / **BAPI/Function Module** / **IDoc** / **Other:_____**. |
| **Project** | The migration project / cutover wave, e.g. `S4_GO_LIVE_WAVE1`, or the LTMC project ID. |
| **Object** | The migration object / business object loaded, e.g. *Fixed Asset*, *Cost Center*, *Open Vendor Items*, *Material Master*. |

> **Real template anchor:** corpus shows these six labels with `Type` and `Transfer Mechanism` as image-checkbox cells (`image4.wmf … image14.wmf`) and a free-text "Other" line. In markdown, render the choices as a checkbox list `- [ ] / - [x]` and bold the chosen one.

**Example snippet** *(illustrative)*:
```
Program Name:        ZFIAA_CONV_ASSET
Transaction Code:    LTMC  (Migration Cockpit – File approach)
Type:                [x] LTMC (Migration Cockpit)  [ ] LSMW  [ ] BAPI/Custom ABAP  [ ] Direct Input
Transfer Mechanism:  [x] File (CSV via AL11)  [ ] Staging Tables  [ ] BDC  [ ] BAPI  [ ] IDoc
Project:             S4_GO_LIVE_WAVE1
Object:              Fixed Asset (FAA_X_ASSET_MASTER)
```

---

## 8.1 `## File Information`  — **MANDATORY (conditional content)**

**Status:** MANDATORY heading. Content is MANDATORY when Transfer Mechanism = File/AL11 or LTMC-File; for **Staging-table** or **BAPI-direct** loads with no inbound file, fill the file-specific bullets with **"N/A — staging table / direct BAPI load, no flat file"** but still complete *Variants* and *Sort Requirements* if relevant.

**What to write** — the template prescribes a fixed **bullet list** (reproduce these labels verbatim):
- **File Locations/File Name** — physical path on the app server, e.g. `/usr/sap/interfaces/conv/in/` and file name pattern `ZFIAA_ASSET_<YYYYMMDD>.csv`.
- **Logical File Names** — the `FILE`/`AL11` logical file name (transaction `FILE`), e.g. `Z_FIAA_ASSET_IN`. State that physical path is resolved via `FILE` (no hard-coded paths).
- **Variants** — saved selection-screen variant(s) used to run the load, e.g. `ZFIAA_ASSET_PROD`.
- **Legacy File Description** — business description of the legacy extract (what system, what content, who provides it).
- **Legacy File Logical Description** — record layout summary / how the legacy file is organised (delimiter, code page UTF-8, header row Y/N).
- **Sort Requirements** — any pre-sort the file must satisfy before load (e.g. sort by company code then asset class).

**Example snippet** *(illustrative)*:
```
- File Locations/File Name: /usr/sap/interfaces/conv/in/ZFIAA_ASSET_<YYYYMMDD>.csv
- Logical File Names: Z_FIAA_ASSET_IN (resolved via tcode FILE; no hard-coded paths)
- Variants: ZFIAA_ASSET_PROD, ZFIAA_ASSET_TEST
- Legacy File Description: Asset register extract from legacy ECC (AS91 base values), CSV/UTF-8, semicolon-delimited, 1 header row.
- Legacy File Logical Description: 1 record = 1 asset sub-number; key = COMPANY_CODE + LEGACY_ASSET_NO.
- Sort Requirements: Sorted by BUKRS, ANLKL, ANLN1 ascending.
```

---

## 8.2 `## File Structure`  — **MANDATORY (conditional content)**

**Status:** MANDATORY heading; content conditional on a file/staging layout existing. Template instruction (verbatim): *"Provide details on the file structure to be uploaded – Header, Detail, etc."*

**What to write** — describe the record layout. For multi-record files give a **Header / Detail** breakdown. Use a table per record type with columns:

| Seq | Field Name | Technical Field | Data Type | Length | Key (Y/N) | Mandatory (Y/N) | Description / Format |
|---|---|---|---|---|---|---|---|

Add a note on record-type indicator (if Header/Detail rows share one file), delimiter, and code page. For a single flat structure, one table suffices; explicitly state "Single record type (flat), no Header/Detail split."

**Example snippet** *(illustrative)* — Header/Detail for an open-PO conversion:
```
Header (record type 'H'): PO_NUMBER, VENDOR, COMPANY_CODE, DOC_DATE, CURRENCY
Detail (record type 'D'): PO_NUMBER, ITEM_NO, MATERIAL, PLANT, QTY, NET_PRICE, DELIV_DATE
```

---

## 8.3 `## Source / Target System`  — **MANDATORY**

**Status:** MANDATORY. Template instruction (verbatim): *"Provide details on the source and target system for the data upload."*

**What to write** — a short table identifying both ends and the path between them:

| Aspect | Source | Target |
|---|---|---|
| System / SID | e.g. Legacy ECC `PRD` / 3rd-party extract | S/4HANA `S4P` |
| Client | | e.g. 100 |
| Data owner / responsible | | |
| Connection / handover | SFTP drop / shared AL11 path / staging DB schema | LTMC project / load program |

Name the **S/4HANA target objects** the load writes (tables/BAPIs/migration object), e.g. *Fixed Asset master (ANLA/ANLB) via `RAALTD11`* or *Migration object `FAA_X_ASSET_MASTER`*.

---

## 8.4 `## Data Mapping`  — **MANDATORY**

**Status:** MANDATORY. This is the heart of a Conversion TD. Template instruction (verbatim): *"Provide details on the data mapping matrix source -> target."*

**What to write** — a **source→target mapping matrix**, one row per target field. Mandatory columns:

| Legacy/Source Field | Source Type/Len | Target Field (Tech. Name) | Target Table/Structure | Target Type/Len | Mandatory (Y/N) | Conversion Rule / Value Mapping | Default if blank | Remarks |
|---|---|---|---|---|---|---|---|---|

Rules to capture in **Conversion Rule / Value Mapping**: direct move, constant, lookup/cross-reference table (e.g. legacy plant → S/4 plant), code conversion, concatenation, date reformat, unit/currency conversion, derivation. For any value-mapping list, reference the **conversion/cross-reference table** by name (e.g. `ZCONV_PLANT_XREF`). Flag fields that are **N/A in S/4 but present in legacy** and fields that are **new/required in S/4 with no legacy source** (must have default or derivation).

**Example snippet** *(illustrative)*:
```
| Legacy ASSET_CLASS | CHAR(8) | ANLKL | ANLA | CHAR(8) | Y | Lookup ZCONV_ASSCLASS_XREF (legacy→S/4) | – | drop obsolete classes |
| Legacy COSTCENTER  | CHAR(10)| KOSTL | ANLZ | CHAR(10)| Y | Lookup ZCONV_CC_XREF             | – | |
| (none)             | –       | BUKRS | ANLA | CHAR(4) | Y | Constant from selection screen   | P100 | |
```

---

## 8.5 `## Selection Screen`  — **MANDATORY (conditional content)**

**Status:** MANDATORY heading. Content MANDATORY when Type = custom ABAP program / LSMW with a selection screen; mark **"N/A — driven entirely by LTMC project, no ABAP selection screen"** when the load is pure Migration Cockpit. Template instruction (verbatim): *"Describe screen fields, screen texts, logical grouping fields, context sensitive help, etc."*

**What to write** — reuse the **same Selection-Screen table the template uses elsewhere** (corpus column headers, verbatim):

| Field Name | Technical Field Name | Data Type | Length | Type (SO/P/RB/CB/PB) | Mandatory (Yes/No) | Default Value |
|---|---|---|---|---|---|---|

Include the legend note exactly: *SO – Select-option, P – Parameter, RB – Radio button, CB – Checkbox, PB – Pushbutton.* Typical Conversion screen fields: file path (P), logical file name (P), **Test run / Update run** radio buttons (RB), company code (SO/P), commit package size (P), error-log path (P).

---

## 8.6 `## Program Flow Logic`  — **MANDATORY**

**Status:** MANDATORY. Template instruction (verbatim): *"Describe the upload program flow and pseudo logic to be implemented."*

**What to write** — a structured, numbered **pseudo-logic** covering the canonical conversion phases. Mirror the upload-world pattern the corpus uses (**Pre-edit Process → Update Process**), broken into:
1. **Read / extract** — open logical file via `FILE`, read into internal table; or read staging tables.
2. **Pre-edit / validation pass** — field-level checks, mandatory checks, value-mapping lookups against XREF tables; collect errors WITHOUT posting.
3. **Test run vs Update run** — in Test run, simulate (BAPI `TESTRUN`/`CTU_PARAMS dismode='N'`) and produce the error log only.
4. **Transform** — apply conversion rules from §8.4.
5. **Load / post** — per transfer mechanism: `BAPI_*_CREATE` + `BAPI_TRANSACTION_COMMIT`, Direct Input program (e.g. `RFBIBL00`, `RAALTD11`), BDC, or LTMC simulate→migrate.
6. **Commit packaging** — commit every N records (package size from selection screen).
7. **Result handling** — write success/error log (record key + message), reconciliation count (read vs created vs error), restart/re-run strategy for failed records.

State explicitly: **idempotency / re-runnability** (can the load be re-run for failed records only?) and **rollback** behaviour on error within a package.

**Example pseudo snippet** *(illustrative)*:
```
OPEN DATASET via logical name Z_FIAA_ASSET_IN.
LOOP records → validate (mandatory, XREF lookups) → collect errors.
IF Test-run: write error log; EXIT.
LOOP valid records in packages of p_pack:
   map → CALL BAPI_FIXEDASSET_CREATE1
   IF return has no 'E': BAPI_TRANSACTION_COMMIT WAIT
   ELSE: rollback, log key+message.
Write reconciliation: read=N, created=M, failed=K.
```

---

## 8.7 `## Exception Handling`  — **MANDATORY**

**Status:** MANDATORY. Template instruction (verbatim): *"Provide details on the list of exceptions to be handled within the implemented logic."*

**What to write** — a table of every exception, its detection point, the message, and the action:

| # | Exception / Error Condition | Detected at (phase) | Severity (E/W/I) | Message (ID/text) | Handling Action (skip record / abort / default) | Logged where |
|---|---|---|---|---|---|---|

Cover at minimum: file not found / empty file, wrong record count or checksum, mandatory field blank, failed XREF/value-mapping lookup, duplicate key (record already exists in S/4), BAPI/posting error, authorization failure, commit failure mid-package. State that **errors are non-fatal at record level (skip + log)** unless they are structural (abort), and that an **error file/log** is produced for re-processing.

---

## Sub-variants — distinct Conversion technical flavours

Pick the flavour from the §8 metadata **Type / Transfer Mechanism**. Each adds mandatory content on top of 8.1–8.7.

### A. **SAP S/4HANA Migration Cockpit — File / CSV-XML approach (`LTMC`)**
- MUST give the **migration project name** and **migration object** (e.g. `FAA_X_ASSET_MASTER`).
- MUST attach/reference the **downloaded XML/CSV template** structure in §8.2 and the **field mapping in LTMOM** in §8.4.
- §8.5 typically **N/A** (no ABAP selection screen) — state it.
- MUST document the **Simulate → Migrate** run sequence and the cockpit value-mapping tasks in §8.6.

### B. **SAP S/4HANA Migration Cockpit — Staging Tables approach (`LTMC` staging / `LTMOM`)**
- Transfer Mechanism = Staging Tables. §8.1 file bullets = **"N/A — staging tables in DB schema"**, but MUST name the **staging table schema/access** in §8.3.
- MUST document how legacy data is **loaded into staging** (the upstream tool — SDI/SLT/manual) and the **migration object + staging table set**.

### C. **LSMW (legacy approach — discouraged in S/4)**
- Only when retrofitting an ECC LSMW. MUST state the **LSMW project / subproject / object**, the **conversion method** (Batch Input / BAPI / IDoc / Direct Input recording), and that **LSMW is for one-time use** (note S/4 strategic tool is Migration Cockpit). MUST still provide §8.4 mapping and §8.7 exceptions.

### D. **Custom ABAP load program (BAPI / Direct Input / BDC)**
- Type = BAPI/Custom ABAP. §8.5 and §8.6 are **fully mandatory** (real selection screen + pseudo-logic).
- MUST name the **BAPI / Direct-Input program / FM** used (e.g. `BAPI_FIXEDASSET_CREATE1`, `RFBIBL00`, `BAPI_PO_CREATE1`) and the **commit strategy** + **Test/Update run** toggle.
- If BDC: MUST specify `CTU_PARAMS` mode (N = background) and recording transaction.

> **Cross-cutting "MUST have" by mechanism:**
> - **File / AL11:** logical file name via tcode `FILE` (no hard-coded paths), code page, archiving of processed file.
> - **IDoc-based conversion:** MUST have a **Partner Profile** (WE20) + message type/basic type and inbound process code — document these in §8.3/§8.6.
> - **BAPI/Direct Input:** MUST have explicit **commit + rollback** semantics and **package/commit size**.
> - **Migration Cockpit:** MUST have **simulate-before-migrate** evidence and cockpit value mappings.

---

## Common mistakes / N/A guidance

- **Do not delete unused subsections** — keep the heading and write **"Not Applicable"** with a one-line reason (matches corpus convention: *"Put 'Not Applicable' in case section does not apply"*).
- **8.5 Selection Screen = N/A** is legitimate **only** for pure LTMC loads; never N/A for custom-program loads.
- **8.1 File bullets = N/A** only for staging-table / direct-BAPI loads — but never blank; write the N/A reason.
- **8.4 Data Mapping must never be empty or "see attachment"** without the matrix also in-doc; every mandatory target field needs a row.
- Do **not** hard-code file paths — always logical file name via `FILE`.
- Always state **Test run vs Update run** and **re-runnability** — a Conversion TD without a re-processing strategy fails sign-off.
- Always include a **reconciliation count** (read / loaded / errored) — auditors require it for cutover.
- Don't confuse Conversion with Interface: Conversion = **one-time / cutover load of legacy data**; if it is a recurring scheduled data exchange, it belongs in `# Interface Details`, not here.
- Fill shared front-matter (`# Object Overview` with WRICEF Type = **Conversion**, `# Data Descriptions`, `# Technical Unit Test Specifications`) — a Conversion TD is incomplete with only section 8.

---

## Authoring order checklist (for the LLM)
1. Fill Object Overview (Type = Conversion, ID `-C-`).
2. Fill the §8 metadata table (Program Name, Tcode, Type, Transfer Mechanism, Project, Object).
3. 8.1 File Information bullets.
4. 8.2 File Structure (Header/Detail tables).
5. 8.3 Source/Target System table + target objects.
6. 8.4 Data Mapping matrix (every target field).
7. 8.5 Selection Screen table (or justified N/A).
8. 8.6 Program Flow Logic (numbered pseudo-logic, Test/Update, commit, reconciliation).
9. 8.7 Exception Handling table.
10. Apply the relevant Sub-variant MUST-haves.
11. Complete shared sections + Unit Test Specs.

## Must-have checklist (before sign-off)

- [ ] Object Overview completed with WRICEF Type = Conversion and WRICEF ID in -C- form (e.g. FIAA-C-012)
- [ ] Section 8 metadata table fully filled: Program Name, Transaction Code, Type (one ticked), Transfer Mechanism (one ticked), Project, Object
- [ ] 8.1 File Information bullets present (or justified N/A for staging/direct-BAPI loads) with logical file name resolved via tcode FILE and no hard-coded paths
- [ ] 8.2 File Structure documents record layout; Header/Detail split shown for multi-record files (or explicit single-flat-structure statement)
- [ ] 8.3 Source/Target System identifies both systems/clients, the handover path, and names the S/4HANA target objects (tables/BAPIs/migration object)
- [ ] 8.4 Data Mapping matrix present with a row per target field; every mandatory target field mapped; conversion/value-mapping rules and cross-reference tables named; unmapped legacy fields and source-less S/4 fields flagged
- [ ] 8.5 Selection Screen table present using the canonical column headers, OR a justified 'Not Applicable — pure LTMC load' statement
- [ ] 8.6 Program Flow Logic gives numbered pseudo-logic covering read, pre-edit validation, Test-run vs Update-run, transform, load/post, commit packaging, and reconciliation counts
- [ ] Re-runnability / re-processing strategy for failed records and rollback behaviour explicitly stated
- [ ] 8.7 Exception Handling table lists each error condition with detection phase, severity, message, action, and where logged (incl. file-not-found, mandatory-blank, XREF-fail, duplicate-key, posting error)
- [ ] Applicable sub-variant MUST-haves included (LTMC simulate-before-migrate + migration object; LSMW project/method; BAPI/DI commit strategy; IDoc Partner Profile WE20; File/AL11 logical file + archiving)
- [ ] Shared sections completed: Data Descriptions (tables/CDS/structures touched) and Technical Unit Test Specifications
- [ ] No template subsection deleted — unused ones marked 'Not Applicable' with a one-line reason
