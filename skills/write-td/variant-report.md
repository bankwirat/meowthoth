# /write-td — Report Authoring Module (PTTEP SAP S/4HANA Technical Design)

This module instructs you to author a fully compliant **Report** WRICEF Technical Design (TD). The PTTEP master template is ONE file covering all six WRICEF types (Report / Interface / Conversion / Enhancement / Form / Workflow); for a Report you fill Section 4 (Report Details) **or** its SAC equivalent, keep the common Sections 1, 2, 3 and 5/6/7/8 (data/usage/test/appendix), and mark every non-Report section (Enhancement / Form / Workflow / Conversion / Interface) `N/A` while leaving its boilerplate intact (per the Guideline: "Do not add new sections or change the template without proper document change approval").

> **FIRST DECISION — pick the sub-variant before writing anything.** It determines whether Section 4 is the classic ABAP block or the SAC block, and how the whole document is numbered. See the **Sub-variants** section below.

---

## Front matter (MANDATORY — every Report TD)

Before the Table of Contents, reproduce verbatim:

1. **Cover** — PTTEP logo image; the three title lines `PTTEP SAP S/4HANA IMPLEMENTATION` / `Technical Specification Document` / `<WRICEF No> - <Description>`.
2. **Guideline to update this document** — the numbered boilerplate block (do not change template w/o approval; mark N/A; common sections 1,2,3 and 5,6,7,8 — note the SAC template restruck `~~10,11,12~~ 5,6,7,8`).
3. **BTP / Interface Application – WRICEFs** consolidation note + a `Module | WRICEF No | Description` table. For a single Report this is one row (e.g. `GR | SAC-R-106 | Financial Statements -PL`); for classic reports the module code (`MM | IM-R-055 | RIMX029 - Consolidate Freezone Inventory Report`).
4. **Document Control Information** — two tables, MANDATORY:
   - *Document Approval*: `Action | Name | Position | Signature | Date`, rows Prepared by / Reviewed by / Endorsed by / Approved by. Only **Prepared by** is filled (author name + role e.g. `SAC Consultant` / `Developer`); Signature = `N/A`; Date `DD/MM/YYYY`.
   - *Document Revision History*: `Version | Amendment / Change | Changed By | Reviewer | Date`, first row `1.0 | Creation of document | <author> | | DD/MM/YYYY`.

**File name convention:** `PTTEP_SHANA_TD_<WRICEF-ID>_<Description>_V<x.y>_<YYYYMMDD>.docx` (matching FD uses `_FD_`). Versions: `V0.1` draft, `V1.0` baseline.

---

## 1 Object Overview — MANDATORY (always)
Two-column attribute table. Fields (all rows present even if blank):
`WRICEF ID | WRICEF Title | Workstream/Module | WRICEF Detail Description | WRICEF Type | WRICEF Nature | Business Process | Complexity | Priority | SI Functional | SI Developer | Business Owner`.

- **WRICEF ID** — `<MODULE>-R-<nnn>` for classic/RAP (e.g. `FIGL-R-001`, `IM-R-055`, `TAX-R-005`, `JVA-R-029`); `RBInnn` for the BI/analytics series (e.g. `RBI025`, `RBI497`). NOTE the SAC-R docs frequently write the doubled `SACR-R-1nn` *inside* this table even when the cover/file says `SAC-R-1nn` — reproduce that quirk if matching that batch.
- **WRICEF Detail Description** — 2–5 sentences: what the report produces, for whom, and (for custom reports) why the SAP standard cannot do it.
- **WRICEF Type** — keep all six listed (`Report / Interface / Conversion / Enhancement / Form / Workflow`); `Report` is the intended one.
- **WRICEF Nature** — `New`, `Retrofit from ECC (Change)`, `Retrofit with change` (classic); literally `SAC-Report` for SAC/analytics.
- **Business Process** — dotted code + name (`01.01.07.02 Indirect Tax`, `03.04.03.11 Freezone Temporary Exit`); often blank for SAC.
- **Complexity** `Simple|Medium|Complex`; **Priority** `P1`.
- **SI Developer** — author (or `TBC`); **Business Owner** — e.g. `Group Reporting Accountant`, `PTTEP Tax Team`, key-user names `K.<name>`.

*Example:* `IM-R-055 | RIMX029 - Consolidate Freezone Inventory Report | MM-IM | … | Report | Retrofit from ECC (Change) | 03.04.03.11 Freezone Temporary Exit/Return | Medium | P1`.

## 1.1 Related Documents — MANDATORY
`No | Document Type | URL / Attachment / Remarks`. Classic: Row1 = BPE / Business Blueprint doc (`[SHANA]_D2.1_Blueprint_…pdf`), Row2 = Previous Functional Specification (FD) doc or `N/A (New WRICEF)`. SAC/analytics: Row1 = `SAC Report Technical Design doc` (this doc / SAC Story URL), Row2 = `Previous Functional Specification doc` / `BI_<RBI…>_Requirement Specification …docx`.

## 1.2 Assumptions — MANDATORY (usually `N/A`)
Free text or bullets; default `N/A`/`NA`. Keep the italic helper sentence.

## 1.3 Dependencies / Constraints — MANDATORY (usually `N/A`)
`N/A`/`Not Applicable`, OR numbered list of dependent WRICEFs (`IM-E-082 is the enhancement part required …`). Tax reports may embed a Constant Values table here: `## | Program Name | Field Name | Description | Values | Purpose`.

## 2 Development Description / 2.1 Overview — MANDATORY
One short paragraph restating purpose/value. Retrofit-from-ECC reports add a **Current Logic vs New Logic** delta table (`Field | Current Logic in ECC | New Logic in S/4 HANA`) and before/after screenshots. SAC/analytics standard line: *"The <name> Report, which is currently built on Webi, needs to be re-built using SAC with same functionality as on Webi."*

## 3 Technical Information / 3.1 Attributes — MANDATORY
- **3.1.1 Package** — ABAP package. Classic: `ZFNA`/`ZFNA_CLOUD` (Finance), `ZSCM`, `Y_LOGISTICS`. SAC/BW: always `ZBW`.
- **3.1.2** — In the generic template this is **Logical Database** (classic ABAP, almost always `N/A`). In the SAC/analytics template it is **renamed `Dataset / Datamart`** = the BW query technical name(s) (`ZBIFNAGRIQ022_Q007`, `ZPMO_CP01_Q0001`, `ZFJV_M58_Q0001`). Use whichever matches your sub-variant.
- **3.1.3 Report Category (Module)** — module code (`MM-IM`, `FNA/GR - SACR`, `SACR-PM`) or `N/A`.
- **3.1.4 Security / Authorization** — classic: one line (`No new authorization objects are required.` / role name). SAC carries the four fixed placeholder sub-blocks `3.1.4.1 S/4HANA Security Controls`, `3.1.4.2 FIORI Catalogue Security Controls`, `3.1.4.3 BTP Security Control`, `3.1.4.4 GRC Access Risk Control` each with `<Security Control considerations 1/2>` (left unfilled in the corpus). Analytics finance reports may escalate to Report-Level (`Y-BO-RP_*` roles) + Data-Level (`Z-BW-FI_GROUP_<country>`) matrices and `Use Standard authentication of SAC`.

## 3.2 Transaction Volume — usually `<Content>`/`N/A`.
## 3.3 Dependencies / Pre-requisites — table `S.No | Dependency / Pre-requisite Details`. Empty for classic; for analytics fill BW build prereqs (`A new ADSO to be added in composite provider to load data from S/4HANA system.`).
## 3.4 Assumptions — table `S.No | Assumptions Detail` (usually blank; distinct from 1.2).
## 3.5 Technical Flow Diagram — MANDATORY (usually). One sentence + embedded diagram (`.emf`/`.png`). SAC standard caption: *"The below shows flow diagram show data flow from Source system to BW/4HANA till SAC Reporting."* (drop `BW/4HANA` for a live-CDS SAC report). Classic may give a numbered narrative naming source tables/BAPIs.
## 3.6 Terminology — table `Term | Description | Abbreviation` (usually blank; fill for verbose reports, e.g. `Material Group / MATKL`, `GL Account / SAKNR`).

---

## Section 4 — THE REPORT BODY (the sub-variant decides which form)

### FORM A — Classic ABAP / RAP report: "4 Report Details" (canonical numbering 4.x; Data=10, Usage=11, Test=12, Appendix=13)

**4 Report Details** — table `Program Name | Transaction Code`. Classic: tcode = program name (`ZMMIMXR016 / ZMMIMXR016`). RAP/Fiori: program name = consumption-service/app, tcode blank.

**4.1 Selection-Screen** — MANDATORY (unless pure retrofit). 7-col table:
`Field Name | Technical Field Name | Data Type | Length | Type (SO/P/RB/CB/PB) | Mandatory ( Yes / No ) | Default Value`. ALWAYS append the legend: `SO=Select-option, P=Parameter, RB=Radio button, CB=Checkbox, PB=Pushbutton`. Example rows: `Company Code | BUKRS | CHAR | 4 | SO | Yes |`, `Tax Code | BSET-MWSKZ | CHAR | 2 | SO | No | I1 (get from constant value)`, `LC1/LC2/LC3 | abap_bool | 1 | RB`. Retrofit-only-logic reports: `Not applicable as there are no changes`.

**4.2 Selection Validation** — table `Description | Validation` (table lookups: `Company Code / Validate from T001-BUKRS`, `G/L Account / Validate from SKB1-SAKNR passing company code`). `N/A` if none.

**4.3 Field Mapping → 4.3.1 Output Fields** — 3-col `Field Name | Table Field | Remarks` (`Material Group | T023_MATKL |`). Analytical/CDS reports may use a richer matrix (`Dimension | Source | Logic | Description`) or a bulleted CDS element list (`WHTRate : i_withholdingtaxitem-withholdingtaxpercent`).

**4.4 Program Flow and Processing Logic** — numbered pseudo-logic: read selection → validate → SELECT/JOIN source tables or query CDS → compute/derive → build ALV/Fiori output → sort/export. Name exact classes/BAPIs where known (`/SCWM/CL_MON_STOCK GET_PHYSICAL_STOCK`, `BAPI_GOODSMVT_CREATE`).

**4.4.1 Architecture for RAP Based Model (If used)** — table `Layer | Component | Technology`, 6 rows: Data Source, Data Model, Behavior Definition, Service Definition, Service Binding, UI. Behaviour normally **read-only**. Classic ALV → `N/A`. Example: `Data Source = Custom Z-table (HANA Table); Data Model = ZI_GL_MGGL_MAP / ZC_GL_MGGL_REP; Behavior = Read-only RAP; Service Definition = ZSRV_GL_MGGL_REP; UI = Fiori Elements List Report`.

**4.4.2 CDS View Design** — sub-headings each with `View Name | Purpose | Annotations | Join Logic`: Interface View (`ZI_*` / `ZFNAJVI018`, `@AccessControl.authorizationCheck:#CHECK`, `@Analytics.dataCategory:#CUBE`), Consumption View (`ZC_*` / `*_REPORT`, `@UI.lineItem`, `@Analytics.query:true` for analytical CDS), Behaviour Definition, Service Definition & Binding (`ZSRV_*`), Service Binding (`Binding Type: OData V4 - UI; Preview via Fiori Elements List Report; service activated in /IWFND/MAINT_SERVICE or ADT`). Classic ALV → `N/A`.

**4.5 Tools Used** — table `Tool | Usage` (`ADT (Eclipse) | Create CDS views, service def`, `Fiori Elements Template | UI auto generated`, `Gateway Client (/IWFND/GW_CLIENT) | Test OData service`). `N/A` for plain SE38 ALV.

**4.6 Report Layout (Output)** — prose / named ALV layout variants (`Gross/Net P&L DMF Report LC1/LC2`), or `N/A` for retrofits.
**4.7 Report Header & Footer**, **4.8 Sort Criteria**, **4.9 Total Calculation**, **4.10 Interactive Capabilities** (drill-down/hotspot), **4.11 Report Paper Size**, **4.12 Variants & Constants**, **4.13 Security Details**, **4.14 Exception Handling** — single-line sections; fill where relevant, else `N/A`/`<Content>`. These trailing 4.7–4.15 are the most consistently empty in classic docs.
**4.15 External Calls** — table `External Form Calls | Called Transactions | Function Group | Function Calls` (usually blank).

### FORM B — SAC / BW Analytics report: "4 SAC Report & Dashboard" (REPLACES classic Section 4 entirely)

There is **no Program Name, no Transaction Code, no Selection-Screen field table, no RAP/CDS layer table**. The whole "selection screen / field mapping / program flow / RAP" content is expressed as SAC prompts, filters, dimensions/measures and BW queries. Two numbering editions exist (pick one and be consistent):
- **Abbreviated SAC template:** `4 SAC Report & Dashboard`, then Data Descriptions=**5**, Usage=**6**, Test=**7**, Appendix=**8**.
- **Full WRICEF template:** the SAC block is `5 SAC Report & Dashboard` (Section 4 Report Details is left as empty boilerplate), Data=11, Usage=12, Test=13, Appendix=14.

Sub-tree (always present):

**4.1.1 Report/Dashboard Summary** — two-col table: `Report/Dashboard Name | Report Type (SAC Report or Dashboard)=SAC Report | Module (FNA/GR - SACR …) | Data Aging=5 years | Dependency on Non-ECC Data=All data will be derived from S/4HANA | PROJECT BACKGROUND | PROJECT OBJECTIVE | PROJECT TARGET=V1.0 Go-live in October 2026`.

**4.1.2 Conceptual Design / First Page / System Architecture** — embedded architecture image.

**4.1.3 Requirements Acquisition (Requestor)** — `Name | Project Role` (typically `Group Reporting Accountant | Key User`).

**4.1.4 Business Requirement (SCOPE)** — the largest block:
- (a) **Business Requirement** table `BR ID | Business Requirement | Priority (High/Medium/Low)` (`BR1_01 | … | High`).
- (b) **Technical Requirement** matrix `TR ID | Technical Requirement | Priority | Mapped BR ID | Limit/constraint | Responsible Person | UX/UI ID`. Fixed recipe — SAC-R live-CDS reports: **TR1 Create New CDS → TR2 Create a new Query → TR3 Create SAC Model → TR4 Create SAC Report** (UX/UI ID `U-M01-01` on the SAC-report step). BW-backed analytics (RBI) use the 6-step recipe: **TR1 Create New DataSource → TR2 Create a new BW Provider → TR3 Create/Adjust Composite Provider → TR4 Create/Adjust BW query → TR5 Create SAC Model → TR6 Create SAC Report**.
- (c) **Per-TR detail** mini-tables `Name | Source System | Details | Documents link (if any)` naming the CDS (`ZBIFNAGRIQ022`/`ZBIFNAGRI007`), the Query (`ZBIFNAGRIQ022_Q013`), `Create SAC Model in relevant folder`, and `Create SAC Story: <ID> <title>`.
- (d) **Business Requirement Definitions** — the authored report design body. Recurring sub-blocks (reproduce per SAC story page for multi-page stories):
  - **Pre-defined Report Filter** (= classic Selection-Screen, non-editable): `Dimension | Value | Reason | Remarks` — `FS Items: All FSIs hierarchy (I* and O*)`, `Measures: Amount in Group Currency`, `Version: LUS, LTH`, `Consolidation Group: G1001`, `Posting Level Hierarchy: Before_Elimination`, `Period Mode: MTD, QTD, YTD`. Add the standard phrase *"These filters shall be set as not editable by users."*
  - **Page Input Controls / Prompt Selection** (= editable selection-screen fields): SAC-R style `Dimension | Selection Type (Single/Multiple Selection) | Available Members (Booked Members/All Members) | Labels (ID / ID and Description) | Default Value`; OR RBI/analytics style `Prompt | Prompt Selection (label + BW variable e.g. 0CALMONTH / VCALMONTH_SCCM04) | Selection Type (Mandatory/Optional/Mandatory with Initial) | Value Type (Single/Multiple Values/Interval) | Logic/Formula | Example`. Add a **Default-values-by-variant** matrix where applicable (`Consolidation / Separated / Beyond E&P / Treasury`).
  - **Calculations** (= 4.9 Total Calculation) — `No. | Description | Calculation` accounting/variance formulas: `∆ QoQ = Selected Period – Previous Quarter`, `% ∆YoY = ∆YoY / Current Quarter, Previous Year`, `If compared period amount =0, showing % changes as 100%`, reverse-sign reclassification of Gain/Loss on FX & financial instruments by accounting sign, `Reconciliation amount = Total Net Income – (aggregate of segments)`.
  - **Objects in Report Layout** (= 4.3 Field Mapping + 4.6 Layout) — per page, split into **Column Name/Dimensions** and **Row Name/Dimensions** tables, each `<dimension> | Description | Notes / Calculations / Translations`; OR analytics style `Field (O00n char / K00n key figure) | Field Name | Field Definition | Additional Technical Logic / Formula | Source System`. The Notes column carries load-bearing logic: `Profit Center hierarchy "ZPCH_BSEG"`, `Posting level hierarchy = AFTER_ELIMINATION`, `Reverse sign`, `suppress zero`, FSI From-Node→To-Node remaps (`I2.131 Gain/loss on foreign exchange -> I2.24 Loss on foreign exchange`), `RB: contra for cost method`, `RC: impairment RPT`.
  - **Report Header & Footer** (= 4.7) — `Title: GR_303_Segment_PL YTD`, `Version: [from selection]`, `Period: Jan – [from selection]`.
  - **Available Objects (not in Report Layout)** — drag-and-drop list `A00n | Field Name | Field Definition | … | Source System` + note *"These field will be at the available in the edit mode for user to drag and drop to display on report."*

**4.1.5 Source of Data** — placeholder `Details will be updated during UT` (V1.0 titles it `Source of Data (Screenshot during UT)`); data-mart docs fill `Source no. | Source Name | Source of Data | Technical Details (Owned by BI Team)` with T-codes (`S1 | FAGLL03 | G/L Account Line-Item Display |`). Note `Source Data: ACDOCU`, `Asset Master Mapping: Flat file` where relevant.

**4.1.6 User Interface List** — `Input Data` / flat-file upload templates (`No | Flat file | Responsible Person | Frequency | Required Format | Type of data`; `Flat File name | Template Excel file | File Type | Action by (User/BW team)`). `N/A` for pure CDS rebuilds.

**4.1.7 Impacted Reports** — `(N/A)` or cross-reference sibling RBI reports.
**4.1.8 Performance Requirements** — boilerplate *"This section will have performance information of report/dashboards with optimum selection parameter."*
**4.1.9 Other Requirements** (and **Security Requirements** in full template) — `(N/A)`.

---

## Data Descriptions — MANDATORY (canonical 10; SAC abbreviated=5; SAC full=11)
- **10.1 / 5.1 Existing & New Report Object** — for SAC the only filled table: `Old Object Name | Old Object Type | New Object Name | New Object Type | Source System`. Maps the consuming object as New (`N/A | N/A | ZBIFNAGRIQ022 | CDS | S/4HANA`); analytics maps old→new BW objects (`ZPMO_C52 Cube -> Copy Object ADSO`, `…_Q0002 Query -> New Query`).
- **10.2 New CDS/ADMP/Tables/Structures** `Field Name | Data Element | Domain | Description | Key Field(s) | Expected Size`; **10.3 New Domains** `Domain Name | Description | Data Type/Length | Output Length | Lower Case | Check Table`; **10.4 New Data Elements** `Data Element Name | Description | Domain | Parameter ID | Field Labels`; **10.5 Update Method for Tables**. For reports these are almost always `N/A` (reports create no DDIC objects).

## Usage Details — MANDATORY (canonical 11; SAC 6/12)
Bold headers: **Frequency and Timing of Run** (`a monthly basis` / bullets monthly/quarterly/yearly/Ad Hoc); **Expected Transaction Volume** (`<Content>`); **Triggering Event or point from WRICEF Execution** (`<Content>`); **Processing Requirements** (italic checklist — Submission / Scheduling / Run Frequency / Start Date / Start Time / Estimated Volume / Parameters / Job Dependencies / Constraints / Variant Required / Field Text / Suggested Value / Description); **Distribution** (`Procurement Managers, Email, 5 users; Senior Buyers, Report Execution, 20 users`).

## Technical Unit Test Specifications — MANDATORY (canonical 12; SAC 7/13)
`12.1 / 7.1 Key Test Conditions and Considerations` with a Testing Considerations/Dependencies note (often `<Not Applicable>`) and a test table `No | Test ID | Conditions | Expected Results`. Test ID convention: classic sequential `01, 02, …`; SAC `TC-FUT_<WRICEF ID>_<title>`. Conditions = concrete scenarios (open report w/ default selection; switch variant/hierarchy E&P↔E&P TAS1; drill to FSI level; linked analysis; post RB/RC reclass; unassigned profit center → Not assigned; reverse-sign/suppress-zero; summary-tally-detail). Add `Authorization Test` and `Performance Test` rows. Standard note: *"Please refer to Unit Test Plan Document for the Unit Test cases and Actual result evidence."*

## Appendix — usually `<Content>` (canonical 13; SAC 8/14).

---

## Sub-variants (choose ONE; it drives Section 4 form and numbering)

### 1. Classic ABAP report (SE38/ALV grid) — *e.g. IM-R-055, IM-R-056, TAX-R-022*
- Uses **Form A**. Program + tcode (tcode = program name). MUST have 4.1 Selection-Screen (7-col + SO/P/RB/CB/PB legend), 4.2 Validation, 4.3.1 Output Fields, 4.4 numbered program flow.
- 4.4.1/4.4.2 (RAP/CDS) = `N/A`. 4.5 Tools Used minimal. Data Descriptions usually `N/A`.
- Retrofit-from-ECC flavour: 2.1 carries Current vs New Logic delta table + screenshots; selection screen / output may be `Not applicable as there are no changes`.

### 2. RAP / Fiori Elements List Report — *e.g. FIGL-R-001 (ZGL_MGGL_REP)*
- Uses **Form A**. **If it is a Fiori (RAP) report it MUST have:** 4.4.1 Architecture table (Data Source / Data Model / **Behavior Definition (read-only)** / Service Definition / Service Binding / UI) AND 4.4.2 CDS View Design naming the **interface view `ZI_*`**, **consumption view `ZC_*` with `@UI` annotations**, **service definition `ZSRV_*`**, and **Service Binding = OData V4 - UI (Fiori Elements List Report)**. Program Name = consumption service / app; Transaction Code blank. 4.5 Tools Used MUST list ADT + Fiori Elements Template + Gateway Client. Security 3.1.4 = Fiori catalog/business-role restriction.
- Analytical-CDS variant (Query Browser, e.g. JVA-R-029): consumption CDS has `@Analytics.query:true`, `@ObjectModel.usageType`; 4.3 becomes a Dimension/Source/Logic/Description matrix.

### 3. SAC / Analytics report on BW or live CDS — *SAC-R-1nn, RBInnn*
- Uses **Form B** ("4 SAC Report & Dashboard"). **NO program, NO tcode, NO selection-screen field table, NO RAP layer table.** `3.1.2` is `Dataset / Datamart` = the BW query name. Package `ZBW`.
- **If SAC, it MUST have:** Report/Dashboard Summary (Report Type=SAC Report, Data Aging=5 years, "All data will be derived from S/4HANA"), the TR build-recipe matrix (4-step CDS recipe or 6-step BW recipe with `U-M01-01`), Pre-defined Report Filter, Prompt Selection, Calculations, and Column/Row dimension tables with the Notes/Calculations/Translations logic column. Multi-page stories repeat filter + column/row tables per page (Summary/Detail, Monthly/Quarterly, USD/THB, Before/Elimination/After).
- Flat-file-fed flavour (e.g. RBI046): MUST document File Type codes (`F56/F57/F58/F59`) and the flat-file upload templates in 4.1.6. Data-mart flavour (RBI547/599): no fixed layout; rich Source of Data T-code table.
- Pick numbering edition (abbreviated 4/5/6/7/8 OR full with SAC as Section 5 and Data/Usage/Test/Appendix as 11/12/13/14) and keep it consistent across the whole doc and its TOC.

---

## Common mistakes / N/A guidance
- **Wrong Section 4 form.** A SAC report must NOT carry a Selection-Screen field table, Program Name, Transaction Code, or 4.4.1/4.4.2 RAP tables — that whole block is replaced by the SAC sub-tree. A classic/RAP report must NOT use the SAC sub-tree.
- **Keep, don't delete, unused WRICEF sections.** Enhancement / Form / Workflow / Conversion / Interface sections stay as boilerplate marked `(N/A)`; deleting them violates the Guideline.
- **3.1.2 mismatch.** Classic = `Logical Database` (usually `N/A`). SAC/BW = `Dataset / Datamart` (the BW query name). Do not leave it as "Logical Database" for a SAC report.
- **Selection-screen legend missing.** Classic 4.1 MUST end with the `SO/P/RB/CB/PB` legend line.
- **RAP without CDS/service.** A Fiori List Report with empty 4.4.1/4.4.2 is non-compliant — it must name the interface view, consumption view, service definition and OData V4 binding.
- **N/A vs `<Content>`.** Use `N/A`/`Not Applicable` when the section genuinely doesn't apply; leave `<Content>` only for sections the template ships as placeholders that PTTEP fills during build/UT (Transaction Volume, parts of Usage Details, Appendix, SAC Source of Data = "Details will be updated during UT").
- **Data Descriptions over-filled.** Reports normally create no DDIC objects → 10.2–10.5 = `N/A`; only 10.1/5.1 (existing/new report object) is filled.
- **Front matter / Document Control omitted.** The cover, Guideline block, BTP consolidation table, Document Approval and Revision History are mandatory and must precede the TOC/Object Overview.
- **Inconsistent SAC numbering.** Don't mix abbreviated (5/6/7/8) and full (11/12/13/14) numbering within one document.

## Must-have checklist (before sign-off)

- [ ] Front matter present: PTTEP cover (logo + 3 title lines), numbered Guideline block, BTP/Interface Application consolidation table (Module|WRICEF No|Description), Document Approval table (Prepared by filled, Signature N/A) and Document Revision History (row 1.0 Creation of document)
- [ ] Section 1 Object Overview as a two-column table with all 12 rows; WRICEF Type lists all six types with Report intended; correct WRICEF ID format (MODULE-R-nnn / SAC-R-nnn / RBInnn); Priority P1; Complexity set
- [ ] 1.1 Related Documents table with BPE/SAC-TD doc row and Previous Functional Specification (FD) row (or N/A (New WRICEF))
- [ ] 2.1 Overview paragraph stating report purpose; retrofit reports include Current-vs-New-Logic delta table
- [ ] 3.1 Attributes filled: 3.1.1 Package (ZFNA*/ZSCM classic, ZBW for SAC/BW); 3.1.2 = Logical Database (classic, usually N/A) OR Dataset/Datamart = BW query name (SAC/BW); 3.1.3 Report Category; 3.1.4 Security (classic line OR the four SAC sub-blocks OR Report/Data-Level role matrices)
- [ ] 3.5 Technical Flow Diagram present (sentence + embedded diagram)
- [ ] Correct Section 4 FORM chosen for the sub-variant: classic/RAP use '4 Report Details' (4.1-4.15); SAC/analytics use '4 SAC Report & Dashboard' with NO program/tcode/selection-screen/RAP tables
- [ ] Classic report: 4.1 Selection-Screen 7-column table WITH the SO/P/RB/CB/PB legend, 4.2 Selection Validation, 4.3.1 Output Fields, 4.4 numbered Program Flow
- [ ] RAP/Fiori report: 4.4.1 Architecture table (Data Source/Data Model/Behavior=read-only/Service Definition/Service Binding/UI) AND 4.4.2 naming interface view ZI_*, consumption view ZC_* with @UI annotations, service definition ZSRV_*, and OData V4 - UI binding; 4.5 Tools Used lists ADT + Fiori Elements + Gateway Client
- [ ] SAC report: Report/Dashboard Summary (Report Type=SAC Report, Data Aging=5 years, All data derived from S/4HANA, PROJECT TARGET go-live), TR build-recipe matrix (4-step CDS recipe or 6-step BW recipe, UX/UI ID U-M01-01), Pre-defined Report Filter (non-editable), Prompt Selection, Calculations, and Column/Row dimension tables with Notes/Calculations/Translations logic; multi-page stories repeat filter+layout per page
- [ ] Data Descriptions section present with only 10.1/5.1 Existing & New Report Object filled and 10.2-10.5 marked N/A (reports create no DDIC objects)
- [ ] Usage Details section with Frequency and Timing of Run set (e.g. a monthly basis)
- [ ] Technical Unit Test Specifications with Key Test Conditions table (No|Test ID|Conditions|Expected Results); Test IDs sequential (classic) or TC-FUT_<WRICEF>_<title> (SAC); includes Authorization & Performance test rows; standard Unit Test Plan note
- [ ] All non-Report WRICEF sections (Enhancement/Form/Workflow/Conversion/Interface) retained as boilerplate and marked N/A, not deleted
- [ ] Consistent section numbering throughout doc and TOC (classic 4/10/11/12/13; SAC abbreviated 4/5/6/7/8 OR SAC full 5/11/12/13/14 — not mixed)
- [ ] Correct file-name convention PTTEP_SHANA_TD_<WRICEF-ID>_<Description>_V<x.y>_<YYYYMMDD>
