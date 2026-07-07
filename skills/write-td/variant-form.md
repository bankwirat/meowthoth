# /write-td Authoring Module — VARIANT: FORM (WRICEF Type = Form)

> Scope: PTTEP SAP S/4HANA Technical Design (TD) for a **Form** object (WRICEF ID pattern `<MODULE>-F-NNN`, e.g. IM-F-113, IM-F-086, IM-F-133, WM-F-008, TAX-F-008/033/074/078).
> Filename pattern: `PTTEP_SHANA_TD_<WRICEF ID>_<Description>_V<x.y>_<YYYYMMDD>.md`.
>
> **Golden rule of this variant:** every Form TD physically contains the FULL universal WRICEF template (Sections 1–13, including 4 Report, 5 Enhancement, 7 Workflow, 8 Conversion, 9 Interface). For a Form you **author Sections 1, 2, 3, 6, 10, 11, 12, 13** and **stub all other sections** with `<Content>`, `N/A`, or the empty template tables. **Never delete a heading** — the "Guideline to update this document" forbids adding/removing sections without approval.
>
> Two valid authoring styles seen in the corpus — pick ONE and stay consistent:
> 1. **Concise template-filling** (IM-F-113, IM-F-133, WM-F-008, all TAX forms): keep the original italic template guidance, fill the cells, leave optional sections as placeholders.
> 2. **Verbose AI-expanded** (IM-F-086): rewrite each section into numbered multi-point prose; replaces the vertical Object Overview table with one wide horizontal row; fills normally-empty tables (6.4, 6.7) with 14+ numbered rows.

---

## COVER / FRONT MATTER (MANDATORY — present in all 8 docs)

### Guideline to update this document (MANDATORY)
Boilerplate paragraph: do not add/change/remove sections without approval; the commonly-used sections are **1, 2, 3, 10, 11, 12** (for a Form add **6**). Keep verbatim.

### BTP / Interface Application (MANDATORY, usually stub)
Consolidation note + empty table. Columns: **Module | WRICEF No | Description**. Leave blank for a Form unless BTP-side artifacts exist.

### Document Control Information (MANDATORY)
- **Document Approval** table — columns: **Action | Name | Position | Date**. Rows: Prepared by, Validated by, Reviewed by, Endorsed by. Use placeholders `<ACN Team Lead>` (validate), `<PTTEP Tech Lead>` (endorse). ACN = Accenture (SI); ZyGen = dev sub-vendor. Example: `Prepared by | Chutima Chanprasert | | 13/02/2026`.
- **Document Revision History** table — columns: **Version | Amendment / Change | Changed By | Reviewer | Date**. Example: `1.0 | Creation of document | <author> | | <date>`.
- **Table of Contents**.

---

## SECTION 1 — OBJECT OVERVIEW (MANDATORY, always)
Fixed 12-field key/value table (2-column vertical; verbose style may use one wide horizontal row — IM-F-086).
Fields (exact): **WRICEF ID | WRICEF Title | Workstream/Module | WRICEF Detail Description | WRICEF Type | WRICEF Nature | Business Process | Complexity | Priority | SI Functional | SI Developer | Business Owner**.
Rules:
- **WRICEF Type** must render all six options *Report / Interface / Conversion / Enhancement / Form / Workflow* with **Form** selected/bolded.
- **WRICEF Nature** is a controlled value: `New`, `Print Form and Driver Program`, or `Retrofit with change`.
- **Business Process** = dotted code (e.g. `03.04.03.10 Material Write_Off`, `01.01.07.03 Withholding Tax`).
- **Complexity** = Low/Medium/High; **Priority** = P1/P2.
- Names: SI Functional / SI Developer (may be `TBC`); Business Owner often `PTTEP Tax team` or a person. Blank fields → `-` or `TBC`.
Example: `IM-F-113 | Print IM Count Sheet for MY | SCM-IM | <desc> | Form | New | 03.04.03.10 | Medium | P1 | <name> | TBC | <owner>`.

### 1.1 Related Documents (MANDATORY)
3-column table: **No | Document Type | URL / Attachment / Remarks**.
Row 1 = BPE document (SharePoint link to D2.1 Blueprint), Row 2 = Previous Functional Specification (FD/FS link or PDF). Tax/retrofit forms add multiple legacy ECC-era FS .docx rows; IM-F-086 adds sample PDF, ECC reference program/transaction, Adobe template xlsx.
Example: `1 | BPE document | [SHANA]_D2.1_BPE_03.04.03 Inventory Management_VF_20250711.docx` / `2 | Previous Functional Specification doc | PTTEP_SHANA_FD_IM-F-113_VF_20251204.pdf`.

### 1.2 Assumptions (MANDATORY)
Free-text bullets/lettered list. Common themes: condition records for printing maintained; printer config in place; users authorized for the Print Fiori app/option; approval via DocuSign outside SAP; output is PDF. May be a single line (`Not Applicable` / `Condition Records for printing are maintained.`). Verbose style (IM-F-086) = 10 lettered items (a–j) on status gating, volume ~100/yr, VISMA/OpenText out of scope.
Example: `Users have appropriate authorization to use Print Count Sheet option Fiori application.`

### 1.3 Dependencies / Constraints (MANDATORY)
Free-text bullets; simple cases `Not Applicable` / `Printer Configuration is in place.`. Reference prerequisite WRICEFs (e.g. the WHT report feeding the form). IM-F-086 = 10 numbered constraints (status gating, custom-table integrity, auth control, A4/Letter only, Malaysia region-scoped, external archiving).
Example: `WRICEF TAX-R-041: MM: WHT Report` / `Physical inventory document must be created with correct details prior to printing.`

---

## SECTION 2 — DEVELOPMENT DESCRIPTION (MANDATORY, always)

### 2.1 Development Description / Overview (MANDATORY)
Prose paragraph: what document is generated (count sheet / disposal form / transfer form / WHT certificate), the **trigger** (custom Fiori app / print option / output determination / standard t-code), the **output** (PDF), and the **downstream flow** (DocuSign approval, RD/IRD submission, ArchiveLink). Tax forms add currency/branching rules (MMK vs USD vs doc currency). Verbose style = 7 numbered paragraphs.
Example: `This development delivers a SAP Fiori application that enables users to print an Adobe Form based on business data stored in a custom Z table (ZSCMIMA053_HDR, ZSCMIMA053_ITEM).`

---

## SECTION 3 — TECHNICAL INFORMATION (MANDATORY container; subsections vary)

> **Retrofit inversion (TAX forms):** put the real change logic HERE under "Technical Information" — currency branching (MMK/USD/doc-currency), DTA tax-code→rate mapping, radio-button conditions on WITH_ITEM — because Section 6 layout already exists from ECC and will be `Not Applicable`/`No change`.

### 3.1 Attributes (MANDATORY in practice)
Table fields: **Package | Logical Database | Report Category (Module) | Security / Authorization**.
Only **Package** is consistently filled; the rest usually `<Content>`. Packages: `ZSCM_CLOUD` (SCM), `ZFNA` (Finance), example custom `ZMDF_MM_MY`.
Example: `Package: ZFNA - Package for Finance and Accounting`.

### 3.2 Transaction Volume (RARE — usually `<Content>`)
Fill only if known. Example (IM-F-086): `~100 MDF forms per year; real-time on-demand, not batch`.

### 3.3 Dependencies / Pre-requisites (RARE — empty table)
Columns: **S/N | Dependency / Pre-requisite Details**. Leave blank unless verbose.

### 3.4 Assumptions (technical) (RARE — empty table)
Columns: **S/N | Assumptions Detail**. Typically blank.

### 3.5 Technical Flow Diagram (CONDITIONAL — include if app/RAP-delivered)
Embedded flowchart image (user selects print → validate → fetch data → render PDF → download/DocuSign) or `<Content>`.

### 3.6 Terminology (RARE — empty table)
Columns: **Term | Description | Abbreviation**. Almost always blank.

---

## SECTION 4 — REPORT DETAILS (CONDITIONAL — repurposed only for RAP/Fiori-delivered print drivers)
**Fill ONLY if the form is delivered via a Fiori/RAP app (IM-F-113).** Otherwise leave `<Content>`/empty (Smart Forms and retrofit tax forms leave it empty).
When filled, document: **Program Name**; Selection-Screen fields table (**Field Name | Technical Field Name | Data Type | Length | Type (SO/P/RB/CB/PB) | Mandatory | Default Value**); Output Fields; Program Flow; and the RAP stack:
- "Architecture for RAP Based Model" table — **Layer | Component | Technology**.
- "Tools Used" table — **Tool | Usage**.
Examples: `Program Name: ZSCMIM_PRINTCOUNTSHEET`; `Physical Inventory Document | IBLNR | CHAR | 10 | SO | ...`; `Service Definition: ZSCMIMUI_ZSCMIMC113_O4 provider contracts odata_v4_ui; expose ZSCMIMI113 as ZSCMIMC113`; `Behavior class ZCL_SCMIMBP113; action 'print_preview' result ZSCMIMD113_PREVIEW`; tools `ADT (Eclipse) | dev`, `Fiori Elements List Report Template`, `Gateway Client /IWFND/GW_CLIENT`, `/n/IWFND/V4_ADMIN`.

---

## SECTIONS 5, 7, 8, 9 — ENHANCEMENT / WORKFLOW / CONVERSION / INTERFACE (STUB — N/A for a Form)
Keep the headings and their template tables; fill with `N/A` or `<Content>`. Do not delete.

---

## SECTION 6 — FORM DETAILS (MANDATORY — the heart of this variant)

### 6.1 Form Information (MANDATORY)
Key/value table: **Form Name | Form Description | Type (SAPScript / Smart Forms / Adobe Forms)**.
- **Form Name** = Z-named object(s), comma-separated if multiple. Adobe: `ZSCMIMAF113`, `ZSCMIMAF133`; Smart Forms (EWM): `ZSCMEWSF001, ZSCMEWSF002, ZSCMEWSF003`; legacy/retrofit tax keep ECC names `ZFITAXF006 / ZFITAXF007 / ZFITAXF007_PND1KOR`.
- **Type** renders the literal string `SAPScript  Smart Forms  Adobe Forms` with the chosen one selected/bolded.
- Thai descriptions may appear in Thai script.
Example: `ZSCMIMAF113 | IM Count Sheet for MY | Adobe Forms`.

### 6.2 Form Architecture Overview (USUALLY — `Not Applicable` only if retrofit)
Bulleted/prose **trigger flow**: source object/tables → Output Determination (often `Not Applicable, Manual Transaction run`) → Form name → Output channel. Tax forms mention **Output Group AP1/AP2**. Verbose style = 9 numbered paragraphs (custom transaction → fetch tables → driver → Adobe interface → PDF download → DocuSign → ArchiveLink/OpenText).
Example: `SAP S/4HANA — Physical Inventory Document (ISEG, IKPF) — Output Determination: Not Applicable, Manual Transaction run — Adobe Form: ZSCMIMAF113 — Output: Print`.

### 6.3 Form Template Design (MANDATORY)
Attribute/Value table. Rows: **Adobe Form Name (or Smart Form Name) | Interface | Layout Tool | Page Format | Language Support | Output Channels**.
Boilerplate: **Layout Tool = `Adobe LiveCycle Designer / BAS`**; Page Format `A4 Portrait`/`A4 Landscape`; Language `EN` or `EN / MY / TH` or `TH`; Output Channels `Print` or `Email, Print, Archive`.
Interface naming: `ZSCMIMAI113`, `ZSCMIMAI133`, or `ZIF_<id>_MDF`.
Verbose style expands to a 20+ row attribute table (Form Technology SFP, Trigger Mechanism, Distribution Method, Layout Details, Key Features, Exception Messages).
Example: `Adobe Form Name: ZSCMIMAF113 | Interface: ZSCMIMAI113 | Layout Tool: Adobe LiveCycle Designer / BAS | Page Format: A4 Landscape | Language: EN | Output Channels: Print`.

### 6.4 Form Attributes (RARE — empty table; verbose fills it)
Columns: **Object | Name**. Leave blank in concise style. Verbose (IM-F-086) fills 14 numbered rows: Form Type, Output Format, Triggering Event, Source Tables, Print/Driver Program, Form Interface, Layout & Logos, Sorting/Page Breaks, Language, Printer, Roles, Distribution, Exception Handling, Volume.

### 6.5 Field Mapping (USUALLY MANDATORY)
#### 6.5.1 Output Fields
Core table. Two flavours — pick by sub-variant:
- **(a) Simple 3-column** (IM/WM new forms): **Field Name | Table Field | Remarks**. Put conditional/derivation logic in Remarks.
  - `Company | T001-BUTXT | Pass BUKRS from PI Document header to T001 and get value of BUTXT`
  - `S. Type | ISEG-BSTAR | If BSTAR=1 Print 'UnRes', Else If 2 'QI', Else If 4 'Block'`
  - `FROM | N/A | Concatenate FROM_PLANT, FROM_WBS, FROM_SLOC separated by / e.g. 4410/401-00166.02.01/1000`
  - EWM Adobe naming: `f1_who | /scwm/ordim_o-who ; f8_maktx | makt-maktx`
- **(b) Retrofit 6-column** (TAX-F-033/074/078): **Form Field Name | SAP Field Name(s) | SAP Table Name(s) | Field Type | Field Length | Section of Output File (Header/Body/Footer)**. Use numbered fields and literal `No change` for inherited ECC cells.
  - `[14] Amount paid | WT_QSSHH | WITH_ITEM | ... | ... | Body`
  - `[22] Profit Center | PRCTR | ACDOCA | CHAR | 10 | Footer`

### 6.6 Program Logic (MANDATORY)
Driver/print-program pseudo-logic narrative. Standard pattern (split into Get Header Data / Get Item Data / Print / Preview processes):
1. Validate input key exists & not deleted/completed.
2. Fetch header data (CDS view).
3. Fetch item data (CDS view).
4. Call `print` / `print_preview` method on RAP behavior pool or ABAP class.
5. Render PDF via **Adobe Document Services (ADS)**.
6. Convert to **Base64**; return filename/status/message.
Retrofit tax forms write requirement description + conditional rate/currency logic instead.
Example: `The program triggers method 'print' in ABAP class ZCL_SCMIMBP113 ... calls parallel class zcl_scmim_printcount_parallel ... renders PDF via ADS, converts to Base64.` / EWM: `/SCWM/ORDIM_O holds open tasks; when confirmed record moves to /SCWM/ORDIM_C (TOSTAT='C').` / Tax: `If tax code D1 print rate 8%, D2 10%, H1 8%, H3 5%.`

#### 6.6.1 Data Source (CDS Based) (USUALLY — `Not Applicable` for retrofit/Smart Forms)
Name interface & consumption CDS views and join logic. Table: **View Name | Purpose | Join Logic | Annotations | Class Implementation**.
Pattern: Interface View `Z<module>R<nnn>_HEADER`/`_ITEM` (or `ZI_*`) join standard `I_*` views; Consumption View `Z<module>C<nnn>_HEADER`/`_ITEM` used in service definition. Standard CDS used: `I_PhysInvtryDocHeader, I_StorageLocation, I_Product, I_Supplier, I_Material, I_Plant, I_CompanyCode`.
Example: `Interface View ZSCMIMR113_HEADER: I_PhysInvtryDocHeader join I_StorageLocation on Plant & StorageLocation; Class Implementation: ZCL_SCMIM_COUNTSHEET`.

#### 6.6.2 Data Source (API Call) (CONDITIONAL — only if the driver calls an external/OData API; else `N/A`)
Document endpoint, method, request/response payload. Usually `N/A` in this corpus (data comes from CDS or Z-tables, not API).

#### 6.6.3 Adobe Form Details (USUALLY — for Adobe Forms; `N/A` for Smart Forms/SAPScript)
Attribute/value table: **Tool | Binding Method | Dynamic Table | Translations | Version Control**.
Boilerplate: Tool `Adobe LiveCycle Designer / BAS`; Binding `XML Schema-Based Interface` (schema from interface CDS / interface name); Dynamic Table `Invoice items table (repeatable rows)`; Translations `Managed via Form Text Elements`; Version Control `Enabled in SFP transaction`.

### 6.7 Form Output (USUALLY)
Bulleted layout spec: **Main Heading, Sub-Heading, Totalling, Sort Criteria, Orientation, Page Breaks, Form Paper Size, Font and size**.
- Font table: **Section | Font | Size | Remark** — e.g. Header/Title `Arial Bold 10–11pt`, Field Labels `Arial Bold 9pt`, Body `Arial Regular 8–9pt`, Footer `Arial Italic 8pt`.
- "Form Layout" table: **Section | Description** — Header Section / Item Table / Summary / Footer / QR Code-Barcode + embedded sample image.
- N/A for totalling/sort if not applicable.
Example: `Orientation: Landscape; Page Breaks: new page when different SLOC; Paper Size: A4 or Letter; Footer: Counted By / Verified By (End User) / Verified By (Finance) with space for Sign, Name & Date`.

### 6.8 Layout Set (CONDITIONAL — fill for IM Adobe forms with dynamic tables; else `<Content>`)
Paragraph/window/page handling + layout-set image. Notes on header repeat per page, footer on last page only, dynamic column width.
Example: `Repeat table header in body; new page with header per Storage location (Sloc); Footer on last page only; column width adjusts to content.`

### 6.9 Logos (CONDITIONAL — `N/A` or PTTEP logo)
Location of bitmap/standard text ID (SE78 / MIME repository). Example: `PTTEP logo as per corporate standards (top of form)`; or `[20] Signature | SE78 | Custom`.

### 6.10 Barcodes (RARE — `N/A`)
Bullets if used: Barcode Field Name, Verification of Barcode Printing Capability. No real barcodes in this corpus → `N/A`.

### 6.11 Standard Text (RARE — placeholder bullets, usually unfilled)
Bullets: **Name | Description | Paper Size | Output Device | Printer Type | Pre-printed paper: Y/N | Print Volume**.

### 6.12 Output Format (CONDITIONAL — fill if known; else placeholder)
Portrait/landscape + A4. Example: `PDF (Adobe, landscape orientation); A4`.

### 6.13 Execution Mode Details (CONDITIONAL — empty bullet skeleton usually)
Two-branch template:
- **Transactional:** Output Type | Navigation Path | Batch Job Name.
- **Stand Alone:** Generic Select Options | Printer Name | Paper Size | Print Preview.
Example: `Ad hoc / on-demand, manual print from custom transaction`.

### 6.14 Miscellaneous Requirements (RARE — bullet skeleton, unfilled)
Bullets: **Address Format | Date Format | Language Format | Decimal Format**.

### 6.15 Output Management Setup (BRF+) (RARE — `Not Applicable`)
These forms are triggered manually (no NACE/BRF+). Example: `No NACE output type configuration is required; form triggered solely via manual execution.`

### 6.16 Security Requirements (CONDITIONAL — `<Content>`/`Not Applicable` or role list)
Example: `Restricted to End Users, Warehouse Operators, Material Management Team with authority for the MDF process.`

### 6.17 Exception Handling Rules (CONDITIONAL — fill for app-delivered forms)
Error conditions + messages for the print action; or embedded image.
Example: `MDF no. does not exist; Deleted MDF cannot be printed; Completed MDF cannot be printed.` / `Error: 'PI document does not exist'.`

---

## SECTION 10 — DATA DESCRIPTIONS (USUALLY MANDATORY for new CDS/structures)
Document the new CDS interface and header/item structures the form consumes.
- **10.1 Existing** (CDS/Tables/Structures) — usually empty.
- **10.2 New** — table per object: **Object Name | Field Name | Data Element | Domain | Description | Key Field(s)**. Field Name = camelCase CDS field; Key marked `X`.
  - `ZSCMIMR113_HEADER: PhysicalInventoryDocument | IBLNR | BELNR | PI Document | X`
  - `FiscalYear | GJAHR | GJAHR | Fiscal Year | X`
  - `ZSCMIMR113_ITEM: PhysicalInventoryDocumentItem | DZEILE | ZEILE | Item | X`; `Material | MATNR | MATNR | Material`; `MaterialBaseUnit | MEINS | MEINS | UOM`
- **10.3 Domains** — table: **Domain Name | Data Type/Length | Output Length | Lower Case | Check Table**. Usually empty.
- **10.4 Data Elements** — usually empty.

---

## SECTION 11 — USAGE DETAILS (USUALLY MANDATORY)
Sub-headed prose (italic template guidance may remain with `<Content>`):
- **Frequency and Timing of Run** (monthly/quarterly/yearly/Ad Hoc).
- **Expected Transaction Volume**.
- **Triggering Event** (e.g. user selects Print Count Sheet / Print MDF option).
- **Processing Requirements** (Submission / Scheduling / Run Frequency / Start Date-Time / Volume / Dependencies / Variant).
- **Distribution** (users + channel).
Example: `Ad Hoc / annual physical inventory; Triggering Event: user selects Print Count Sheet option.`

---

## SECTION 12 — TEST (USUALLY MANDATORY)

### 12.1 Technical Unit Test Specifications / Key Test Conditions
4-column table: **No | Test ID | Conditions | Expected Results**. Plus boilerplate note referring to the Unit Test Plan Document.
Standard cases: generate form OK; invalid key error; multi-line-item paging (footer on last page only); multi-SLOC new page + header repeat; deleted items not printed; repeat print.
Example: `001 | Print IM Count Sheet form | <conditions> | PDF generated with correct details and downloadable` / `002 | Enter incorrect PI document number | | Error 'PI document does not exist'`.

---

## SECTION 13 — APPENDIX (USUALLY MANDATORY)
Boilerplate guidance line; record **Transport Requests (TR)** as a Workbench + Customizing pair: `S4DK<nnnnnn> <user> <text>`. May embed screenshots/email references.
Example: `TR Workbench: S4DK904545 ZTASSAWANP SHANA_IM-F-113_Print IM Count Sheet for MY` / `TR Customizing: S4DK904549 ...`.

---

## SUB-VARIANTS (pick one; each adds mandatory artifacts)

### SV-1 — Adobe Forms via RAP / Fiori Elements (IM-F-113)
Print form delivered through a Fiori app. **MUST have:**
- Section **4 Report Details** filled with the RAP stack (Interface View `Z*R*`/`ZI_*` → Behavior Definition with action `print`/`print_preview` → Service Definition `Z<module>UI_Z<module>C<nnn>_O4` contracting `odata_v4_ui` → Service Binding `OData V4 - UI` → Fiori Elements **List Report**).
- "Architecture for RAP Based Model" (Layer/Component/Technology) and "Tools Used" tables (ADT/Eclipse, `/n/IWFND/V4_ADMIN`, `/IWFND/GW_CLIENT`).
- **6.6.1 Data Source (CDS Based)** filled; **6.6** describes ADS render + Base64 return; behavior pool `ZCL_SCMIMBP<nnn>`; preview structure `Z<module>D<nnn>_PREVIEW`.
- **Section 10** populated with the new CDS HEADER/ITEM fields.
- **6.3** Adobe Form `ZSCMIMAF<nnn>` + interface `ZSCMIMAI<nnn>`; **6.6.3** Adobe Form Details boilerplate.

### SV-2 — Adobe Forms over custom Z-tables (driver program) (IM-F-133)
Driver reads custom tables (e.g. `ZSCMIMA053_HDR`, `ZSCMIMA053_ITEM`) directly — no intermediate staging, no RAP. **MUST have:**
- **6.6** names the control class (e.g. `zcl_scmim_zmtfform`); **6.5.1** maps printed fields to the Z-table fields with concatenation/derivation Remarks.
- **6.6.1** may be `Not Applicable` (no CDS) — state so explicitly.
- Section 4 left empty/`<Content>`.

### SV-3 — Adobe Interactive Forms + external distribution (verbose) (IM-F-086)
Adobe Interactive Form (SFP) with DocuSign + OpenText/ArchiveLink + VISMA. Custom MDF transaction trigger (no NACE). **MUST have:**
- Verbose numbered prose throughout; wide single-row Object Overview; filled **6.4** (14 rows) and **6.7**.
- **6.2** documents full trigger→fetch→driver→interface→PDF→DocuSign→ArchiveLink chain.
- External systems (DocuSign/VISMA/OpenText) clearly marked **out of scope** in Assumptions/Constraints.
- **6.16** role restriction; **6.17** concrete error messages.

### SV-4 — Classic Smart Forms + ABAP driver (EWM) (WM-F-008)
Smart Forms (e.g. `ZSCMEWSF001/002/003`) over `/SCWM/*` tables; no CDS. **MUST have:**
- **6.1** Type = **Smart Forms**; **6.3** "Smart Form Name" instead of Adobe Form Name; **Layout Set (6.8)** is relevant.
- **6.6** describes `/SCWM/ORDIM_O` (open) → `/SCWM/ORDIM_C` (confirmed, `TOSTAT='C'`); process category `TRART` 1–7 → Putaway/Removal/Internal/GR/GI/Posting Change.
- **6.6.1 CDS = `Not Applicable`**; **6.6.3 Adobe Form Details = `N/A`**.
- Adobe field naming (`f1_who`…) maps to `/SCWM/ORDIM_O`, `MSEG`, `MAKT`.

### SV-5 — Retrofit (Brownfield) tax forms (TAX-F-008/033/074/078)
Maintaining existing ECC Thai/Myanmar WHT certificate forms. Layout already exists. **MUST have:**
- Real change logic in **Section 3 Technical Information** (currency branching MMK/USD/doc-currency; DTA tax-code→rate mapping; radio conditions on `WITH_ITEM`).
- **Section 6 Form Details largely `Not Applicable` / `No change`**; **6.1** keeps ECC form names (`ZFITAXF006/007/...`).
- **6.5.1** uses the **6-column retrofit variant** with `Section of Output File` and literal `No change` cells.
- Trigger via output groups (AP1/AP2) / standard t-codes (e.g. `S_P00_07000134`) — no custom Fiori app.
- May be a **multi-form document** (one TD covering several form objects / PND variants); list all in 6.1.

### SV-6 — SAPScript (legacy)
If Type = SAPScript: **6.8 Layout Set** and **6.11 Standard Text** become primary; **6.6.3 Adobe Form Details = `N/A`**; no CDS/RAP. (No pure-SAPScript doc in corpus — follow Smart Forms structure, swap terminology.)

---

## COMMON MISTAKES / N/A GUIDANCE
- **Do NOT delete the irrelevant universal sections** (4 Report, 5 Enhancement, 7 Workflow, 8 Conversion, 9 Interface). Stub with `<Content>`/`N/A`. Removing them violates the update guideline.
- **6.15 Output Management (BRF+)** → `Not Applicable` for every corpus form (manual trigger, no NACE). Only fill if genuine output determination exists.
- **6.10 Barcodes** → `N/A` unless a real barcode/QR field exists.
- **6.6.1 CDS** and **Section 4** → `Not Applicable`/empty for Smart Forms (SV-4) and retrofit tax (SV-5). Only RAP/Fiori (SV-1) fills them.
- **6.6.3 Adobe Form Details** → `N/A` for Smart Forms/SAPScript; fill (with boilerplate) for Adobe.
- For retrofit forms, do NOT invent new layout in Section 6 — write `No change` and put logic in Section 3.
- Keep **WRICEF Type** showing all six options with Form selected; don't collapse to just "Form".
- Use exact object-naming conventions: Adobe form `Z<module>AF<nnn>`, Adobe interface `Z<module>AI<nnn>`/`ZIF_<id>_*`, Smart Form `Z<...>SF<nnn>`, CDS interface `Z<module>R<nnn>_HEADER/_ITEM` (or `ZI_*`), consumption `Z<module>C<nnn>_*`, behavior pool `ZCL_<module>BP<nnn>`, OData service def `Z<module>UI_Z<module>C<nnn>_O4`.
- Don't leave the **Document Approval** placeholders unresolved if names are known; otherwise keep `<ACN Team Lead>` / `<PTTEP Tech Lead>`.
- Don't copy the Adobe Form Details "Invoice items table" boilerplate when there is genuinely no repeatable table — adjust the Dynamic Table value.
- Pick ONE authoring style (concise vs verbose) and keep it consistent across all sections.

## Must-have checklist (before sign-off)

- [ ] Filename follows PTTEP_SHANA_TD_<WRICEF ID>_<Description>_V<x.y>_<YYYYMMDD>.md and WRICEF ID uses the <MODULE>-F-NNN pattern
- [ ] Cover front matter present: 'Guideline to update this document', BTP/Interface Application note, Document Approval table (Prepared/Validated/Reviewed/Endorsed, with <ACN Team Lead> and <PTTEP Tech Lead> placeholders), Document Revision History, Table of Contents
- [ ] Section 1 Object Overview has all 12 fields; WRICEF Type lists all six options with Form selected; WRICEF Nature is a controlled value (New / Print Form and Driver Program / Retrofit with change); Business Process is a dotted code; Complexity and Priority set
- [ ] Section 1.1 Related Documents includes the BPE (D2.1) document and the Previous Functional Specification
- [ ] Sections 1.2 Assumptions and 1.3 Dependencies/Constraints are filled (at minimum 'Not Applicable' / 'Printer Configuration is in place')
- [ ] Section 2.1 Development Description states the generated document, the trigger, PDF output, and downstream flow
- [ ] Section 3.1 Attributes has Package filled (ZSCM_CLOUD / ZFNA / custom)
- [ ] Section 6.1 Form Information has Form Name(s) using correct naming (ZxxxAFnnn Adobe / ZxxxSFnnn Smart Forms / legacy ZFITAXFxxx) and the Type with one of SAPScript/Smart Forms/Adobe Forms selected
- [ ] Section 6.3 Form Template Design lists Adobe/Smart Form Name, Interface, Layout Tool (Adobe LiveCycle Designer / BAS), Page Format, Language Support, Output Channels
- [ ] Section 6.5.1 Output Fields maps every printed field to a DDIC table-field (simple 3-col) or uses the 6-col retrofit variant with Section of Output File and 'No change' cells
- [ ] Section 6.6 Program Logic gives validate -> fetch header -> fetch item -> print/print_preview -> render PDF via ADS -> Base64 return (or retrofit conditional rate/currency logic)
- [ ] 6.6.1 CDS Based filled for RAP/Fiori forms (interface + consumption views, standard I_* joins) OR explicitly marked Not Applicable for Smart Forms/retrofit; 6.6.3 Adobe Form Details filled for Adobe (or N/A)
- [ ] 6.15 Output Management (BRF+) set to Not Applicable when triggered manually; 6.10 Barcodes N/A unless real barcode; 6.17 Exception Handling lists the not-exist/deleted/completed error messages
- [ ] Section 10 Data Descriptions populated with the new CDS HEADER/ITEM fields (Field Name | Data Element | Domain | Description | Key) when new objects are introduced
- [ ] Section 11 Usage Details (Frequency, Volume, Triggering Event, Distribution) and Section 12.1 Unit Test table (No | Test ID | Conditions | Expected Results) with generate/invalid-key/paging/multi-SLOC cases
- [ ] Section 13 Appendix records the Transport Request pair (Workbench + Customizing, S4DK<nnnnnn>)
- [ ] All irrelevant universal sections (4 Report unless RAP-delivered, 5 Enhancement, 7 Workflow, 8 Conversion, 9 Interface) are retained as headings and stubbed with N/A/<Content> -- none deleted
- [ ] Sub-variant rules satisfied: RAP/Fiori form MUST have Section 4 RAP stack + 6.6.1 CDS + Section 10; Smart Forms MUST set CDS/Adobe Details N/A and document /SCWM/ORDIM_O->_C; retrofit tax MUST put change logic in Section 3 and mark Section 6 'No change'
- [ ] A single authoring style (concise or verbose) is applied consistently throughout
