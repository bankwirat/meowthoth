![](.media/image_logo.png)

**PTTEP SAP S/4HANA IMPLEMENTATION**

**Technical Specification Document**

**<WRICEF No e.g. IM-R-055 / SAC-R-106 / RBI025> - <Description>**

1. **Guideline to update this document**
- Do not add new sections or change the template without proper document change approval.
- Based on the type of WRICEF, update the corresponding section along with general sections common across all WRICEF.
- Mark N/A for sections where information is not relevant.
- Sections common to each WRICEF type are – Section 1, 2, 3; Section 5, 6, 7, 8 (SAC) / Section 10, 11, 12, 13 (classic).

2. **BTP / Interface Application – WRICEFs**

| Module | WRICEF No | Description |
|--------|-----------|-------------|
| <e.g. GR / MM> | <WRICEF No> | <Report description> |

**Document Control Information**

| Document Approval |  |  |  |  |
|---|---|---|---|---|
| **Action** | **Name** | **Position** | **Signature** | **Date** |
| Prepared by: | <author> | <e.g. SAC Consultant / Developer> | N/A | DD/MM/YYYY |
| Reviewed by: |  |  | N/A | DD/MM/YYYY |
| Endorsed by: |  |  | N/A | DD/MM/YYYY |
| Approved by: |  |  | N/A | DD/MM/YYYY |

| Document Revision History |  |  |  |  |
|---|---|---|---|---|
| **Version** | **Amendment / Change** | **Changed By** | **Reviewer** | **Date** |
| 1.0 | Creation of document | <author> |  | DD/MM/YYYY |

# 1 Object Overview

| WRICEF ID | <MODULE-R-nnn / SAC-R-nnn / RBInnn> |
|---|---|
| WRICEF Title | <report name> |
| Workstream/Module | <e.g. MM-IM / FNA/GR - SACR / MNT/SACR-PM> |
| WRICEF Detail Description | <2–5 sentences: what it produces, for whom, why standard cannot> |
| WRICEF Type | Report / Interface / Conversion / Enhancement / Form / Workflow  (select: Report) |
| WRICEF Nature | <New / Retrofit from ECC (Change) / SAC-Report> |
| Business Process | <dotted code + name, or blank for SAC> |
| Complexity | <Simple / Medium / Complex> |
| Priority | P1 |
| SI Functional | <name or blank> |
| SI Developer | <author or TBC> |
| Business Owner | <e.g. Group Reporting Accountant / PTTEP Tax Team / K.<name>> |

## 1.1 Related Documents

| No | Document Type | URL / Attachment / Remarks |
|----|---------------|----------------------------|
| 1 | <BPE/Blueprint doc  OR  SAC Report Technical Design doc> | <SharePoint link / story URL> |
| 2 | Previous Functional Specification doc | <PTTEP_SHANA_FD_… / BI_…_Requirement Specification …docx  OR  N/A (New WRICEF)> |
| 3 |  |  |

## 1.2 Assumptions
<N/A  OR  bullet list of key assumptions>

## 1.3 Dependencies / Constraints
<N/A  OR  numbered list of dependent WRICEFs / constraints. (Tax reports: optionally embed Constant Values table ## | Program Name | Field Name | Description | Values | Purpose)>

# 2 Development Description
## 2.1 Overview
<one paragraph restating purpose. Retrofit: add Current vs New Logic delta table + screenshots. SAC: "The <name> Report, currently built on Webi, will be re-built using SAC with same functionality.">

# 3 Technical Information
## 3.1 Attributes
### 3.1.1 Package
<ZFNA / ZFNA_CLOUD / ZSCM / Y_LOGISTICS  (classic)  |  ZBW  (SAC/BW)>
### 3.1.2 Logical Database  | Dataset / Datamart
<classic: N/A  |  SAC/BW: BW query name(s) e.g. ZBIFNAGRIQ022_Q007 / ZPMO_CP01_Q0001>
### 3.1.3 Report Category (Module)
<MM-IM / FNA/GR - SACR / SACR-PM / N/A>
### 3.1.4 Security / Authorization
<classic: one line. SAC: keep 3.1.4.1 S/4HANA Security Controls / 3.1.4.2 FIORI Catalogue Security Controls / 3.1.4.3 BTP Security Control / 3.1.4.4 GRC Access Risk Control. Analytics finance: Report-Level (Y-BO-RP_*) + Data-Level (Z-BW-FI_GROUP_<country>) matrices + "Use Standard authentication of SAC">
## 3.2 Transaction Volume
<N/A / <Content>>
## 3.3 Dependencies / Pre-requisites

| S.No | Dependency / Pre-requisite Details |
|------|------------------------------------|
|  | <blank for classic; BW build prereqs for analytics> |

## 3.4 Assumptions

| S.No | Assumptions Detail |
|------|--------------------|
|  |  |

## 3.5 Technical Flow Diagram
<one sentence + diagram. SAC: "The below shows flow diagram show data flow from Source system to BW/4HANA till SAC Reporting.">
![](.media/flow_diagram.emf)

## 3.6 Terminology

| Term | Description | Abbreviation |
|------|-------------|--------------|
|  |  |  |

<!-- ============================================================= -->
<!-- CHOOSE FORM A (classic/RAP) OR FORM B (SAC). DELETE THE OTHER. -->
<!-- ============================================================= -->

<!-- ====================== FORM A: CLASSIC / RAP ABAP REPORT ====================== -->
# 4 Report Details

| Program Name | Transaction Code |
|--------------|------------------|
| <Zxxxxxx> | <tcode (= program for classic; blank for RAP)> |

## 4.1 Selection-Screen

| Field Name | Technical Field Name | Data Type | Length | Type (SO/P/RB/CB/PB) | Mandatory ( Yes / No ) | Default Value |
|---|---|---|---|---|---|---|
| <e.g. Company Code> | <BUKRS> | <CHAR> | <4> | <SO> | <Yes> | <> |

*Note: SO=Select-option, P=Parameter, RB=Radio button, CB=Checkbox, PB=Pushbutton.*

## 4.2 Selection Validation

| Description | Validation |
|-------------|------------|
| <field> | <Validate from <TABLE-FIELD>> |

## 4.3 Field Mapping
### 4.3.1 Output Fields

| Field Name | Table Field | Remarks |
|------------|-------------|---------|
| <field> | <TABLE-FIELD> | <> |

## 4.4 Program Flow and Processing Logic
<numbered pseudo-logic: read selection -> validate -> SELECT/JOIN or query CDS -> compute -> build ALV/Fiori -> sort/export; name classes/BAPIs>

### 4.4.1 Architecture for RAP Based Model (If used)

| Layer | Component | Technology |
|-------|-----------|------------|
| Data Source | <Z-table / released CDS> | <HANA Table> |
| Data Model | <ZI_* interface / ZC_* consumption> | <CDS> |
| Behavior Definition | <Read-only> | <RAP BDEF> |
| Service Definition | <ZSRV_*> | <CDS service def> |
| Service Binding | <OData V4 - UI> | <Fiori Elements> |
| UI | <List Report> | <Fiori Elements> |

<!-- Classic ALV: mark this table N/A -->

### 4.4.2 CDS View Design
**Interface View** — View Name: <ZI_*>; Purpose: <>; Annotations: <@AccessControl.authorizationCheck:#CHECK, @Analytics.dataCategory:#CUBE>; Join Logic: <>
**Consumption View** — View Name: <ZC_* / *_REPORT>; Annotations: <@UI.lineItem, @UI.selectionFields | @Analytics.query:true>; Join Logic: <>
**Behaviour Definition** — <read-only / N/A>
**Service Definition & Binding** — <ZSRV_*>
**Service Binding** — Binding Type: OData V4 - UI; Preview via Fiori Elements List Report; service activated via /IWFND/MAINT_SERVICE or ADT.
<!-- Classic ALV: mark N/A -->

## 4.5 Tools Used

| Tool | Usage |
|------|-------|
| ADT (Eclipse) | Create CDS views, service def |
| Fiori Elements Template | UI auto generated |
| Gateway Client (/IWFND/GW_CLIENT) | Test OData service |

## 4.6 Report Layout (Output)
<prose / named ALV layout variants / N/A>
## 4.7 Report Header & Footer
<N/A>
## 4.8 Sort Criteria
<N/A>
## 4.9 Total Calculation
<N/A>
## 4.10 Interactive Capabilities
<drill-down / hotspot / N/A>
## 4.11 Report Paper Size
<N/A>
## 4.12 Variants & Constants
<N/A>
## 4.13 Security Details
<N/A>
## 4.14 Exception Handling
<N/A>
## 4.15 External Calls

| External Form Calls | Called Transactions | Function Group | Function Calls |
|---|---|---|---|
|  |  |  |  |

<!-- ====================== FORM B: SAC / BW ANALYTICS REPORT ====================== -->
# 4 SAC Report & Dashboard   <!-- (=5 in full WRICEF template; renumber Data/Usage/Test/Appendix to 11/12/13/14) -->

### 4.1.1 Report/Dashboard Summary

| Report/Dashboard Name | <name> |
|---|---|
| Report Type (SAC Report or Dashboard) | SAC Report |
| Module | <FNA/GR - SACR / SACR-PM> |
| Data Aging | 5 years |
| Dependency on Non-ECC Data (Source system) | All data will be derived from S/4HANA |
| PROJECT BACKGROUND | <1–2 sentences> |
| PROJECT OBJECTIVE | <paragraph> |
| PROJECT TARGET | V1.0 Go-live in October 2026 |

### 4.1.2 Conceptual Design / First Page / System Architecture
![](.media/architecture.emf)

### 4.1.3 Requirements Acquisition (Requestor)

| Name | Project Role |
|------|--------------|
| <Group Reporting Accountant / key user> | Key User |

### 4.1.4 Business Requirement (SCOPE)
#### Business Requirement

| BR ID | Business Requirement | Priority (High / Medium / Low) |
|-------|----------------------|--------------------------------|
| BR1_01 | <requirement sentence> | High |

#### Technical Requirement

| TR ID | Technical Requirement | Priority | Mapped BR ID | Limit/constraint | Responsible Person | UX/UI ID |
|---|---|---|---|---|---|---|
| TR1 | Create New CDS  (RBI: Create New DataSource) | High | BR1_01 |  |  |  |
| TR2 | Create a new Query  (RBI: Create new BW Provider) | High | BR1_01 |  |  |  |
| TR3 | Create SAC Model  (RBI: Create Composite Provider) | High | BR1_01 |  |  |  |
| TR4 | Create SAC Report  (RBI: Create BW query) | High | BR1_01 |  |  | U-M01-01 |
| <TR5/TR6 for RBI 6-step recipe: Create SAC Model / Create SAC Report> |  |  |  |  |  | U-M01-01 |

*Per-TR detail (repeat per TR):*

| Name | Source System | Details | Documents link (if any) |
|------|---------------|---------|-------------------------|
| <ZBIFNAGRIQ022 / BW query / SAC Model / SAC Story: <ID> <title>> | <S/4HANA / BW/4HANA / Flat files / SAC> | <details> |  |

#### Business Requirement Definitions
<!-- Repeat the blocks below per SAC story page for multi-page stories (Summary/Detail, Monthly/Quarterly, USD/THB, Before/Elimination/After) -->

##### Pre-defined Report Filter (non-editable)

| Dimension | Value | Reason | Remarks |
|---|---|---|---|
| <FS Items> | <All FSIs hierarchy (I* and O*)> |  |  |
| <Measures> | <Amount in Group Currency> |  |  |
| <Version> | <LUS, LTH> |  |  |
| <Posting Level Hierarchy> | <Before_Elimination / Elimination / After_Elimination> |  |  |

*These filters shall be set as not editable by users.*

##### Prompt Selection / Page Input Controls (editable)
<!-- SAC-R style -->

| Dimension | Selection Type | Available Members (Booked/All) | Labels | Default Value |
|---|---|---|---|---|
| <Fiscal period> | <Single / Multiple Selection> | <Booked Members / All Members> | <ID / ID and Description> | <current month -1> |

<!-- OR RBI/analytics style -->

| Prompt | Prompt Selection (label / BW variable) | Selection Type | Value Type | Logic/Formula | Example |
|---|---|---|---|---|---|
| P001 | <Calendar Month / 0CALMONTH / VCALMONTH_SCCM04> | <Mandatory / Optional / Mandatory with Initial> | <Single / Multiple Values / Interval> | <Show list of … / Customer Exit …> | <08.2025> |

<!-- Optional Default-values-by-variant matrix: Consolidation | Separated | Beyond E&P | Treasury -->

##### Calculations

| No. | Description | Calculation |
|---|---|---|
| 1 | <Delta QoQ> | <Selected Period – Previous Quarter> |
| 2 | <% change rule> | <If compared period =0, show % as 100%> |

##### Objects in Report Layout
*Column Name/Dimensions*

| Column Name/Dimensions | Description | Notes / Calculations / Translations |
|---|---|---|
| <dimension> | <> | <Posting level hierarchy = AFTER_ELIMINATION; Reverse sign; suppress zero; FSI From-Node->To-Node> |

*Row Name/Dimensions*

| Row Name/Dimensions | Description | Notes / Calculations / Translations |
|---|---|---|
| <Profit Center hierarchy "ZPCH_BSEG"> | <> | <> |

<!-- OR analytics field style: Field (O00n/K00n) | Field Name | Field Definition | Additional Technical Logic / Formula | Source System -->

##### Report Header & Footer
**Title:** <GR_303_Segment_PL YTD>  |  Version: [from selection]  |  Period: Jan – [from selection]

##### Available Objects (not in Report Layout)

| Field | Field Name | Field Definition | Additional Technical Logic / Formula | Source System |
|---|---|---|---|---|
| A001 | <> | <> |  | <S/4HANA / BW> |

### 4.1.5 Source of Data
<Details will be updated during UT  OR  table: Source no. | Source Name | Source of Data | Technical Details (Owned by BI Team)>

### 4.1.6 User Interface List
#### Input Data
<N/A  OR  flat-file upload templates:>

| No | Flat file | Responsible Person | Frequency | Required Format | Type of data |
|----|-----------|--------------------|-----------|-----------------|--------------|
| 1 | <N/A / F56_…> |  |  |  |  |

### 4.1.7 Impacted Reports
<(N/A) / cross-ref sibling RBI reports>
### 4.1.8 Performance Requirements
This section will have performance information of report/dashboards with optimum selection parameter.
### 4.1.9 Other Requirements
<(N/A)>

<!-- ============================ COMMON TAIL SECTIONS ============================ -->
# 10 Data Descriptions   <!-- SAC abbreviated: 5 ; SAC full: 11 -->
## 10.1 Existing & New Report Object

| Old Object Name | Old Object Type | New Object Name | New Object Type | Source System |
|---|---|---|---|---|
| <N/A> | <N/A> | <ZBIFNAGRIQ022 / BW objects> | <CDS / ADSO / Query> | <S/4HANA> |

## 10.2 New CDS/ADMP/Tables/Structures

| Field Name | Data Element | Domain | Description | Key Field(s) |
|---|---|---|---|---|
| <N/A> |  |  |  |  |

## 10.3 New Domains

| Domain Name | Description | Data Type/Length | Output Length | Lower Case | Check Table |
|---|---|---|---|---|---|
| <N/A> |  |  |  |  |  |

## 10.4 New Data Elements

| Data Element Name | Description | Domain | Parameter ID | Field Labels |
|---|---|---|---|---|
| <N/A> |  |  |  |  |

## 10.5 Update Method for Tables (If needed)
<N/A>

# 11 Usage Details   <!-- SAC: 6 / 12 -->
**Frequency and Timing of Run**
<a monthly basis / quarterly / yearly / Ad Hoc>
**Expected Transaction Volume**
<Content>
**Triggering Event or point from WRICEF Execution**
<Content>
**Processing Requirements**
<Submission / Scheduling / Run Frequency / Start Date / Start Time / Estimated Volume / Parameters / Job Dependencies / Constraints / Variant Required / Field Text / Suggested Value / Description>
**Distribution**
<e.g. Procurement Managers, Email, 5 users; Senior Buyers, Report Execution, 20 users>

# 12 Technical Unit Test Specifications   <!-- SAC: 7 / 13 -->
## 12.1 Key Test Conditions and Considerations
*Testing Considerations / Dependencies:* <Not Applicable>

| No | Test ID | Conditions | Expected Results |
|----|---------|------------|------------------|
| 1 | <01  OR  TC-FUT_<WRICEF>_<title>> | <scenario> | <expected> |
| 2 | <…_Authorization Test> | <> | <> |
| 3 | <…_Performance Test> | <> | <> |

*NOTE: Please refer to Unit Test Plan Document for the Unit Test cases and Actual result evidence.*

# 13 Appendix   <!-- SAC: 8 / 14 -->
<Content>

<!-- Non-Report WRICEF sections (Enhancement / Form / Workflow / Conversion / Interface) are kept as template boilerplate and marked (N/A). Do not delete. -->
