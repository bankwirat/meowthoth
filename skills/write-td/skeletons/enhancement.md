# PTTEP SAP S/4HANA IMPLEMENTATION
# Technical Specification Document
# <WRICEF ID e.g. IM-E-057> - <WRICEF Title>

<!-- PTTEP logo image here -->

## 1. Guideline to update this document
*Do not add or remove sections from this master template. Mark non-relevant sections as N/A. Sections common to each WRICEF type are – Section 1, 2, 3 – Section 10, 11, 12. Section 5 is the type-specific core for Enhancement.*

## 2. BTP / Interface Application – WRICEFs
| Module | WRICEF No | Description |
|---|---|---|
| <module e.g. FNA> | <WRICEF ID> | <description> |

## Document Approval
| Action | Name | Position | Date |
|---|---|---|---|
| Prepared by | <name> | SAP Developer | <dd/mm/yyyy> |
| Validated by | <name e.g. Tassawan Ph.> | <position> | <dd/mm/yyyy> |
| Reviewed by | <PTTEP Tech Team> | <position> | <dd/mm/yyyy> |
| Endorsed by | <PTTEP Tech Lead> | <position> | <dd/mm/yyyy> |

## Document Revision History
| Version | Amendment / Change | Changed By | Reviewer | Date |
|---|---|---|---|---|
| 1.0 | Creation of document | <name> | <reviewer> | <dd/mm/yyyy> |

<!-- Table of Contents covering Sections 1–13 -->

---

# 1 Object Overview
| Attribute | Value |
|---|---|
| WRICEF ID | <e.g. IM-E-057> |
| WRICEF Title | <title> |
| Workstream/Module | <e.g. MM-IM / FNA/CO / SCM/MM - PUR> |
| WRICEF Detail Description | <1–3 sentences: purpose + justification; for retrofits name the ECC program and why standard SAP is insufficient> |
| WRICEF Type | Report / Interface / Conversion / **Enhancement** / Form / Workflow  *(bold/mark Enhancement)* |
| WRICEF Nature | <New / Development / Retrofit from ECC (Change) / Retrofit with Change / Enhance Table> |
| Business Process | <dotted code + name e.g. 03.04.03.06 Transfer Posting TH/MM> |
| Complexity | <Simple / Medium / Complex> |
| Priority | <P1 / High> |
| SI Functional | <name> |
| SI Developer | <name or z<name>@pttep.com> |
| Business Owner | <PTT Exploration and Production PCL. / team name> |

## 1.1 Related Documents
| No | Document Type | URL / Attachment / Remarks |
|---|---|---|
| 1 | BPE document | <SharePoint link to [SHANA]_D2.1_Blueprint_<code>_..._VF_<date>.pdf> |
| 2 | Previous Functional Specification doc | <PTTEP_SHANA_FD_<WRICEF ID>_<desc>_V#_<date>.docx link> |
| 3 | <Relevant/other doc or Not Applicable> | <link> |

## 1.2 Assumptions
- <assumption 1 — e.g. master data must pre-exist; data uploaded once per period and fully replaced on re-run>
- <assumption 2>
<!-- or: Not Applicable -->

## 1.3 Dependencies / Constraints
- **Master Data Dependencies:** <list>
- **Data Dependencies:** <upstream data stored in table Z...>
- **Program Configuration Dependencies:** <config/mapping tables to maintain>
- **Related WRICEFs:** <this enhancement depends on WRICEF <ID> ...>
<!-- Optional constant/config table (FIAA pattern): -->
| Program Name | Field Name | Description | Values | Purpose |
|---|---|---|---|---|
| <prog> | <field> | <desc> | <e.g. STATS=RECA> | <purpose> |

---

# 2 Development Description
## 2.1 Overview
- **<Feature/Option name>:** <what it does>
- **<Feature/Option name>:** <what it does>
<!-- For ECC retrofit: state ECC program migrated and key behaviour changes -->

---

# 3 Technical Information
## 3.1 Attributes
| Attribute | Value |
|---|---|
| 3.1.1 Package | <e.g. ZFNA_CLOUD / Y_LOGISTICS / ZSCM> |
| 3.1.2 Logical Database | <N/A> |
| 3.1.3 Report Category (Module) | <Module: ... / Submodule: ... or N/A> |
| 3.1.4 Security / Authorization | <N/A or auth objects/roles> |

## 3.2 Transaction Volume
<N/A>

## 3.3 Dependencies / Pre-requisites
| S/N | Dependency / Pre-requisite Details |
|---|---|
| 1 | Master Data Dependencies : <...> |
| 2 | Data Dependencies : <... stored in table Z...> |
| 3 | Program Configuration Dependencies : <...> |

## 3.4 Assumptions
| S/N | Assumptions Detail |
|---|---|
| 1 | <assumption> |
| 2 | <assumption> |

## 3.5 Technical Flow Diagram
<!-- Embedded flowchart image(s), labeled sub-flows, or numbered narrative; else N/A -->
<img src="sample-td-md/.media/media/imageN.png" />

## 3.6 Terminology
| Term | Description | Abbreviation |
|---|---|---|
| <term> | <description> | <abbr> |
<!-- or empty / Not Applicable -->

---

# 4 Report Details  <!-- FILL if RAP/Fiori app or report-program enhancement; else "Not Applicable" -->
## 4.1 Selection Screen  <!-- report-program enhancements -->
| Field Name | Technical Field Name | Data Type | Length | Type (SO/P/RB/CB/PB) | Mandatory (Yes/No) | Default Value |
|---|---|---|---|---|---|---|
| <label> | <tech name> | <type> | <len> | <SO> | <Yes/No> | <default> |

## 4.3 Output Fields
| Field Name | Table Field | Remarks |
|---|---|---|
| <field> | <table-field> | <remarks> |

## 4.4 Program Flow
### 4.4.1 RAP Architecture  <!-- RAP apps only -->
| Layer | Component | Technology |
|---|---|---|
| Data Model | <ZI_*/ZC_* views> | Core Data Services (CDS) |
| Service | <ZSRV_*/Z*UI_*> | OData V4 |
| UI | <List Report / Object Page> | Fiori Elements (No UI5 coding) |
| Behaviour | <Z*I* / impl class Z*BP_*> | RAP |

### 4.4.2 CDS View Design  <!-- RAP apps only -->
| Artefact | Object Name | Notes |
|---|---|---|
| Interface View | <ZI_* / Z<area>I###> | <source> |
| Consumption View | <ZC_* / Z<area>C###> | |
| Behaviour Definition (Impl Class) | <Z*I### (ZBP_* / Z*BP_*)> | |
| Service Definition | <ZSRV_* / Z*UI_*> | |
| Service Binding | <Z*UI_*_O4> | OData V4 - UI, List Report |

## 4.5 Tools Used
| Tool | Usage |
|---|---|
| ADT (Eclipse) | <usage> |
| Custom Fields and Logic (GUI) | <usage> |
| Fiori Elements Template | <usage> |
| Gateway Client (/IWFND/GW_CLIENT) | <usage> |

## 4.6 Report Layout
<N/A or screenshot/description>

---

# 5 Enhancement Details
| Attribute | Value |
|---|---|
| Enhancement Name | <single name OR numbered list of Z<area>UI_<entity>_O4 apps each with one-line purpose> |
| Enhancement Type | <Program Logic Enhancement / BADI / Custom include - user-exit / CDS / Custom Program / N/A> |
| Project Name | <program name / For customer functions / SHANA> |
| Method / Sub Routine / Function Module | <e.g. BAPI_GOODSMVT_CREATE; INCLUDE LFACIF2J; IF_EX_..~POST; USEREXIT_...> |
| Enhancement Implementation Name | <e.g. ZMNTPM_SEARCHHELP / Enhancement of logic in program ZMMIMXE026 (Options 5-8)> |
| Execution Timing | <e.g. Execute on user action / before commit/save / During Save / N/A> |

## 5.1 Extension Description
<Narrative: which objects created/modified; driving class+method; custom tables logged. For classic ABAP: Check (test-run) vs Save (post) pattern + rollback + persistence table. For ECC retrofit: bulleted "what changed" list. Or N/A if covered in 5.6>

## 5.2 SAP Standard Object Enhancement
<List standard objects/transactions/programs/CDS enhanced + upgrade-safe technique. Or N/A>

## 5.3 Custom Object(s) or Process to be Created or Extended
- <Custom tables: Z...>
- <CDS: interface ZI_..., consumption ZC_...>
- <Classes + methods: ZCL_<area>_<purpose> (methods ...)>
- <Behaviour definition / service def / binding (_O4)>
<!-- or N/A if enumerated in Section 5 header -->

### 5.3.1 Custom Field Design  <!-- fill only if a custom field is added; else Not Applicable -->
| Field Name | Field description | Type | Source | Usage | Created Using |
|---|---|---|---|---|---|
| <ZZ1_..._<suffix>> | <description> | <type/length> | <source> | <usage> | App: Custom Fields and Logic / Business Context: <real context> / UI Section: <where displayed> |

## 5.4 Screen Layout
<N/A or screenshot + one-line field description>

## 5.5 Field Mapping
### 5.5.1 Output Fields
| Field Name | Table Field | Remarks |
|---|---|---|
| <field> | <TABLE-FIELD> | <remarks> |
<!-- or empty / N/A -->

## 5.6 Program Flow / Pseudo Code
<!-- MANDATORY, richest section. Choose style by sub-variant: -->
<!-- RAP: per-app H4 + READ/MODIFY ENTITIES, IN LOCAL MODE, CREATE BY _data AUTO FILL CID, %control=mk-on, CL_ABAP_PARALLEL wrapper -->
<!-- Classic ABAP: Option-by-Option / numbered steps 1 Init, 2 Read & Validate, 3 ALV/Check, 4 Post (BAPI_GOODSMVT_CREATE + Mvt types + COMMIT/ROLLBACK), 5 Result update + persist Z table; status M/S/C/E -->
<!-- User-Exit/BAdI: PERFORM logic + Message Class+Number + exact error text + Type E blocking -->
1. <step>
2. <step>
   - <sub-step>

## 5.7 Required Transaction Code
<standard tcode / custom program; N/A for Fiori RAP apps>

## 5.8 Security Details
<roles / authorization objects; or N/A>

## 5.9 Exception Handling Rules
<error conditions, blocking (Type E) behaviour, exact error-message text, rollback rules>

## 5.10 Attributes
| Attribute | Value |
|---|---|
| Called Transactions | <tcodes / FIORI APP / NA> |
| Function Group | <NA> |
| Function Calls | <NA> |

---

# 6 Form Details — Not Applicable
<N/A — leave stock template/sample tables in place>

# 7 Workflow Details — Not Applicable
<N/A>

# 8 Conversion Details — Not Applicable
<N/A>

# 9 Interface Details — Not Applicable
<N/A — leave stock interface sample in place>

---

# 10 Data Descriptions
## 10.1 Existing Objects
**Object Name:** <e.g. CI_QALS / EBAN / ZSCMIMT004_TH>
| Field Name | Data Element | Domain | Description |
|---|---|---|---|
| <field> | <DE> | <domain> | <desc> |

## 10.2 New Objects
**Object Name:** <Z...>  **Expected Size:** <Ex. 10000 records>
| Field Name | Data Element | Domain | Description | Key Field(s) |
|---|---|---|---|---|
| CLIENT | MANDT | CLNT | Client | X |
| <ZE_...> | <ZE_.../std DE> | <ZD_.../std domain> | <desc> | <X or blank> |

## 10.3 New Domains
| Domain Name | Description | Data Type/Length | Output Length | Lower Case | Check Table |
|---|---|---|---|---|---|
| <ZD_...> | <desc> | <type/len> | <out len> | <Yes/No> | <table> |

## 10.4 New Data Elements
| Data Element Name | Description | Domain | Parameter ID | Field Labels |
|---|---|---|---|---|
| <ZE_...> | <desc> | <ZD_...> | <PID> | <labels> |

## 10.5 Update Method for Tables
<update method or N/A>

---

# 11 Usage Details
**Frequency and Timing of Run:** <monthly / quarterly / yearly / Ad Hoc / On Demand>
**Expected Transaction Volume:** <e.g. ~5,000 line items / N/A>
**Triggering Event or point from WRICEF Execution:** <event / N/A>
**Processing Requirements:** <batch / on-demand; Submission / Scheduling / Run Frequency / Start Date / Start Time / Estimated Volume / Parameters / Job Dependencies / Constraints / Variant>
**Distribution:** <role, channel, user count>

---

# 12 Technical Unit Test Specifications
## 12.1 Key Test Conditions and Considerations
| No | Test ID | Conditions | Expected Results |
|---|---|---|---|
| 1 | <WRICEF-ID>-001 | <[Positive] condition; i. ... ii. ...> | <expected result> |
| 2 | <WRICEF-ID>-002 | <[Negative] condition> | <expected result incl. exact error text> |

*NOTE: Please refer to Unit Test Plan Document for the Unit Test cases and Actual result evidence.*

---

# 13 Appendix
<!-- TR details / evidence; or Not Applicable -->
TR: <S4DK###### <user> SHANA_<WRICEF ID>_<description>>
TR Workbench: <S4DK######>  TR CDS: <S4DK######>  TR Customizing: <S4DK######>
