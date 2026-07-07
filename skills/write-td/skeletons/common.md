# PTTEP SAP S/4HANA — Technical Design (Common Sections Skeleton)

> Fill every common section in every TD. Use `N/A` where a section does not apply to this WRICEF type; never delete a heading or table. Leave `\<Content\>` where content is expected but not yet authored. Dates are `DD/MM/YYYY`. The WRICEF-type body (sections 4–9) is inserted between Section 3 and Section 10.
> SAC-Report variant: renumber Data Descriptions→5, Usage Details→6, Unit Test→7, Appendix→8, and rename 3.1.2 to "Dataset / Datamart".

---

![](.media/media/image4.png)

**PTTEP SAP S/4HANA IMPLEMENTATION**

**Technical Specification Document**

**<WRICEF ID> - <Description>**

1. **Guideline to update this document**
- Do not add new sections or change the template without proper document change approval.
- Based on the type of WRICEF, update the corresponding section for specific details along with general sections common across all WRICEF.
- Mark N/A for general sections and sections specific to WRICEF where information is not relevant or not required.
- Sections common to each WRICEF type are – Section 1, 2, 3 and Section 10, 11, 12.

2. **BTP / Interface Application – WRICEFs**
*(Fill only when consolidating multiple WRICEFs under one Interface-Application document.)*

| Module | WRICEF No | Description |
|--------|-----------|-------------|
|        |           |             |

**Document Control Information**

**Document Approval**

| Action | Name | Position | Date |
|--------|------|----------|------|
| Prepared by: | <Author / SI Developer> | <Position> | DD/MM/YYYY |
| Validated by: | \<ACN Team Lead\> |  | DD/MM/YYYY |
| Reviewed by: | \<PTTEP Tech Team\> |  | DD/MM/YYYY |
| Endorsed by: | \<PTTEP Tech Lead\> |  | DD/MM/YYYY |

**Document Revision History**

| Version | Amendment / Change | Changed By | Reviewer | Date |
|---------|--------------------|------------|----------|------|
| 1.0 | Creation of document |  |  | DD/MM/YYYY |
| 1.1 |  |  |  | DD/MM/YYYY |

**NOTE:** Any subsequent revisions after the document is finalised and signed off must have the section changes listed out above.

# Table of Contents
*(auto-generated — sections 1–13)*

---

# 1 Object Overview

| WRICEF ID | <MODULE>-<LETTER>-<NNN> |
|-----------|--------------------------|
| WRICEF Title | <short object name> |
| Workstream/Module | <e.g. SCM / MNT / FNA/FIAP / PPM/PS / FNA/GR - SACR> |
| WRICEF Detail Description | *<1–4 sentence purpose; for interfaces: direction, sync/async, source→target via SAP CPI>* |
| WRICEF Type | Report / Interface / Conversion / Enhancement / Form / Workflow  *(bold the applicable one)* |
| WRICEF Nature | <New / Retrofit from ECC (Change) / SAC-Report> |
| Business Process | <BPE process name or blank> |
| Complexity | <Simple / Medium / Complex> |
| Priority | <P1 / Medium / Low> |
| SI Functional | <name or blank> |
| SI Developer | <author name> |
| Business Owner | <name or blank> |

## 1.1 Related Documents
*This section is used to list the related documents for Business Process design, Key Design Decision (KDD) and solution design that led to the need to create this development object.*

| No | Document Type | URL / Attachment / Remarks |
|----|---------------|----------------------------|
| 1 | BPE document |  |
| 2 | Previous Functional Specification doc | <PTTEP_SHANA_FD_<WRICEF>_<desc>_V<x.y>_<YYYYMMDD>.docx SharePoint link> |
| 3 |  |  |

## 1.2 Assumptions
*This section is used to list the key assumptions to take into consideration in designing the RIEFW item.*

\<Content\>   *(or N/A)*

## 1.3 Dependencies / Constraints
*This section is used to list the key dependencies and/or constraints to consider when designing the RIEFW item. Put "Not Applicable" in case section does not apply.*

\<Write your dependencies and constraints in a numbered list format\>   *(or N/A)*

| # | Type | Details |
|---|------|---------|
|   | <SOAP / OData / Entity / ABAP WRICEF> |  |

# 2 Development Description

## 2.1 Overview
*Provide an overview of high-level development objective and requirement to be fulfilled using this WRIEF.*

\<Content\>

# 3 Technical Information

## 3.1 Attributes

### 3.1.1 Package
\<Content\>   *(ABAP package Z<DOMAIN>; interfaces also CPI package PTTEP/BC_<System>; SAC = ZBW)*

### 3.1.2 Logical Database
\<Content\>   *(N/A for most; SAC variant: rename heading to "Dataset / Datamart" = BW Query name(s) e.g. ZBIFNAGRIQ022_Q007)*

### 3.1.3 Report Category (Module)
\<Content\>   *(SAC = FNA/GR - SACR)*

### 3.1.4 Security / Authorization
\<Content\>
*SAC variant only — replace with four sub-blocks:*
- **3.1.4.1 S/4HANA Security Controls** — `<Security Control considerations 1/2>`
- **3.1.4.2 FIORI Catalogue Security Controls** — `<Security Control considerations 1/2>`
- **3.1.4.3 BTP Security Control** — `<Security Control considerations 1/2>`
- **3.1.4.4 GRC Access Risk Control** — `<Security Control considerations 1/2>`

## 3.2 Transaction Volume
\<Content\>

## 3.3 Dependencies / Pre-requisites

| S/N | Dependency / Pre-requisite Details |
|-----|------------------------------------|
|     |                                    |
|     |                                    |

## 3.4 Assumptions

| S/N | Assumptions Detail |
|-----|--------------------|
|     |                    |
|     |                    |

## 3.5 Technical Flow Diagram
<img src=".media/media/image7.png" />

**Steps:**
1. <source app makes REST/JSON call to SAP APIM with OAuth2 token>
2. <APIM forwards to SAP CPI by REST>
3. <CPI transforms / message-maps to S/4 structure>
4. <request goes through SAP Cloud Connector (PTTEPRISESCC) to S/4HANA backend>
5. <S/4HANA processes>
6. <CPI maps response back to caller>

## 3.6 Terminology

| Term | Description | Abbreviation |
|------|-------------|--------------|
|      |             |              |
|      |             |              |

---
*(WRICEF-type body — Sections 4–9 — inserted here)*
---

# 10 Data Descriptions
*Describe new tables, structures, domains, data elements, and changes to the existing data dictionary objects. For existing tables and structures, all new fields are to be inserted at the end of the Data Dictionary table.*

\<Content\>

## 10.1 Existing CDS/ADMP/Tables/Structures
**Object Name:** ____

| Field Name | Data Element | Domain | Description |
|------------|--------------|--------|-------------|
|            |              |        |             |

## 10.2 New CDS/ADMP/Tables/Structures
**Object Name:** ____   **Expected Size:** Ex. 10000 records

| Field Name | Data Element | Domain | Description | Key Field(s) |
|------------|--------------|--------|-------------|--------------|
|            |              |        |             |              |

## 10.3 New Domains

| Domain Name | Description | Data Type/Length | Output Length | Lower Case | Check Table |
|-------------|-------------|------------------|---------------|------------|-------------|
|             |             |                  |               |            |             |

## 10.4 New Data Elements

| Data Element Name | Description | Domain | Parameter ID | Field Labels |
|-------------------|-------------|--------|--------------|--------------|
|                   |             |        |              |              |

## 10.5 Update Method for Tables (If needed)
*Describe the method, sequence, function modules, update processes, locking requirements (only for new tables which are updated in this conversion) - Refer Programming Standards*

| Field Name | Data Element | Domain | Description | Key Field(s) |
|------------|--------------|--------|-------------|--------------|
|            |              |        |             |              |

# 11 Usage Details

**Frequency and Timing of Run**

\<Content\>
- a monthly basis
- a quarterly basis
- a yearly basis
- Ad Hoc

**Expected Transaction Volume**
*Provide an indication of the expected number of records that will be processed.*

\<Content\>

**Triggering Event or point from WRICEF Execution**
*Provide details of any initiating process(es) / transaction(s) / program(s) related to the report.*

\<Content\>

**Processing Requirements**
*What is the processing method – batch / on demand etc.* Include: Submission / Scheduling Considerations / Run Frequency / Start Date / Start Time / Estimated Volume Per Run / Parameters & File Dependencies / Job Dependencies / Constraints / Variant Required / Field Text / Suggested Value / Description.

\<Content\>

**Distribution**
*Detail the distribution requirements and estimated number of users e.g. Procurement Managers, Email, 5 users; Senior Buyers, Report Execution, 20 users.*

\<Content\>

# 12 Technical Unit Test Specifications

## 12.1 Key Test Conditions and Considerations
*\<Provide a brief description of how the testing will be conducted to validate program accuracy.\>*

| No | Test ID | Conditions | Expected Results |
|----|---------|------------|------------------|
|    | TC-FUT_<WRICEF>_<title> |  |  |

*NOTE: Please refer to Unit Test Plan Document for the Unit Test cases and Actual result evidence.*
*UT Document: PTTEP_SHANA_UT_<WRICEF>_<desc>.xlsx*

\<Content\>

# 13 Appendix
*Include relevant information, such as communications, emails, screenshots, related to business requirement.*

\<Content\>
