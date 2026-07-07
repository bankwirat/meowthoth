# /write-td — Enhancement Authoring Module

**Scope:** This module governs the **Enhancement** WRICEF variant of the PTTEP SAP S/4HANA Technical Design (TD / "Technical Specification Document"). Use it when the WRICEF ID is `<MODULE>-E-<NNN>` (e.g. `CO-E-025`, `IM-E-057`, `FIAA-E-058`, `PUR-E-257`, `SD-E-021`, `TAX-E-040`; underscores sometimes replace hyphens, e.g. `JVA_E_052`; consolidated WRICEFs joined with `&`, e.g. `PUR-E-006 & PUR-E-020`).

## Golden rules (read first)

1. **One master template, all sections present.** Every PTTEP TD uses ONE giant 13-section master template. An Enhancement doc physically CONTAINS Report (4), Form (6), Workflow (7), Conversion (8) and Interface (9) sections too. **Do NOT delete them.** Mark each as `Not Applicable` (either inside the body or by appending "Not Applicable" to the heading, e.g. `# Form Details Not Applicable`) and leave the stock sample tables in place. Authors signal non-use with `<Content>` / `N/A` / `Not Applicable`.
2. **The type-specific core is Section 5 (Enhancement Details).** Although the template's own "Guideline to update this document" block says common sections are 1,2,3 and 10,11,12, the Enhancement-specific heavy lifting lives in **Section 5** (header table + 5.1–5.10) and, for RAP/Fiori-app or report-program enhancements, **also Section 4** (RAP Architecture / CDS View Design / Selection Screen). Section 5 and Section 4 are commonly BOTH filled for the same doc.
3. **Fill, don't invent.** Use only objects/values supplied by the FD/source. Where a value is genuinely unknown in a draft (V0.1/V0.X), keep the template placeholder or `N/A` rather than fabricating.
4. **Naming conventions are non-negotiable** (see "Naming conventions" at end). Custom dev objects are Z/Y-namespaced; OData V4 service bindings end `_O4`; CDS interface views `ZI_*`/`Z<area>I###`, consumption `ZC_*`/`Z<area>C###`; key-user fields `ZZ1_<name>_<suffix>`; classes `ZCL_<area>_<purpose>`.

---

## FRONT MATTER (mandatory — always)

### Cover block + "Guideline to update this document" + BTP/Interface consolidation
- **MANDATORY.** Open with: PTTEP logo image, the title lines `PTTEP SAP S/4HANA IMPLEMENTATION` / `Technical Specification Document`, then `<WRICEF ID> - <Title>`.
- Include the numbered **"Guideline to update this document"** boilerplate verbatim: do not add/remove sections; mark non-relevant sections N/A; "Sections common to each WRICEF type are – Section 1, 2, 3 – Section 10, 11, 12".
- Include the **"BTP / Interface Application – WRICEFs"** consolidation table (columns: `Module | WRICEF No | Description`). For a single-object enhancement leave it empty or with the one row. Example row: `FNA | CO-E-025 | Upload Timesheet Data From Offshore Timesheet`.

### Document Control Information (Approval + Revision History)
- **MANDATORY.** Two tables before the Table of Contents.
- **Document Approval** columns: `Action | Name | Position | Date`. Rows: Prepared by / Validated by / Reviewed by / Endorsed by. Use real names where known, else placeholders `<PTTEP Tech Team>`, `<PTTEP Tech Lead>`, `<ACN Team Lead>`. Example: `Prepared by | Warakorn S. | SAP Developer | 12/02/2026`; `Validated by | Tassawan Ph. | ...`.
- **Document Revision History** columns: `Version | Amendment / Change | Changed By | Reviewer | Date`. First row is `1.0 | Creation of document | <name> | <reviewer> | DD/MM/YYYY`. Body dates use `dd/mm/yyyy`; filename date uses `YYYYMMDD`.
- Follow with the full **Table of Contents** covering ALL sections 1–13 regardless of variant.

---

## SECTION 1 — OBJECT OVERVIEW (mandatory — always)

A 2-column HTML/markdown attribute table, **always fully filled**.

- **What to write (rows):** `WRICEF ID`, `WRICEF Title`, `Workstream/Module`, `WRICEF Detail Description` (1–3 sentences of purpose + justification; for retrofits state which ECC program is being migrated and why standard SAP is insufficient), `WRICEF Type`, `WRICEF Nature`, `Business Process`, `Complexity`, `Priority`, `SI Functional`, `SI Developer`, `Business Owner`.
- **WRICEF Type:** list all six types `Report / Interface / Conversion / Enhancement / Form / Workflow` and **mark/bold the applicable one (Enhancement)** checkbox-style.
- **WRICEF Nature** controlled vocabulary: `New` / `Development` / `Retrofit with Change` / `Retrofit from ECC (Change)` / `Enhance Table`.
- **Business Process:** dotted numeric hierarchy + name.
- **Complexity:** `Simple` / `Medium` / `Complex`. **Priority:** almost always `P1` (sometimes `High`, or extended codes like `P1-2`).
- **Business Owner:** usually `PTT Exploration and Production PCL.` or a named team (e.g. `PTTEP Asset Accounting Team`).
- **Real examples:** `WRICEF ID: FIAA-E-058`; `Workstream/Module: FNA/CO | MM-IM | SCM/MM - PUR | FI/JV`; `Business Process: 01.02.02.01 - Corporate Cost Allocations`, `03.04.03.06 Transfer Posting TH/MM`; `Nature: Retrofit from ECC (Change)`; `SI Functional: Worawut Thanawijitpun`; `SI Developer: zmuskaans@pttep.com`.

### 1.1 Related Documents (mandatory — always)
- 3-column table: `No | Document Type | URL / Attachment / Remarks`.
- Row 1 = **BPE document** (SharePoint link to `[SHANA]_D2.1_Blueprint_<process code>_..._VF/V1.0_<date>.docx/.pdf`).
- Row 2 = **Previous Functional Specification doc** (`PTTEP_SHANA_FD_<WRICEF ID>_<desc>_V#_<date>.docx`), or a legacy ECC FS doc number (e.g. `192_ZSDXXXC001_Upload Sales Order.docx`).
- Row 3 = additional related doc or blank/`Not Applicable`.

### 1.2 Assumptions (mandatory — always)
- Free-text bulleted/numbered list, or `Not Applicable`.
- Common themes: master data must pre-exist; data uploaded once per period and **fully replaced on re-run** (no incremental update); receiver cost object can be Cost Center or WBS; allocation cycle = one sender + SKF as cost driver; auto-trigger only once per object to prevent duplicates; volume threshold (<10,000 records/run); blocking validation errors are Type E.
- Example: `The uploaded data will be uploaded only once per period... existing data will be removed and fully replaced.`

### 1.3 Dependencies / Constraints (mandatory — usually)
- Bullets, often grouped as **Master Data Dependencies / Data Dependencies / Program Configuration Dependencies**, naming the custom config tables that must be maintained, and **cross-referencing sibling WRICEF IDs** (e.g. `This program depends on WRICEF CO-E-052 and on CO-I-053`).
- Optional rich constant/config tables here (FIAA-E-058 pattern): `Program Name | Field Name | Description | Values | Purpose` and `Custom table | Constant Values | Description | Purpose` (real values e.g. `STATS=RECA, ZERODEP=0000, default UoM=EA, Evaluation Group 1=CORP`).
- `Not Applicable` if none.

---

## SECTION 2 — DEVELOPMENT DESCRIPTION

### 2.1 Overview (mandatory — always)
- Bulleted/short-paragraph list of high-level capabilities, often **bold-labeled feature names**. For multi-app RAP WRICEFs enumerate each function (`Excel Upload`, `Auto Mapping`, `Manual Re-Mapping`, `Send Email`, `Posting SKF Value`, `Reverse SKF Document`). For classic IM list the `Option 1..8` each tied to a movement type. For ECC retrofits, state the ECC program migrated and key behaviour changes.
- Example: `**Excel Upload:** Enable users to upload an Excel file ... into the custom table ZFNACOT014`; `Option 6 – GI Reference Reservation → GI Freezone (Mvt. 201/261/281, Z91)`.

---

## SECTION 3 — TECHNICAL INFORMATION (mandatory common section)

### 3.1 Attributes (mandatory — always)
- Sub-fields: `3.1.1 Package`, `3.1.2 Logical Database`, `3.1.3 Report Category (Module)`, `3.1.4 Security / Authorization`.
- **Package** is the only consistently filled sub-attribute — a Z/Y namespace per workstream (`ZFNA_CLOUD`/`ZFNA`, `ZSCM`/`ZSCM_CLOUD`, `ZPPM`/`ZPPM_CLOUD`, `Y_LOGISTICS`). Cloud/RAP objects use `*_CLOUD`; classic logistics uses `Y_LOGISTICS`/`ZSCM`.
- The other three are usually `N/A`; Report Category may be split `Module: SCM / Submodule: PUR`; Security may occasionally list `S_TCODE`, `S_RAP`, or role/instance-based authorization.

### 3.2 Transaction Volume (mandatory — usually)
- Almost always `N/A` / `Not Applicable`.

### 3.3 Dependencies / Pre-requisites (mandatory — usually)
- Table: `S/N | Dependency / Pre-requisite Details`. Typically 3 rows restating 1.3 (Master Data / Data / Program Configuration dependencies). Example: `Custom field ZZ1_CPF_STATUS_PRI (Type Char1) must be appended to standard table EBAN.`

### 3.4 Assumptions (mandatory — usually)
- Table: `S/N | Assumptions Detail`. Mirrors/expands section 1.2 in tabular form. Example: `One PR Item can only be associated with one active CPF document at a time (Exclusive Binding).`

### 3.5 Technical Flow Diagram (conditional — usually)
- Embedded flowchart image(s) (`sample-td-md/.media/media/imageN.png|svg`), sometimes multiple labeled diagrams (`1. Main Logic / 2. Reprocess / 3. Log Application`) or sub-flows (`3.5.1 Download / 3.5.2 Upload`). May be replaced by a numbered narrative process flow. `N/A` for simple user-exit enhancements.

### 3.6 Terminology (conditional — sometimes/rare)
- Table: `Term | Description | Abbreviation`. Mostly empty; populate for app/UI-heavy WRICEFs (`OData`, `UI5`, `RAP`, `CDS`, `XCO`, `BDEF`, `CBE`) or 1-row glossaries (`ITD | Inception to date | Not applicable`).

---

## SECTION 4 — REPORT DETAILS (conditional — see Sub-variants)

> Although a "Report" section, the **RAP Architecture and CDS View Design sub-tables are reused by RAP-based Enhancement apps and report-program enhancements**. Fill Section 4 whenever the enhancement ships as a Fiori Elements/RAP maintenance app, an OData/UI5 app, or a report-style program. For pure user-exit/BAdI enhancements, mark Section 4 `Not Applicable`.

- **4.1 Selection Screen** (report-program enhancements): table `Field Name | Technical Field Name | Data Type | Length | Type (SO/P/RB/CB/PB) | Mandatory (Yes/No) | Default Value`.
- **4.3 Output Fields** (report-program): output column list.
- **4.4.1 RAP Architecture:** fixed table `Layer | Component | Technology`. Real example components: `Core Data Services (CDS)`; `ZI_* and ZC_* views`; `ZSRV_* / ZUI_* OData V4`; `Fiori Elements (No UI5 coding)`; `List Report / smart filter bar, smart table`.
- **4.4.2 CDS View Design:** document `Interface View`, `Consumption View`, `Behaviour Definition (+ Impl Class)`, `Service Definition`, `Service Binding (_O4)`. Real example: `Service Binding ZSCMPUUI_REVIEWDEP_O4 (OData V4 - UI, List Report)`; `Interface views ZFNAJVI009_ACDOCA`; `Behaviour Impl Class ZSCMPUBP_USERPOOL`.
- **4.5 Tools Used:** stock table — `ADT (Eclipse)` / `Custom Fields and Logic (GUI)` / `Fiori Elements Template` / `Gateway Client (/IWFND/GW_CLIENT)`.
- **If filled, leave the rest of Section 4 (e.g. 4.6 Report Layout) consistent; if the enhancement is purely report-program logic with no RAP, fill 4.1/4.3/4.4 narrative and mark 4.4.1/4.4.2 N/A.**

---

## SECTION 5 — ENHANCEMENT DETAILS (mandatory — always, THE CORE)

### 5 Header table (mandatory — always)
2-column table. Sub-rows:
- `Enhancement Name` — **the most consistently filled field.** For RAP apps, a numbered list of every `Z<area>UI_<entity>_O4` service/app object with a one-line purpose each. For classic ABAP, the single program/enhancement name. For BAdI/user-exit, the standard exit/BAdI name.
- `Enhancement Type` — e.g. `Program Logic Enhancement`, `BADI`, `Custom include / user-exit`, `CDS`, `Custom Program`, `Enhancement`, or `N/A`.
- `Project Name` — for classic ABAP often the program (`ZMMIMXE026`); for SAP enhancement framework the boilerplate `For customer functions`; sometimes `SHANA`.
- `Method / Sub Routine / Function Module` — e.g. `BAPI_GOODSMVT_CREATE; BAPI_TRANSACTION_COMMIT`, `INCLUDE LFACIF2J`, `Program SAPMGJVAUP (GJAA)`, `IF_EX_ME_PROCESS_REQ_CUST~POST`, `USEREXIT_PRICING_PREPARE_TKOMP`.
- `Enhancement Implementation Name` — e.g. `ZMNTPM_SEARCHHELP`, `ZFNAJVA01/ZFNAJVA02`, `Enhancement of logic in program ZMMIMXE026 (Options 5-8)`.
- `Execution Timing` — e.g. `Execute on user action (Execute/Save from ALV)`, `before commit/save`, `During ALV display / During Save`. Frequently blank/`N/A` for RAP apps.
- **Real RAP example:** `ZFNACOUI_ZFNACOE002_POS_O4: Statistical Key Figure Post; ZFNACOUI_ZFNACOE002_RDC_O4: Statistical Key Figure Reverse; ZFNACOUI_ZFNACOE002_UPLFILE_O4: Mapping Rule Excel Upload`.

### 5.1 Extension Description (mandatory — usually)
- Narrative of the overall solution architecture: which objects are created/modified, the driving class+method, custom tables updated/logged. For IM classic-ABAP describe the **Check (validation/test-run) vs Save (actual posting)** pattern, rollback-on-failure, and persistence to a custom history/status table. For ECC retrofits, a bulleted "what changed" list (e.g. removed 7-decimal logic, replaced `VBUK` with CDS `v_vbuk_cds`, warning→hard error+save-block, hardcoded values moved to a Z constant table). May be `N/A` when the same prose is in 5.6.
- Example: `The Check function performs validation/test run only, while the Save function triggers the actual posting. If any step fails, the system rolls back related transactions... status persisted in ZSCMIMT004_TH.`

### 5.2 SAP Standard Object Enhancement (conditional — sometimes/usually)
- Lists standard objects/transactions/programs/tables/CDS being enhanced and the technique, stressing **upgrade-safe / clean-core / no-modification** language. `N/A` for pure custom-table/CDS apps.
- Examples: `MV45AFZZ - SAPMV45A - USEREXIT_PRICING_PREPARE_TKOMP, implicit enhancement implementation, no modification key, fully transportable`; `BAPI_SALESORDER_CREATEFROMDAT2 - extend via EXTENSIONIN with ZBAPE_VBAK01/ZBAPE_VBAKX01`; `Standard CDS I_CostCenterText, I_ProfitCenterText, I_WBSElementBasicData`; `Transaction GJAA — program SAPMGJVAUP`.

### 5.3 Custom Object(s) or Process to be Created or Extended (conditional — sometimes/usually)
- Bulleted inventory of custom Z-objects: tables, CDS (interface/consumption), service def/binding, behavior definition + behavior implementation class, helper/wrapper/factory classes with their method names. Often the richest technical inventory; may be `N/A` when already enumerated in the Section 5 header.
- Example: `ZCL_SCMPU_MASS_CHANGE_PR with methods EXE_ACTION, GET_DATA, UPLOAD_BUYER, REJECT_PR ...; Ztable ZSCMPUT001; /IWBEP/IF_MGW_APPL_SRV_RUNTIME~CREATE_DEEP_ENTITY`.

#### 5.3.1 Custom Field Design (mandatory — always present; fill only if a custom field is added)
- Table columns: `Field Name | Field description | Type | Source | Usage | Created Using`.
- Fill **only** when a Key-User Extensibility / append field is added; otherwise leave the boilerplate or `Not Applicable`.
- `Created Using` carries a 3-line pattern: `App: Custom Fields and Logic / Business Context: <context> / UI Section: <where displayed>`.
- **Real example:** `Field Name: ZZ1_INTCOLINK_FAA; Field description: Intercompany Link; Created Using: App: Custom Fields and Logic / Business Context: Asset Management ... / UI Section: Displayed in AS01, AS02, AS03 Additional Info Tab`. `ZZ1_ZNEX1_CON` appended to `AFRU` via `EAMS_AFRU`.
- **Common mistake:** the stock `Business Context: Sales: Sales Document Header ... (Fiori App & VA01)` boilerplate is frequently left un-edited on non-SD docs — customise it to the real business context.

### 5.4 Screen Layout (conditional — rare)
- Mostly `N/A` / `<Content>`. When present: embedded screenshot of selection screen / ALV / Fiori dialogs plus a one-line field description (e.g. `Company Code, Period, Year`). PUR-E-048 lists named dialogs (List Report Screen, Mass Update Buyer Dialog, Reject PR Dialog...).

### 5.5 Field Mapping (conditional — sometimes) / 5.5.1 Output Fields
- Table: `Field Name | Table Field | Remarks`. Usually empty; fill when the enhancement adds/maps fields. Examples: `Storage Bin | ZMMIMXT039-EWM_LGPLA | Editable in ALV; default via WM-E-018; F4 via WM-E-019`; `Purchase Requisition Number = EBAN-BANFN; Buyer = EBAN-ZZ1_BUYER_PRI`. JVA lists output field names as a bare list.

### 5.6 Program Flow / Pseudo Code (mandatory — always; the richest section)
- **Mandatory and substantive.** Step-numbered pseudo-logic. Choose the style by sub-variant:
  - **RAP/Fiori app:** per-app (`Z<area>UI_*_O4`) H4 sub-heading describing each action button (Post / Test Run / Reverse / Manual Remap / Upload). Use RAP statements: `READ ENTITIES ... IN LOCAL MODE`, `MODIFY ENTITIES ... UPDATE FIELDS`, `CREATE BY _data AUTO FILL CID`, `%control = mk-on`; central mapping class methods (`update_description`, `reverse_skf`, `remap_skf`); parallel posting via `CL_ABAP_PARALLEL` + wrapper class (`ZCL_FNACO_E002_PARAL_POSTSKF`); log-table FileStatus `S`/`E`.
  - **Classic ABAP report/program:** Option-by-Option recipe — `1. Initialization & Input Handling`, `2. Reference Data Retrieval & Validation` (read `EKKO/EKPO`, `RESB`, `MATDOC`, `MARA/MAKT/MCH1/MCHB`; FEFO sort by `LWEDT`, filter `CLABS > 0`), `3. ALV Preparation & User Review` (Check = test run), `4. Posting Execution` (`BAPI_GOODSMVT_CREATE` with movement types `105/201/261/281/311/501/Z15/Z91`, `BAPI_TRANSACTION_COMMIT/ROLLBACK`), `5. Result Update & Post-Processing` (`BAPI_OBJCL_CHANGE`, persist to `ZSCMIMT004_TH`). Include status code transitions `M`(Mapped)/`S`(Success)/`C`(Cancelled)/`E`(Error), upsert/duplicate checks, Test-Run vs Productive behaviour.
  - **User-Exit / BAdI validation:** `PERFORM`-style logic citing real fields, the standard table read, the exact **error-message wording with placeholders** and SAP **Message Class + Number** (`Message Class 06 Number 050`; `Class 01 Number 124`), and Type E blocking. Example: `If duplicate in T8JU and not in exception set ZFNAJV_JOA_CROSS_COCODE → raise error: 'JOA number <JOA> is already assigned to company code <BUKRS>'`.
  - **OData/class apps:** per-method `Objective / Step-by-Step Process / Data Mapping Logic`. May document CDS virtual elements (`ZZ_CPF_LINK_TXT` wrapping value in `<a>`, `ZZ_MY_INBOX_URL`).
- For deep RAP/CDS enhancements (JVA-E-052 pattern) you may embed annotated CDS source (`define view entity ... with parameters`, `@Semantics.amount.currencyCode`, `dats_add_months`, `group by`).

### 5.7 Required Transaction Code (conditional — usually/rare)
- The standard tcode / custom program the enhancement plugs into; `N/A` for RAP Fiori apps (no t-code). Examples: `ML81N`, `ME51N`, `VA01/VA02`, `QA32`, `GJAA / GJVV`, `ZMMIMXE026`, `ZME59N`. May be a `Object Type | Object Name` table.

### 5.8 Security Details (conditional — sometimes/rare)
- Roles/authorization objects needed; mostly `N/A`. When filled: tcode-access roles + set-maintenance roles (e.g. `JOA/JV Maintainer: run GJAA/GJVV; Set Maintenance Role: GS02`).

### 5.9 Exception Handling Rules (conditional — sometimes/rare)
- Error conditions, blocking/non-blocking (Type E) behaviour, exact error-message text. Often left `<Content>` because behaviour is described in 5.6 — but **prefer to fill it** with the explicit rollback/validation-fail/log-status rules.

### 5.10 Attributes (conditional — sometimes/usually)
- Small table: `Called Transactions | Function Group | Function Calls` (and sometimes `Custom Objects created`). Mostly blank/`NA`. Examples: `Called Transactions: FIORI APP`; `Called Transactions: GJAA, GJVV; Custom Objects created: Exception set ZFNAJV_JOA_CROSS_COCODE`.

---

## SECTIONS 6–9 — FORM / WORKFLOW / CONVERSION / INTERFACE (mandatory present, mark Not Applicable)
- **MANDATORY to keep in the document, N/A for the Enhancement variant.** Append "Not Applicable" to the heading or set body to `N/A`/`<Content>`. Leave stock sample tables (e.g. Adobe Form `ZF_BILLING_INVOICE` / `API_BILLING_DOCUMENT_SRV`; Interface flow `... → CL_HTTP_CLIENT → SAP CPI iFlow → External Tax Engine`) in place — do not delete.

---

## SECTION 10 — DATA DESCRIPTIONS (mandatory — usually)

Five sub-tables. Fill in detail for new-custom-table enhancements; leave as empty skeleton/`N/A` for pure logic enhancements or when fields are created via Custom Fields & Logic app (then document the append in 10.1).

- **10.1 Existing** objects: `Object Name` + `Field Name | Data Element | Domain | Description`. Use to document appended fields on standard tables (`CI_QALS`, `EBAN`, `VBAK`) and existing Z tables.
- **10.2 New** objects: `Object Name` + `Expected Size` + `Field Name | Data Element | Domain | Description | Key Field(s)`. First key row is CLIENT (`MANDT/CLNT`). Real example: `ZFNACOA014` keys `CLIENT, ZE_MAIN_ID(PERNR_D/PERNR/Personnel Number) X, ZE_JOBACT(ZE_JOBACT/ZD_JOBACT/Job Activity) X`.
- **10.3 New Domains:** `Domain Name | Description | Data Type/Length | Output Length | Lower Case | Check Table`.
- **10.4 New Data Elements:** `Data Element Name | Description | Domain | Parameter ID | Field Labels`.
- **10.5 Update Method for Tables.**

---

## SECTION 11 — USAGE DETAILS (mandatory — usually)

Fixed sub-headings (fill or mark N/A; do not delete):
- `Frequency and Timing of Run` (monthly / quarterly / yearly / Ad Hoc / On Demand).
- `Expected Transaction Volume` (e.g. `~5,000 line items per contract`, else `N/A`).
- `Triggering Event or point from WRICEF Execution`.
- `Processing Requirements` (batch/on-demand with sub-bullets Submission/Scheduling/Run Frequency/Start Date/Start Time/Estimated Volume/Parameters/Job Dependencies/Constraints/Variant).
- `Distribution` (users + channel; stock example `Procurement Managers, Email, 5 users; Senior Buyers, Report Execution, 20 users`).

---

## SECTION 12 — TECHNICAL UNIT TEST SPECIFICATIONS (mandatory — usually)

### 12.1 Key Test Conditions and Considerations
- Table: `No | Test ID | Conditions | Expected Results`. Test IDs `<WRICEF-ID>-NNN` or plain `001/002`. Tag conditions `[Positive]`/`[Negative]`; use nested roman-numeral sub-lists for multi-step conditions; cover test-run vs actual-run.
- Always include the note: `NOTE: Please refer to Unit Test Plan Document for the Unit Test cases and Actual result evidence.`
- For validation enhancements include concrete pass/block cases with sample values and the exact error text (e.g. `Duplicate JV always block: JV=C1004; BUKRS=1001 → Error: 'JV number C1004 is already assigned to company code 1004'`).

---

## SECTION 13 — APPENDIX (conditional — sometimes/rare)

- Heading always present. Hold **Transport Request (TR) numbers** and supporting evidence/screenshots, else `Not Applicable`. TR format `S4DK<6 digits> <user> <description>` (e.g. `S4DK903370 ZTASSAWANP SHANA_PUR-E-116_Auto PO for Stock items`), split into Workbench / CDS / Customizing TRs. Some docs put these under a non-template `TR Details` heading in Section 3 instead.

---

## SUB-VARIANTS (pick one or more; each adds requirements)

### A. Custom Fiori app (RAP / Fiori Elements / OData V4)
Covers RAP maintenance apps, read-only List Report/Log apps, Excel upload tools, transactional draft apps.
- **MUST** fill **Section 4.4.1 RAP Architecture** (`Layer | Component | Technology`) and **4.4.2 CDS View Design** (Interface `ZI_*`/`Z<area>I###`, Consumption `ZC_*`/`Z<area>C###`, Behaviour Definition + Impl class `Z*BP_*`/`ZSCMPUBP_*`, Service Definition `ZSRV_*`/`Z*UI_*`, Service Binding ending **`_O4`**).
- **MUST** list every app object in the **Section 5 header `Enhancement Name`** with one-line purpose, suffix-coded `_POS`/`_RDC`/`_REM`/`_UPLFILE`/`_REP`/`_LOG`/`_TMG`.
- **MUST** write **5.6** in RAP idiom (`READ/MODIFY ENTITIES`, `IN LOCAL MODE`, `CREATE BY _data AUTO FILL CID`, `%control = mk-on`, action handlers; parallel posting via `CL_ABAP_PARALLEL` + wrapper class where applicable).
- **5.7 Required Transaction Code = `N/A`** (Fiori apps have no t-code); 5.10 Called Transactions may be `FIORI APP`.
- New custom tables → fill **Section 10.2** with full field/key inventory.

### B. User-Exit / BAdI / Enhancement-spot / Implicit Enhancement
Covers VOFM/MV45AFZZ user-exits, process BAdIs (`IF_EX_ME_PROCESS_REQ_CUST~POST`, `BADI_ESH_IF_F4_MODIFY_STEP`), custom includes in standard programs.
- **MUST** fill **5.2 SAP Standard Object Enhancement** naming the exact standard program/Include/BAdI/exit and the upgrade-safe technique ("implicit enhancement implementation, no modification key, fully transportable").
- **MUST** fill the **Section 5 header** `Enhancement Type` (BADI / Custom include / user-exit), `Method/Sub Routine/Function Module`, `Enhancement Implementation Name`, and `Execution Timing` (e.g. `before commit/save`).
- **MUST** give **5.6** as PERFORM/method pseudo-logic with real fields, **Message Class + Number**, exact error-message text and Type E blocking; **MUST** fill **5.9 Exception Handling Rules**.
- **5.7** = the standard tcode invoking it (e.g. `GJAA`, `VA01`, `ML81N`). Section 4 RAP tables = `Not Applicable`.

### C. Custom program / ECC retrofit (classic ABAP report-program enhancement)
Covers enhancing existing `Z<MM/FI/IM>...` programs/FMs (`ZMMIMXE026`, `ZMMPURE068`, `ZFITAXR030`, FM `ZMMPURE103_GET_PRICE_PO`).
- **MUST** state in **2.1 / 5.1** the ECC→S/4HANA "what changed" narrative (removed obsolete logic, table→CDS substitutions like `VBUK`→`v_vbuk_cds`, hardcode→Z constant table, warning→error+save-block).
- **MUST** write **5.6** as the Option-by-Option / numbered-PERFORM recipe with BAPIs, movement types, Check(test-run)/Save(post) pattern and rollback.
- **MUST** name the program/tcode in the **Section 5 header `Project Name`** and **5.7**. Record TR in Section 13.
- Selection-screen-bearing programs **SHOULD** fill **4.1** (`Field Name | Technical Field Name | Data Type | Length | Type | Mandatory | Default Value`).

### D. Field extension via Custom Fields & Logic (Key-User Extensibility)
Covers `ZZ1_*` fields appended to standard objects/tables.
- **MUST** fill **5.3.1 Custom Field Design** with the real `Field Name`, `Field description`, `Type`, and a **correctly customised** `Created Using` (App: Custom Fields and Logic / real Business Context / real UI Section). Do NOT leave the Sales/VA01 boilerplate.
- **MUST** document the append in **Section 10.1** (Object Name = standard table, e.g. `CI_QALS`, `AFRU`, `EBAN`).
- **BAPI extension flavour:** if extending via `EXTENSIONIN`, document the paired value structure (`ZBAPE_VBAK01`) + X-indicator structure (`ZBAPE_VBAKX01`) and append structures (`ZVBAKKOZ01`/`ZVBAKKOZX01`) in 5.2 and Section 10.

### E. Umbrella / Lift & Shift remediation
- Object Overview fields may say `All Workstreams / All Complexities / All Priorities`; most sections delegate to an external tracker (`Technical Remediation Documentation.xlsx`). Keep all headings, mark detail sections N/A with the tracker reference.

---

## COMMON MISTAKES / N/A GUIDANCE

- **Do NOT delete inapplicable sections.** Sections 6,7,8,9 (and 4 for non-RAP enhancements) stay in the doc, marked `Not Applicable`/`<Content>`, with stock sample tables intact.
- **Do NOT leave Section 5.6 thin.** It is the mandatory richest section — never `<Content>`.
- **Do NOT leave the `Created Using` Sales/VA01 boilerplate** when the field is on a non-SD object — customise the Business Context and UI Section.
- **Do NOT invent objects or values.** In V0.1/V0.X drafts keep placeholders rather than fabricating.
- **Mark N/A (not blank)** for: 3.2 Transaction Volume (almost always N/A); 3.1.2/3.1.3/3.1.4 (usually N/A); 5.4 Screen Layout when no custom screen; 5.5 when no field mapping; 5.7 when a Fiori RAP app (no t-code); 5.8 when standard authorization suffices; 5.3.1 when no custom field is added.
- **Always cross-reference sibling WRICEF IDs** in 1.3/3.3 when prerequisite objects come from other WRICEFs.
- **Always keep** the front-matter Guideline block, BTP/Interface consolidation table, Document Approval, Revision History, and the Section 12 "refer to Unit Test Plan" note.

---

## NAMING CONVENTIONS (enforce)

- **Filename:** `PTTEP_SHANA_TD_<WRICEF ID>_<Description>_V<x.y>_<YYYYMMDD>.md` (FD counterpart uses `_FD_`).
- **WRICEF ID:** `<MODULE>-E-<NNN>` (hyphen or underscore; `&`-joined when consolidated).
- **Custom programs/objects:** `Z<MODULE><AREA><TYPE><NNN>` (e.g. `ZSDXXXC001`, `ZMMPURE067`, `ZFITAXR030`); ECC retrofits keep legacy program names and `RIMX###/EIMX###/IIMX###` aliases in the title.
- **Custom DDIC tables:** `Z<area><module>A/T###` (A=application/result, T=transactional/staging), e.g. `ZFNACOA014`, `ZFNACOT004`, `ZSCMIMT004_TH`, `ZMMPURT011/016`; country suffix `_TH`/`_MY`.
- **Data elements `ZE_*` paired with domains `ZD_*`** (`ZE_JOBACT`/`ZD_JOBACT`); standard DE/domain reuse (`PERNR_D`, `BUKRS`, `KOSTL`, `ANLKL`, `AFABE`).
- **RAP/CDS:** interface `ZI_*` / `Z<area>I###`; consumption `ZC_*` / `Z<area>C###`; behaviour pool `Z*BP_*`/`ZSCMPUBP_*`; service def `ZSRV_*`/`Z*UI_*`; **service binding `_O4`** (OData V4). App suffixes `_POS/_RDC/_REM/_UPLFILE/_FILE/_REP/_LOG/_TMG/_TM/_MA`.
- **Classes:** `ZCL_<area>_<purpose>`; parallel wrappers `ZCL_*_PARAL_*`; generic wrappers `*_WRAPPER`.
- **Key-user fields:** `ZZ1_<name>_<suffix>` (`ZZ1_INTCOLINK_FAA`, `ZZ1_CPF_STATUS_PRI`); suffix convention SDH/PDH/PDI/PRI/CON.
- **Status codes:** `M`=Mapped, `S`=Success, `C`=Cancelled, `E`=Error.
- **Movement types inline:** `105, 201/261/281, 311/313/315, 501, Z15, Z91`.
- **Standard reuse:** `BAPI_GOODSMVT_CREATE` + `BAPI_TRANSACTION_COMMIT/ROLLBACK`; `BAPI_OBJCL_CHANGE`; `BAPI_SALESORDER_CREATEFROMDAT2` + `EXTENSIONIN`; `MASS_CHANGE_PURCHASE_REQ`, `READ_TEXT`.
- **Transport Requests:** `S4DK<NNNNNN> <user> <description>`.

## Must-have checklist (before sign-off)

- [ ] Filename follows PTTEP_SHANA_TD_<WRICEF ID>_<Description>_V<x.y>_<YYYYMMDD>.md and the cover shows the WRICEF ID + Title
- [ ] Front matter present: PTTEP logo/title block, 'Guideline to update this document' boilerplate, and 'BTP / Interface Application – WRICEFs' (Module|WRICEF No|Description) consolidation table
- [ ] Document Approval table (Prepared/Validated/Reviewed/Endorsed by) and Document Revision History table (row 1.0 = 'Creation of document') present before the Table of Contents
- [ ] Section 1 Object Overview fully filled with WRICEF Type showing all six types and Enhancement marked/bolded; Nature, Business Process (dotted code+name), Complexity, Priority(P1), SI Functional, SI Developer, Business Owner populated
- [ ] 1.1 Related Documents lists the BPE Blueprint and Previous Functional Specification doc with links
- [ ] 1.2 Assumptions and 1.3 Dependencies/Constraints filled (or N/A), with sibling WRICEF IDs cross-referenced where prerequisite objects come from other WRICEFs
- [ ] 3.1.1 Package filled with the correct Z/Y namespace (cloud/RAP uses *_CLOUD; classic logistics uses Y_LOGISTICS/ZSCM); 3.1.2/3.1.3/3.1.4 set to N/A or real values
- [ ] Section 5 header table filled: Enhancement Name (single name OR numbered list of Z<area>UI_*_O4 apps), Enhancement Type, Project Name, Method/Sub Routine/FM, Enhancement Implementation Name, Execution Timing
- [ ] 5.6 Program Flow / Pseudo Code is substantive (NOT <Content>) and in the correct idiom for the sub-variant (RAP READ/MODIFY ENTITIES + CL_ABAP_PARALLEL; classic Option-by-Option + BAPI_GOODSMVT_CREATE + COMMIT/ROLLBACK + status M/S/C/E; or user-exit/BAdI with Message Class+Number, exact error text and Type E blocking)
- [ ] For RAP/Fiori-app enhancements: Section 4.4.1 RAP Architecture and 4.4.2 CDS View Design are filled, with the OData V4 service binding ending _O4; 5.7 Required Transaction Code = N/A
- [ ] For User-Exit/BAdI enhancements: 5.2 SAP Standard Object Enhancement names the exact standard program/Include/BAdI/exit and the upgrade-safe technique; 5.9 Exception Handling Rules filled
- [ ] 5.3.1 Custom Field Design filled with real ZZ1_<name>_<suffix>, type, and a correctly customised 'Created Using' (NOT the leftover Sales/VA01 boilerplate) whenever a custom field is added; otherwise Not Applicable
- [ ] Section 10 Data Descriptions completed for any new custom DDIC tables (10.2 with field/data-element/domain/key columns, CLIENT as first key) and any appended fields documented in 10.1
- [ ] Sections 6,7,8,9 (and 4 when no RAP/report) retained in the document and explicitly marked Not Applicable — not deleted
- [ ] Section 12.1 test table present with Test IDs and the note 'Please refer to Unit Test Plan Document for the Unit Test cases and Actual result evidence.'
- [ ] Naming conventions enforced throughout: Z/Y-namespaced objects, ZI_*/ZC_* CDS, ZCL_<area>_<purpose> classes, ZE_*/ZD_* data elements/domains, _O4 service bindings, ZZ1_* key-user fields; Transport Requests (if any) recorded as S4DK###### in Section 13
