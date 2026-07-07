![](./backbone/skills/meowskills-docx/output/.media/media/image40.png)

**PTTEP SAP S/4HANA IMPLEMENTATION**

**Technical Specification Document**

**PUR-R-044 - New Fiori PR Report**

1.  **Guideline to update this document**

- Do not add new sections or change the template without proper document change approval.

- Based on the type of WRICEF, update the corresponding section for specific details along with general sections common across all WRICEF

- Mark N/A for general sections and sections specific to WRICEF where information is not relevant or not required.

- Sections common to each WRICEF type are –

  - Section 1, 2, 3

  - Section 10, 11, 12

2.  **BTP / Interface Application – WRICEFs**

If this technical design is related to specific Interfacing Application – Consolidate all WRICEFs under a single document.

- Update the Title \<WRICEF No\>-Description in cover page with Interface Application Name.  
  Example –

  - Interface Application – GEP

  - BTP – Shipment Tracking

  - BTP – Billing Advice

- List down all WRICEFs that will be consolidated in same document for Interface Application.

| Module | WRICEF No | Description         |
|--------|-----------|---------------------|
| MM-PUR | PUR-R-044 | New Fiori PR Report |
|        |           |                     |
|        |           |                     |
|        |           |                     |
|        |           |                     |
|        |           |                     |

**  **

**Document Control Information**

<table>
<colgroup>
<col style="width: 16%" />
<col style="width: 30%" />
<col style="width: 24%" />
<col style="width: 12%" />
<col style="width: 16%" />
</colgroup>
<thead>
<tr>
<th colspan="5">Document Approval</th>
</tr>
</thead>
<tbody>
<tr>
<td><strong>Action</strong></td>
<td><strong>Name</strong></td>
<td><strong>Position</strong></td>
<td><strong>Signature</strong></td>
<td><strong>Date</strong></td>
</tr>
<tr>
<td>Prepared by:</td>
<td>Wirat Phapisarn</td>
<td>ABAPer</td>
<td>N/A</td>
<td>30/06/2026</td>
</tr>
<tr>
<td>Reviewed by:</td>
<td></td>
<td></td>
<td>N/A</td>
<td>DD/MM/YYYY</td>
</tr>
<tr>
<td>Endorsed by:</td>
<td></td>
<td></td>
<td>N/A</td>
<td>DD/MM/YYYY</td>
</tr>
<tr>
<td>Approved by:</td>
<td></td>
<td></td>
<td>N/A</td>
<td>DD/MM/YYYY</td>
</tr>
</tbody>
</table>

**NOTE:** Add new rows if more than 1 reviewer/endorser/approver as required. If soft copy, insert attachment as proof of review/endorsement/approval.

<table>
<colgroup>
<col style="width: 10%" />
<col style="width: 39%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
</colgroup>
<thead>
<tr>
<th colspan="5">Document Revision History</th>
</tr>
</thead>
<tbody>
<tr>
<td><strong>Version</strong></td>
<td><strong>Amendment / Change</strong></td>
<td><strong>Changed By</strong></td>
<td><strong>Reviewer</strong></td>
<td><strong>Date</strong></td>
</tr>
<tr>
<td>1.0</td>
<td>Creation of document</td>
<td>Wirat P.</td>
<td></td>
<td>30/06/2026</td>
</tr>
<tr>
<td>1.1</td>
<td></td>
<td></td>
<td></td>
<td>DD/MM/YYYY</td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
</tbody>
</table>

**NOTE:** Any subsequent revisions after the document is finalised and signed off must have the section changes listed out above

**  **

# Table of Contents

[1 Object Overview [8](#object-overview)](#object-overview)

[1.1 Related Documents [9](#related-documents)](#related-documents)

[1.2 Assumptions [9](#assumptions)](#assumptions)

[1.3 Dependencies / Constraints [9](#dependencies-constraints)](#dependencies-constraints)

[2 Development Description [10](#development-description)](#development-description)

[2.1 Overview [10](#overview)](#overview)

[3 Technical Information [11](#technical-information)](#technical-information)

[3.1 Attributes [11](#attributes)](#attributes)

[3.1.1 Package [11](#package)](#package)

[3.1.2 Logical Database [11](#logical-database)](#logical-database)

[3.1.3 Report Category (Module) [11](#report-category-module)](#report-category-module)

[3.1.4 Security / Authorization [11](#security-authorization)](#security-authorization)

[3.2 Transaction Volume [11](#transaction-volume)](#transaction-volume)

[3.3 Dependencies / Pre-requisites [11](#dependencies-pre-requisites)](#dependencies-pre-requisites)

[3.4 Assumptions [11](#assumptions-1)](#assumptions-1)

[3.5 Technical Flow Diagram [11](#technical-flow-diagram)](#technical-flow-diagram)

[3.6 Terminology [11](#terminology)](#terminology)

[4 Report Details [13](#report-details)](#report-details)

[4.1 Selection-Screen [13](#selection-screen)](#selection-screen)

[4.2 Selection Validation [13](#selection-validation)](#selection-validation)

[4.3 Field Mapping [13](#field-mapping)](#field-mapping)

[4.3.1 Output Fields [13](#output-fields)](#output-fields)

[4.4 Program Flow and Processing Logic [13](#program-flow-and-processing-logic)](#program-flow-and-processing-logic)

[4.4.1 Architecture for RAP Based Model (If used) [13](#architecture-for-rap-based-model-if-used)](#architecture-for-rap-based-model-if-used)

[4.4.2 CDS View Design [14](#cds-view-design)](#cds-view-design)

[4.5 Tools Used [14](#tools-used)](#tools-used)

[4.6 Report Layout (Output) [14](#report-layout-output)](#report-layout-output)

[4.7 Report Header & Footer [15](#report-header-footer)](#report-header-footer)

[4.8 Sort Criteria [15](#sort-criteria)](#sort-criteria)

[4.9 Total Calculation [15](#total-calculation)](#total-calculation)

[4.10 Interactive Capabilities [15](#interactive-capabilities)](#interactive-capabilities)

[4.11 Report Paper Size [15](#report-paper-size)](#report-paper-size)

[4.12 Variants & Constants [15](#variants-constants)](#variants-constants)

[4.13 Security Details [15](#security-details)](#security-details)

[4.14 Exception Handling [15](#exception-handling)](#exception-handling)

[4.15 External Calls [15](#external-calls)](#external-calls)

[5 Enhancement Details [16](#enhancement-details)](#enhancement-details)

[5.1 Extension Description [16](#extension-description)](#extension-description)

[5.2 SAP Standard Object Enhancement [16](#sap-standard-object-enhancement)](#sap-standard-object-enhancement)

[5.3 Custom Object(s) or Process to be Created or Extended [16](#custom-objects-or-process-to-be-created-or-extended)](#custom-objects-or-process-to-be-created-or-extended)

[5.3.1 Custom Field Design [16](#custom-field-design)](#custom-field-design)

[5.4 Screen Layout [16](#screen-layout)](#screen-layout)

[5.5 Field Mapping [16](#field-mapping-1)](#field-mapping-1)

[5.5.1 Output Fields [16](#output-fields-1)](#output-fields-1)

[5.6 Program Flow / Pseudo Code [16](#program-flow-pseudo-code)](#program-flow-pseudo-code)

[5.7 Required Transaction Code [17](#required-transaction-code)](#required-transaction-code)

[5.8 Security Details [17](#security-details-1)](#security-details-1)

[5.9 Exception Handling Rules [17](#exception-handling-rules)](#exception-handling-rules)

[5.10 Attributes [17](#attributes-1)](#attributes-1)

[6 Form Details [18](#form-details)](#form-details)

[6.1 Form Information [18](#form-information)](#form-information)

[6.2 Form Architecture Overview [18](#form-architecture-overview)](#form-architecture-overview)

[6.3 Form Template Design [18](#form-template-design)](#form-template-design)

[6.4 Form Attributes [18](#form-attributes)](#form-attributes)

[6.5 Field Mapping [18](#field-mapping-2)](#field-mapping-2)

[6.5.1 Output Fields [18](#output-fields-2)](#output-fields-2)

[6.6 Program Logic [18](#program-logic)](#program-logic)

[6.6.1 Data Source (CDS Based) [18](#data-source-cds-based)](#data-source-cds-based)

[6.6.2 Data Source (API Call) [19](#data-source-api-call)](#data-source-api-call)

[6.6.3 Adobe Form Details [19](#adobe-form-details)](#adobe-form-details)

[6.7 Form Output [19](#form-output)](#form-output)

[6.8 Layout Set [19](#layout-set)](#layout-set)

[6.9 Logos [19](#logos)](#logos)

[6.10 Barcodes [19](#barcodes)](#barcodes)

[6.11 Standard Text [19](#standard-text)](#standard-text)

[6.12 Output Format [20](#output-format)](#output-format)

[6.13 Execution Mode Details [20](#execution-mode-details)](#execution-mode-details)

[6.14 Miscellaneous Requirements [20](#miscellaneous-requirements)](#miscellaneous-requirements)

[6.15 Output Management Setup (BRF+) [20](#output-management-setup-brf)](#output-management-setup-brf)

[6.16 Security Requirements [20](#security-requirements)](#security-requirements)

[6.17 Exception Handling Rules [20](#exception-handling-rules-1)](#exception-handling-rules-1)

[7 Workflow Details [21](#workflow-details)](#workflow-details)

[7.1 Workflow Description [21](#workflow-description)](#workflow-description)

[7.2 Detailed Workflow Information [21](#detailed-workflow-information)](#detailed-workflow-information)

[7.3 Triggering Event [21](#triggering-event)](#triggering-event)

[7.4 Workflow Diagram [21](#workflow-diagram)](#workflow-diagram)

[7.5 Workflow Step Description [22](#workflow-step-description)](#workflow-step-description)

[7.6 STEP Logic [22](#step-logic)](#step-logic)

[7.7 Business Objects [22](#business-objects)](#business-objects)

[7.8 Workflow Process Template [23](#workflow-process-template)](#workflow-process-template)

[7.8.1 Workflow Custom Template [23](#workflow-custom-template)](#workflow-custom-template)

[7.8.2 Workflow Triggers and start Conditions [23](#workflow-triggers-and-start-conditions)](#workflow-triggers-and-start-conditions)

[7.8.3 Workflow Terminating Conditions [23](#workflow-terminating-conditions)](#workflow-terminating-conditions)

[7.8.4 Workflow Approver Determination [23](#workflow-approver-determination)](#workflow-approver-determination)

[7.8.5 Workflow Tasks [23](#workflow-tasks)](#workflow-tasks)

[7.8.6 Workflow Routing determination [23](#workflow-routing-determination)](#workflow-routing-determination)

[7.8.7 Workflow e-mail (notification) [23](#workflow-e-mail-notification)](#workflow-e-mail-notification)

[7.8.8 Email (notification) delivery process design [23](#email-notification-delivery-process-design)](#email-notification-delivery-process-design)

[7.8.9 Email (notification) text template [23](#email-notification-text-template)](#email-notification-text-template)

[7.8.10 Deadline monitoring / Escalation [24](#deadline-monitoring-escalation)](#deadline-monitoring-escalation)

[7.9 Workflow Roles & Authorisation Check [24](#workflow-roles-authorisation-check)](#workflow-roles-authorisation-check)

[7.10 Customer Enhancements/ User-Exits/ Extensions (if Any) [24](#customer-enhancements-user-exits-extensions-if-any)](#customer-enhancements-user-exits-extensions-if-any)

[7.11 Other Considerations [24](#other-considerations)](#other-considerations)

[7.12 Exception Handling [24](#exception-handling-1)](#exception-handling-1)

[8 Conversion Details [25](#conversion-details)](#conversion-details)

[8.1 File Information [25](#file-information)](#file-information)

[8.2 File Structure [25](#file-structure)](#file-structure)

[8.3 Source / Target System [25](#source-target-system)](#source-target-system)

[8.4 Data Mapping [25](#data-mapping)](#data-mapping)

[8.5 Selection Screen [25](#selection-screen-1)](#selection-screen-1)

[8.6 Program Flow Logic [25](#program-flow-logic)](#program-flow-logic)

[8.7 Exception Handling [26](#exception-handling-2)](#exception-handling-2)

[9 Interface Details [27](#interface-details)](#interface-details)

[9.1 Interface Overview [27](#interface-overview)](#interface-overview)

[9.2 Technical Components [27](#technical-components)](#technical-components)

[9.3 Systems Involved [27](#systems-involved)](#systems-involved)

[9.4 Attributes [27](#attributes-2)](#attributes-2)

[9.5 Interface Steps [28](#interface-steps)](#interface-steps)

[9.6 Scheduling Requirements [28](#scheduling-requirements)](#scheduling-requirements)

[9.7 Selection Screen [28](#selection-screen-2)](#selection-screen-2)

[9.8 Pre-edit Process [28](#pre-edit-process)](#pre-edit-process)

[9.9 Update Process [28](#update-process)](#update-process)

[9.10 Program Flow and Pseudo Code [28](#program-flow-and-pseudo-code)](#program-flow-and-pseudo-code)

[9.11 Security Details [29](#security-details-2)](#security-details-2)

[9.12 Exception Handling Rules [29](#exception-handling-rules-2)](#exception-handling-rules-2)

[9.13 Partner Profile [29](#partner-profile)](#partner-profile)

[9.14 Mapping Document [29](#mapping-document)](#mapping-document)

[10 Data Descriptions [30](#data-descriptions)](#data-descriptions)

[10.1 Existing CDS/ADMP/Tables/Structures [30](#existing-cdsadmptablesstructures)](#existing-cdsadmptablesstructures)

[10.2 New CDS/ADMP/Tables/Structures [30](#new-cdsadmptablesstructures)](#new-cdsadmptablesstructures)

[10.3 New Domains [30](#new-domains)](#new-domains)

[10.4 New Data Elements [30](#new-data-elements)](#new-data-elements)

[10.5 Update Method for Tables (If needed) [30](#update-method-for-tables-if-needed)](#update-method-for-tables-if-needed)

[11 Usage Details [31](#usage-details)](#usage-details)

[12 Technical Unit Test Specifications [32](#technical-unit-test-specifications)](#technical-unit-test-specifications)

[12.1 Key Test Conditions and Considerations [32](#key-test-conditions-and-considerations)](#key-test-conditions-and-considerations)

[13 Appendix [32](#appendix)](#appendix)

# Object Overview

| WRICEF ID | PUR-R-044 |
|----|----|
| WRICEF Title | New Fiori PR Report |
| Workstream/Module | SCM / MM-PUR |
| WRICEF Detail Description | *Read-only Fiori Elements List Report over an OData V4 RAP service (CDS stack ZSCMPUR044 -\> ZSCMPUC044) that lets Procurement Officers and PR Creators track and export Purchase Requisition (PR) data, including the five PR long texts, for their authorized plants. Provides online display and Export to Excel. Replaces the legacy ECC report ZMMPURR011 (PR Report with Long Text).* |
| WRICEF Type | Report (selected). Also lists: Interface, Conversion, Enhancement, Form, Workflow. |
| WRICEF Nature | New |
| Business Process | 03.03.01.02 Update and Approve Purchase Requisition |
| Complexity | Complex |
| Priority | P1 |
| SI Functional | TBC |
| SI Developer | Wirat Phapisarn (ABAPer) |
| Business Owner | Procurement (Procurement Officer / PR Creator) |

## Related Documents

*This section is used to list the related documents for Business Process design, Key Design Decision (KDD) and solution design that led to the need to create this development object.*

| No | Document Type | URL / Attachment / Remarks |
|----|----|----|
| 1 | BPE document | BPE 03.03.01 Manage Purchase Requisition |
| 2 | Previous Functional Specification doc | FD PTTEP_SHANA_FD_PUR-R-044_New Fiori PR Report_V1.1; legacy FS 1050_ZMMPURR011 (PR Report with Long Text) V2.1 (ECC transaction ZMMPURR011) |
| 3 |  |  |

## Assumptions

*This section is used to list the key assumptions to take into consideration in designing the RIEFW item.*

1\. EBAN is extended with the ZZ1\_\* custom fields (delivered by PUR-E-041 / PUR-E-196; full list in Section 3.3) before this report runs.

2\. PFCG roles for authorization object M_BANF_WRK (field WERKS, activity 03) and the entitlement table ZMMPURT011 (USER_AUTH\_\* / IT_AUTH\_\* entries) are maintained so Plant-based row security and BA/IT-Support layout control resolve correctly.

## Dependencies / Constraints

*This section is used to list the key dependencies and/or constraints to consider when designing the RIEFW item. Put “Not Applicable” in case section does not apply.*

1\. PUR-E-041 and PUR-E-196 provide the EBAN ZZ1\_\* custom-field extensions consumed by this report; deploy first.

2\. Three new custom tables must exist and be populated: ZSCMPUT001 (PR Block Log), ZSCMPUT002 (CPF status), ZSCMPUT003 (PR-CPF link).

3\. Read access to the standard PR/PO tables, text/config tables and released CDS views listed in Section 3.3, plus standard FMs READ_TEXT and CONVERT_TO_FOREIGN_CURRENCY.

4\. Execution is restricted by Plant (authorization object M_BANF_WRK), segregating data by country. Only BA and IT Support roles may create or maintain the global locked default layout.

# Development Description

## Overview

*Provide an overview of high-level development objective and requirement to be fulfilled using this WRIEF.*

The purpose of this development is to provide Procurement Officers and PR Creators (Requesters) with a single Fiori application to monitor, track and export Purchase Requisition data, including the associated PR long texts, for the plants they are authorized to. It supports procurement analysis and day-to-day operational decision-making.

This application is the S/4HANA successor to the legacy ECC custom report ZMMPURR011 ("PR Report with Long Text"), re-implemented with the same business functionality. It provides filtering with mandatory Purchasing Group and Open Quantity, calculated commercial values, full PR long-text retrieval and Export to Excel in one place.

Access is restricted by Plant. Only Business Analyst and IT Support users may change the locked default report layout.

# Technical Information

## Attributes 

### Package

ZSCM (Supply Chain custom package); RAP / CDS + Fiori Elements, cloud-ready.

| Object Name | Object Type | Description |
|----|----|----|
| ZSCMPUI044 | CDS interface / basic view | Basic view over I_PurchaseRequisitionItemAPI01 (EBAN) left-joined to ZSCMPUI044_APND; renames API fields, derives IsOpenQuantity, TotalValue, PRItemKey. authorizationCheck \#NOT_REQUIRED. |
| ZSCMPUR044 | CDS root view (enrichment) | Root view over ZSCMPUI044 with ~20 LEFT OUTER joins; computes DB-level derived columns (TotalValueUSD, PRFinalApprovedDate, BlockedUnblockedDate, all …Display key:text and date strings). authorizationCheck \#CHECK. |
| ZSCMPUC044 | CDS root projection view | Fiori-facing projection on ZSCMPUR044; adds 15 long-text VIRTUAL elements (calculatedBy ZCL_SCMPU_PR_REPORT). authorizationCheck \#CHECK, allowExtensions true. |
| ZSCMPUC044 (.ddlx) | Metadata extension | UI annotations: selection fields, line items, field groups / facets, value-help bindings, presentation variant. |
| ZSCMPUR044 / ZSCMPUC044 (.bdef) | Behavior definitions | Read-only RAP behavior; unmanaged base in ZCL_SCMPU_PRREPORT; only static function CheckPublicVariantAuth exposed. No CRUD / draft. |
| ZSCMPUR044, ZSCMPUC044, ZSCMPUC044_PLANT_VH (.dcls) | Access control (DCL) | Row-level plant authorization via M_BANF_WRK (WERKS, ACTVT 03). |
| ZSCMPUUI_R044 (.srvd) / ZSCMPUUI_R044_O4 | Service definition / binding | Exposes ZSCMPUC044 and ZSCMPUC044_AUTH_SVPB; OData V4 (UI) binding, published. |
| ZCL_SCMPU_PR_REPORT | ABAP class (if_sadl_exit_calc_element_read) | Computes 15 long-text virtual elements via READ_TEXT (EBAN/EBANH/MATERIAL, IDs B01/B05/B06/BEST, language E). |
| ZCL_SCMPU_PR_AUTH_SVPB | ABAP class (AMDP) | get_auth table function over ZMMPURT011 ⨝ AGR_USERS → IsAuthorized / IsLayoutAdmin (transaction / layout entitlement). |
| ZCL_SCMPU_WRAPPER_READTEXT | ABAP class (utility) | READ_TEXT wrapper; read_split returns full text plus 128-char part1 / part2. |
| ZCL_SCMPU_WRAPPER_AGR_USERS | ABAP class (utility) | OpenSQL has_role / has_role_like lookups over AGR_USERS. |
| ZCL_SCMPU_PRREPORT | RAP behavior pool | Unmanaged implementation class for CheckPublicVariantAuth (zscmpur044.bdef). |
| ZSCMPUT001 / ZSCMPUT002 / ZSCMPUT003 | Custom transparent tables | PR block log, CPF status, PR↔CPF link (see Section 10). |
| ZSCMPUC044\_\*\_VH (17 views) | Value-help CDS views | F4 helps for PR, Material, Plant, Material Group, Requisitioner Dept, Approval Status, Outline Agreement, Processing Status, Account Assignment, Item Category, Document Type, Ext. Proc. Ref. Doc/Item, PR+Item, etc. |

### Logical Database

N/A. RAP / CDS-based (Fiori Elements List Report over OData V4); no classic logical database.

### Report Category (Module)

MM-PUR – Purchasing (SCM). Fiori Elements List Report / Object Page; successor to legacy ECC report ZMMPURR011.

### Security / Authorization

Row-level Plant security via DCL (M_BANF_WRK, WERKS, ACTVT 03) and transaction / layout entitlement via the SVPB check (ZMMPURT011 ⨝ AGR_USERS). No new authorization objects. Full details in Section 4.

## Transaction Volume

N/A; report runs ad hoc / on demand (online, interactive). The 15 long-text virtual elements are resolved per row via READ_TEXT (up to five reads per row), so list reads scale with result-set size — covered in volume / performance testing.

## Dependencies / Pre-requisites

| S/N | Dependency / Pre-requisite Details |
|----|----|
| 1 | EBAN must be extended with the custom ZZ1\_\* fields (ZZ1_DEPT_PRI, ZZ1_BUYER_PRI, ZZ1_CPF_STATUS_PRI, ZZ1_REFPRICE, ZZ1_ITEM_IND1_PRI, ZZ1_SELECTED_GLITEM_PRI, ZZ1_COSTCENTER_PRI, ZZ1_EGP_PRI, ZZPLANPROJNO, ZGEPEVENTNO), delivered by PUR-E-041 & PUR-E-196. |
| 2 | Custom tables must exist and be populated: ZSCMPUT001 (PR block log — ZBLOCK / ZUNBLOCK / ZSEQ), ZSCMPUT002 (CPF status — ZCPF_STATUS), ZSCMPUT003 (PR↔CPF link — ZCPF_NUMBER / ZPR_NO). ZMMPURT011 must be maintained with USER_AUTH\_\* / IT_AUTH\_\* rows mapped to the relevant PFCG roles for the SVPB check. |
| 3 | Standard sources accessible: EBAN, EBKN, EKKO/EKPO, CDHDR/CDPOS, HRP1000, USER_ADDR (I_User), BUT000 (I_BusinessPartner), AGR_USERS, config/text tables T023T, T024, T161, DD07T, SKAT, TCURX, and released CDS/APIs (I_PurchaseRequisitionItemAPI01, I_PurReqnAcctAssgmtAPI01, I_PurchaseContractAPI01, I_PurchaseOrder\*API01, I_PurchasingGroup, I_ProductGroup_2, I_GLAccountText, etc.). |
| 4 | CDS stack (ZSCMPUI044 → ZSCMPUR044 → ZSCMPUC044 + metadata extension + all ZSCMPUC044\_\*\_VH), OData V4 binding ZSCMPUUI_R044_O4, and Fiori app (ZSCMPUR044) catalog/tile activated and assigned to Requester/PR Creator and Procurement Officer roles. PR/item long texts maintained in language E (READ_TEXT hardcoded to E). |

## Assumptions

| S/N | Assumptions Detail |
|----|----|
| 1 | EBAN is extended with the ZZ1\_\* fields (PUR-E-041 & 196) before this report runs; the report reads, not creates, those fields. |
| 2 | The service is read-only. RAP behavior exposes no CRUD / draft verbs — the declared CheckPublicVariantAuth function has an empty implementation and is not used — so no DB updates occur. |
| 3 | All five long texts (Item Text, Material Description, Procurement Reason, Note to Approver, Procurement Reject Reason) are maintained in language E; READ_TEXT retrieves language E only. On screen each is split into 128-char columns (…1 / …2); on Export to Excel the full text concatenates into a single Text-format cell. |
| 4 | Row-level security is Plant-only (M_BANF_WRK, WERKS, ACTVT 03); purchasing organization and department are display / filter fields only. |
| 5 | Purchasing Group and Open Quantity (default YES) are mandatory filters; Approval Status defaults to 05 (Release Completed), Deletion / Closed default to not = X. Bulk "PR + Item" and Excel-upload inputs remain subject to the Open Quantity filter, with an info message reporting excluded counts. |
| 6 | Date list columns sort on the raw dats value (or, where the dd.mm.yyyy …Display string is visible, day-first text) — an accepted constraint. |

## Technical Flow Diagram

*Describe step by step how this process should flow. May include flowcharts, pictures, or narrative*

**Main workflow**

<img src="./backbone/skills/meowskills-docx/output/.media/media/image28.png" style="width:3.93701in;height:6.96261in" />

1\. User opens the "Monitor Purchase Requisition Items" List Report from the Launchpad and enters the smart-filter-bar selection. Purchasing Group and Open Quantity (default YES) are mandatory; Approval Status defaults to 05, Deletion/Closed to not = X. Bulk search via the "PR no + Item" field or "Upload from Excel" widget. Missing mandatory fields raise "Fill in all required entry fields".

2\. Go issues an OData V4 query against binding ZSCMPUUI_R044_O4. The SVPB entitlement view ZSCMPUC044_AUTH_SVPB (ZCL_SCMPU_PR_AUTH_SVPB=\>get_auth over ZMMPURT011 ⨝ AGR_USERS) is evaluated first; if IsAuthorized is empty, the user is blocked with message S#077 "You are not authorized to use transaction".

3\. The query reads consumption projection ZSCMPUC044 over root view ZSCMPUR044. DCL applies the row-level plant filter (M_BANF_WRK, WERKS, ACTVT 03) so only authorized plants return.

4\. ZSCMPUR044 resolves basic view ZSCMPUI044 (over I_PurchaseRequisitionItemAPI01 / EBAN, ZZ1\_\* extensions, ZSCMPUI044_APND) and performs ~20 LEFT OUTER joins to vendor, purchasing-group, material-group, document-type, G/L, department, account-assignment, last-PO, change-document and custom-table sources. DB-level derivations computed here: TotalValueUSD (USD conversion on requisition date), PRFinalApprovedDate (change-doc analysis when Approval Status = 05), BlockedUnblockedDate (ZSCMPUT001), CPF columns (ZSCMPUT003 → ZSCMPUT002), and the …Display key:text and dd.mm.yyyy date strings.

5\. The 15 long-text virtual elements (Item Text, Material Description, Procurement Reason, Note to Approver, Procurement Reject Reason — each full plus 128-char part1 / part2) are computed per row by ZCL_SCMPU_PR_REPORT via ZCL_SCMPU_WRAPPER_READTEXT (READ_TEXT, language E; objects EBAN/EBANH/MATERIAL, IDs B01/B05/B06/BEST).

6\. The result set renders as the ALV-style List Report (35 default columns; No.36–No.94 reachable via Adapt Columns / seven object-page facets). No match shows "No entries found that match selection criteria"; bulk input shows an excluded-count info message ("& of &. Some PR items were excluded because they do not meet the Open Quantity filter").

7\. User can sort, filter, change the (lockable) layout, navigate via PR Number (display PR) and Contract (ME33K) links, and Export to Excel (split long-text columns concatenated into a single Text-format cell). Only BA and IT Support (SVPB IsLayoutAdmin) may amend the locked standard layout.

**Sub-flow A — Selection and mandatory validation**

<img src="./backbone/skills/meowskills-docx/output/.media/media/image22.png" style="width:4.72441in;height:5.02882in" />

**Sub-flow B — Authorization (SVPB app-access entitlement)**

<img src="./backbone/skills/meowskills-docx/output/.media/media/image27.png" style="width:5.90551in;height:1.273in" />

**Sub-flow C — RAP data retrieval stack**

<img src="./backbone/skills/meowskills-docx/output/.media/media/image24.png" style="width:5.90551in;height:3.42731in" />

**Sub-flow D — Result and user actions**

<img src="./backbone/skills/meowskills-docx/output/.media/media/image25.png" style="width:5.90551in;height:2.15431in" />

## Terminology

| Term | Description | Abbreviation |
|----|----|----|
| Single Variant / Public-variant authorization check (custom) | ZMMPURT011 ⨝ AGR_USERS entitlement returning IsAuthorized / IsLayoutAdmin. | SVPB |
| Customer Project Funding number / status | PR-linked funding reference held in custom tables ZSCMPUT002 / ZSCMPUT003. | CPF |
| Electronic Government Procurement indicator | PR flag ZZ1_EGP_PRI surfaced as a hidden output column. | e-GP |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |

# Report Details

| Program Name | N/A - Fiori Elements List Report / Object Page, app ZSCMPUR044 (OData V4 binding ZSCMPUUI_R044_O4); successor to ECC ZMMPURR011. |
|----|----|
| Transaction Code | N/A - Fiori Launchpad tile PR Report (replaces GUI transaction ZMMPURR011). |

## Selection-Screen

*Provide details on the selection screen for the Report*

*The selection screen is the Fiori Elements smart filter bar generated from ZSCMPUC044 (@UI.selectionField); on-bar filters first, the rest via Adapt Filters.*

<table>
<colgroup>
<col style="width: 16%" />
<col style="width: 15%" />
<col style="width: 10%" />
<col style="width: 8%" />
<col style="width: 18%" />
<col style="width: 13%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Field Name</th>
<th>Technical Field Name</th>
<th>Data Type</th>
<th>Length</th>
<th>Type (SO/P/RB/CB/PB)</th>
<th><p>Mandatory</p>
<p>( Yes / No )</p></th>
<th>Default Value</th>
</tr>
</thead>
<tbody>
<tr>
<td>Purchase Requisition</td>
<td>EBAN-BANFN</td>
<td>CHAR</td>
<td>10</td>
<td>SO</td>
<td>No</td>
<td></td>
</tr>
<tr>
<td>Purchasing Group</td>
<td>EBAN-EKGRP</td>
<td>CHAR</td>
<td>3</td>
<td>SO</td>
<td>Yes</td>
<td></td>
</tr>
<tr>
<td>Material</td>
<td>EBAN-MATNR</td>
<td>CHAR</td>
<td>40</td>
<td>SO</td>
<td>No</td>
<td></td>
</tr>
<tr>
<td>Requisitioner Department</td>
<td>EBAN-ZZ1_DEPT_PRI</td>
<td>CHAR</td>
<td>40</td>
<td>SO</td>
<td>No</td>
<td></td>
</tr>
<tr>
<td>Requisitioner</td>
<td>EBAN-AFNAM</td>
<td>CHAR</td>
<td>12</td>
<td>SO</td>
<td>No</td>
<td></td>
</tr>
<tr>
<td>Buyer</td>
<td>EBAN-ZZ1_BUYER_PRI</td>
<td>CHAR</td>
<td>12</td>
<td>SO</td>
<td>No</td>
<td></td>
</tr>
<tr>
<td>Plant</td>
<td>EBAN-WERKS</td>
<td>CHAR</td>
<td>4</td>
<td>SO</td>
<td>No</td>
<td></td>
</tr>
<tr>
<td>Requisition Date</td>
<td>EBAN-BADAT</td>
<td>DATS</td>
<td>8</td>
<td>SO</td>
<td>No</td>
<td></td>
</tr>
<tr>
<td>Approval Status</td>
<td>EBAN-BANPR</td>
<td>CHAR</td>
<td>2</td>
<td>SO</td>
<td>No</td>
<td>05 – Release Completed</td>
</tr>
<tr>
<td>Deletion Indicator</td>
<td>EBAN-LOEKZ</td>
<td>CHAR</td>
<td>1</td>
<td>CB</td>
<td>No</td>
<td>Not = 'X'</td>
</tr>
<tr>
<td>Closed</td>
<td>EBAN-EBAKZ</td>
<td>CHAR</td>
<td>1</td>
<td>CB</td>
<td>No</td>
<td>Not = 'X'</td>
</tr>
<tr>
<td>Open Quantity</td>
<td>(derived)</td>
<td>CHAR</td>
<td>1</td>
<td>P</td>
<td>Yes</td>
<td>YES</td>
</tr>
<tr>
<td>Item Category</td>
<td>EBAN-PSTYP</td>
<td>CHAR</td>
<td>1</td>
<td>SO</td>
<td>No</td>
<td></td>
</tr>
<tr>
<td>PR no + Item</td>
<td>(composite)</td>
<td>CHAR</td>
<td>15</td>
<td>SO</td>
<td>No</td>
<td></td>
</tr>
<tr>
<td>Upload from excel (PR + PR Item)</td>
<td>(file / UI-only)</td>
<td>—</td>
<td>—</td>
<td>PB</td>
<td>No</td>
<td></td>
</tr>
<tr>
<td>Account Assignment</td>
<td>EBAN-KNTTP</td>
<td>CHAR</td>
<td>1</td>
<td>SO</td>
<td>No</td>
<td></td>
</tr>
<tr>
<td>Material Group</td>
<td>EBAN-MATKL</td>
<td>CHAR</td>
<td>9</td>
<td>SO</td>
<td>No</td>
<td></td>
</tr>
<tr>
<td>Document Type</td>
<td>EBAN-BSART</td>
<td>CHAR</td>
<td>4</td>
<td>SO</td>
<td>No</td>
<td></td>
</tr>
<tr>
<td>Processing Status</td>
<td>EBAN-STATU</td>
<td>CHAR</td>
<td>1</td>
<td>SO</td>
<td>No</td>
<td></td>
</tr>
<tr>
<td>Outline Agreement</td>
<td>EBAN-KONNR</td>
<td>CHAR</td>
<td>10</td>
<td>SO</td>
<td>No</td>
<td></td>
</tr>
<tr>
<td>External Procurement Reference Document</td>
<td>EBAN-EPREFDOC</td>
<td>CHAR</td>
<td>10</td>
<td>SO</td>
<td>No</td>
<td></td>
</tr>
<tr>
<td>External Procurement Reference Item</td>
<td>EBAN-EPREFITM</td>
<td>NUMC</td>
<td>5</td>
<td>SO</td>
<td>No</td>
<td></td>
</tr>
</tbody>
</table>

**Note**: Below are the different types that can be used:

| ***SO** – Select-option* | ***P** – Parameter* | ***RB** – Radio button* | ***CB** – Checkbox* | ***PB** - Pushbutton* |
|----|----|----|----|----|

## Selection Validation

*Provide validation rules if any to be implemented for the selection based on screen.*

| Description | Validation |
|----|----|
| Purchasing Group (mandatory) | Must be entered before Go. If blank, raise "Fill in all required entry fields". |
| Open Quantity (mandatory) | Single-select dropdown, default YES. Drives the EBAN-MENGE vs EBAN-BSMNG item filter. |
| Material | Value help ZSCMPUC044_MATERIAL_VH (source C_MM_MaterialValueHelp); useForValidation. |
| Requisitioner Department | ZSCMPUC044_REQ_DEPT_VH (source ZSCMPUR044_DPT over HRP1000: PLVAR='01', OTYPE='O', ISTAT=1, system date between BEGDA/ENDDA, LANGU='EN'). User enters Org Abbreviation (SHORT), mapped to OBJID then matched to the PR department. |
| Plant | ZSCMPUC044_PLANT_VH (source I_PlantStdVH); F4 carries @AccessControl.authorizationCheck:#CHECK + DCL M_BANF_WRK, so only authorized plants are offered. |
| Item Category | Value help ZSCMPUC044_PR_ITEM_CAT_VH (source ZSCMPUI044_T163Y). |
| PR no + Item / Upload from Excel | First 10 chars → BANFN, remainder → BNFPO. Results remain subject to the Open Quantity filter; if uploaded items exceed displayed items, raise info "xx of xx. Some PR items were excluded because they do not meet the Open Quantity filter". |

## Field Mapping

### Output Fields

*Provide the list of output fields*

| Field Name | Table Field | Remarks |
|----|----|----|
| PR Number | EBAN-BANFN | Key (PurchaseRequisition); default-visible; link → display PR (ME53N). |
| PR Item | EBAN-BNFPO | Key (PurchaseRequisitionItem); default-visible. |
| Material Number | EBAN-MATNR | Material; default-visible. |
| Short Text | EBAN-TXZ01 | ShortText; default-visible. |
| Item Text 1 | — | VIRTUAL ItemText1; READ_TEXT object EBAN, id B01, name BANFN+BNFPO, EN, chars 0–127. |
| Item Text 2 | — | VIRTUAL ItemText2; same READ_TEXT (B01), chars 128+. |
| Material Description 1 | — | VIRTUAL MaterialDescription1; READ_TEXT object MATERIAL, id BEST, name MATNR, EN, chars 0–127. |
| Material Description 2 | — | VIRTUAL MaterialDescription2; same (BEST), chars 128+. |
| Manufacturer ID | EBAN-MFRNR | ManufacturerID. |
| Manufacture Name | BUT000-NAME_ORG1 / NAME_ORG2 | ManufacturerName; BP name by MFRNR. |
| Part Number | EBAN-MFRPN | PartNumber. |
| Plant | EBAN-WERKS | Plant; also the row-level authorization field. |
| Quantity | EBAN-MENGE | Quantity (QUAN 13,3). |
| Unit | EBAN-MEINS | BaseUnit. |
| Delivery Date | EBAN-LFDAT | DeliveryDate; raw dats is the visible column (sortable), dd.mm.yyyy Display string hidden. |
| Valuation Price | EBAN-PREIS | Price (CURR 11,2). |
| Currency | EBAN-WAERS | Currency. |
| Total Value | — | Derived in ZSCMPUI044: MENGE \* PREIS / PEINH cast dec(23,5) (0 if price-unit initial). |
| Total Value (USD) | — | Derived in ZSCMPUR044: if Currency='USD' use TotalValue; else currency_conversion (rate date=RequisitionDate, type 'M', error SET_TO_NULL). |
| PR Final Approved Date | CDHDR-UDATE | PRFinalApprovedDate; only when ApprovalStatus='05'; via change-doc chain ZSCMPUI044_FAPD → ZSCMPUR044_FAPD (CDHDR/CDPOS, OBJECTCLAS='BANF', FNAME='BANPR', VALUE_NEW='05', latest UDATE/UTIME). |
| Priority | EBAN-PRIO_REQ | Priority (read directly). |
| Material Group | EBAN-MATKL | MaterialGroupDisplay = \[Key\] : \[Desc\]; desc from product-group / T023T; list binds the Display element. |
| Buyer | EBAN-ZZ1_BUYER_PRI | BuyerName = First Last via ZSCMPUR044_USER (USER_ADDR by BNAME). |
| Requisitioner | EBAN-AFNAM | RequisitionerName = First Last via ZSCMPUR044_USER. |
| Requisitioner Department | EBAN-ZZ1_DEPT_PRI | RequisitionerDepartmentDisplay = \[Org ID\] : \[Org Abbrev\] via ZSCMPUR044_DPT (HRP1000). |
| Contract | EBAN-KONNR | Contract; link → display contract item overview (ME33K). |
| Contract Item | EBAN-KTPNR | ContractItem. |
| Approval Status | EBAN-BANPR | ApprovalStatusDisplay = \[Key\] : \[Desc\]; desc from domain BANPR text (DD07T). |
| Last PO Document Date | EKKO-BEDAT | LastPODocumentDate; latest-PO chain ZSCMPUR044_LPOK/\_LPOITM/\_LPOD. |
| Last Purchase Order | EKPO-EBELN | LastPurchaseOrder; latest PO per material, BSTYP='F', exclude LOEKZ in (L,S); stock/direct material only. |
| Last Purchase item | EKPO-EBELP | LastPurchaseOrderItem (same logic). |
| Last Supplier ID | EKKO-LIFNR | LastSupplierID (from last PO). |
| Last Supplier Name | BUT000-NAME_ORG1 / NAME_ORG2 | LastSupplierName; BP name by EKKO-LIFNR. |
| Last Unit Price | EKPO-NETPR | LastUnitPrice (by last EBELN/EBELP). |
| Last Currency | EKKO-WAERS | LastCurrency (by last EBELN). |
| Operation/Activity | EBKN-EXTVORNR | OperationActivity; default-visible; via ZSCMPUI044_OPA (EXTVORNR by PR+Item+AcctAssgmtNumber). |
| Goods Recipient | EBKN-WEMPF | Adapt Columns. |
| Unloading Point | EBKN-ABLAD | Adapt Columns. |
| Reference Price | EBAN-ZZ1_REFPRICE | Adapt Columns. |
| Closed | EBAN-EBAKZ | Adapt Columns. |
| Blocking Indicator | EBAN-BLCKD | BlockingIndicatorDisplay = \[Key\] : \[Desc\] via DD07T (SOMNAME=BLCKD); Adapt Columns. |
| Blocking Text | EBAN-BLCKT | Via ZSCMPUR044_EXT; Adapt Columns. |
| Blocked/Unblocked Date | ZSCMPUT001-ZBLOCK / ZUNBLOCK | BlockedUnblockedDate; latest ZSEQ from custom Block-Log table via ZSCMPUR044_LBLG; Adapt Columns. |
| Procurement Reason 1 | — | VIRTUAL ProcurementReason1; READ_TEXT EBAN/B05, name BANFN+BNFPO, EN, 0–127; Adapt Columns. |
| Procurement Reason 2 | — | VIRTUAL ProcurementReason2; same (B05), chars 128+; Adapt Columns. |
| Sourcing Event Number | EBAN-ZGEPEVENTNO | Adapt Columns. |
| Processing Status | EBAN-STATU | Adapt Columns. |
| Deletion Indicator | EBAN-LOEKZ | Adapt Columns. |
| Account Assignment Category | EBAN-KNTTP | Adapt Columns. |
| Item Category | EBAN-PSTYP | ItemCategory; ItemCategoryText via ZSCMPUI044_T163Y; Adapt Columns. |
| Purchasing Group | EBAN-EKGRP | PurchasingGroupDisplay = \[Key\] : \[Desc\] (T024 / I_PurchasingGroup); Adapt Columns. |
| Requirement Tracking Number | EBAN-BEDNR | Adapt Columns. |
| CPF Number | ZSCMPUT003-ZCPF_NUMBER | by ZPR_NO (latest non-deleted, zcpf_del_indi\<\>'X') via ZSCMPUI044_ZSCMPUT003; Adapt Columns. |
| PR CPF Status | EBAN-ZZ1_CPF_STATUS_PRI | Adapt Columns. |
| CPF Status | ZSCMPUT002-ZCPF_STATUS | by ZCPF_NUMBER via ZSCMPUI044_ZSCMPUT002; Adapt Columns. |
| Ext. Proc. Ref. Document | EBAN-EPREFDOC | Legacy PR number; Adapt Columns. |
| Ext. Proc. Ref. Item | EBAN-EPREFITM | Legacy PR item; Adapt Columns. |
| Desired Vendor | EBAN-LIFNR | Adapt Columns. |
| Name of Desired Vendor | BUT000 | DesiredVendorDisplay via I_BusinessPartner (DesiredVendorBP); Adapt Columns. |
| Fixed Vendor | EBAN-FLIEF | Adapt Columns. |
| Name of Vendor | BUT000 | FixedVendorDisplay via I_BusinessPartner (FixedVendorBP); Adapt Columns. |
| Purchase Organization | EBAN-EKORG | Adapt Columns. |
| MPN Material | EBAN-EMATN | Adapt Columns. |
| Fixed Indicator | EBAN-FIXKZ | Adapt Columns. |
| Asset | EBKN-ANLN1 | First valid line; Adapt Columns. |
| Cost Center | EBKN-KOSTL | First valid line; Adapt Columns. |
| Create By | EBAN-ERNAM | CreatedByUser → name via ZSCMPUR044_USER; Adapt Columns. |
| Creation Indicator | EBAN-ESTKZ | Adapt Columns. |
| Document Type | EBAN-BSART | DocumentTypeDisplay = \[Key\] : \[Desc\] (T161 / I_PurchasingDocumentTypeText Cat 'B'); Adapt Columns. |
| MRP Controller | EBAN-DISPO | Adapt Columns. |
| Network | EBKN-NPLNR | Adapt Columns. |
| Order | EBKN-AUFNR | First valid line; Adapt Columns. |
| WBS Number | EBKN-PS_PSP_PNR | WBS external POSID via PRAcc.WBSElementExternalID_2; Adapt Columns. |
| Order Unit | EBAN-BMEIN | Adapt Columns. |
| Planned Delivery Time | EBAN-PLIFZ | Adapt Columns. |
| Price Unit | EBAN-PEINH | Adapt Columns. |
| Ordered Quantity | EBAN-BSMNG | Adapt Columns. |
| Requirement Urgency | EBAN-PRIO_URG | Adapt Columns. |
| Requisition Date | EBAN-BADAT | RequisitionDate; raw dats is selection field 80 (interval) and visible column. |
| Valuation Type | EBAN-BWTAR | Adapt Columns. |
| Vendor Material Number | EBAN-IDNLF | Adapt Columns. |
| Note to Approver 1 | — | VIRTUAL NoteToApprover1; READ_TEXT object EBANH, id B01, name BANFN (header only), EN, 0–127; Adapt Columns. |
| Note to Approver 2 | — | VIRTUAL NoteToApprover2; same (EBANH/B01), chars 128+; Adapt Columns. |
| Item Indicator | EBAN-ZZ1_ITEM_IND1_PRI | Mapped as ItemIndicator in ZSCMPUI044; Adapt Columns. |
| Selected G/L | EBAN-ZZ1_SELECTED_GLITEM_PRI | SelectedGLAccountDisplay = \[Key\] : \[Desc\] (SKAT / I_GLAccountText by ChartOfAccounts); Adapt Columns. |
| Cost Center for Asset Request | EBAN-ZZ1_COSTCENTER_PRI | Adapt Columns. |
| e-GP | EBAN-ZZ1_EGP_PRI | IsEGP; Adapt Columns. |
| e-GP Procurement Plan Number | EBAN-ZZPLANPROJNO | Adapt Columns. |
| Procurement Reject Reason 1 | — | VIRTUAL ProcurementRejectReason1; READ_TEXT EBAN/B06, name BANFN+BNFPO, EN, 0–127; Adapt Columns. |
| Procurement Reject Reason 2 | — | VIRTUAL ProcurementRejectReason2; same (B06), chars 128+; Adapt Columns. |
| Purchase Order Number | EBAN-EBELN | Adapt Columns. |
| Purchase Order Date | EBAN-BEDAT | PurchaseOrderDate; raw dats visible, dd.mm.yyyy Display hidden; Adapt Columns. |
| Purchase Order Item | EBAN-EBELP | Adapt Columns. |
| Related ID | EKKO-ZRELATED_ID | Via ContractHdr (I_PurchaseContractAPI01 by Contract); Adapt Columns. |

## Program Flow and Processing Logic

*Provide detail report development flow and program pseudo logic to be implemented*

This is a read-only Fiori Elements List Report / Object Page over an OData V4 RAP service; no transactional behavior (no create/update/delete/draft). Data and all key:text / date / currency derivations are computed in CDS at database level; only the five long-text groups use an ABAP calculation exit.

1\. Selection — User enters smart-filter-bar criteria (Purchasing Group mandatory, Open Quantity mandatory dropdown, plus optional filters) and presses Go. Bulk selection is also possible via PR no + Item or the Excel upload widget.

2\. Query projection — Fiori Elements issues an OData V4 query against ZSCMPUUI_R044_O4 → service ZSCMPUUI_R044 → consumption view ZSCMPUC044. ZSCMPUC044 is a projection on root enrichment view ZSCMPUR044, which performs ~20 LEFT OUTER joins (vendors/BP, purchasing group, product group, doc-type text, G/L text, approval-status text, department, account assignment, contract, EBAN extras, user names, latest PO, custom CPF/Block-Log tables, item-category text, final-approval date, operation/activity) and computes the derived columns (TotalValue, TotalValueUSD, PRFinalApprovedDate, BlockedUnblockedDate, all \*Display key:text and dd.mm.yyyy strings).

3\. Virtual elements (long texts) — Class ZCL_SCMPU_PR_REPORT (if_sadl_exit_calc_element_read) requests source fields PurchaseRequisition, PurchaseRequisitionItem, Material and calls ZCL_SCMPU_WRAPPER_READTEXT=\>read_split five times: ItemText (EBAN/B01), MaterialDescription (MATERIAL/BEST), ProcurementReason (EBAN/B05), NoteToApprover (EBANH/B01, header only), ProcurementRejectReason (EBAN/B06), all language 'E'. Each long text is split into …1 (chars 0–127), …2 (chars 128+), and a full … root (char1024) used for Excel export.

4\. Row-level authorization — DCL roles filter rows to the user's authorized plants (M_BANF_WRK, WERKS, ACTVT '03'); the plant value help is restricted the same way. See Section 4.13.

5\. Transaction / layout entitlement — The SVPB check gates transaction access (IsAuthorized) and locked-layout maintenance (IsLayoutAdmin). See Section 4.13.

6\. Value-help resolution — F4 dialogs are served by the ZSCMPUC044\_\*\_VH views and standard VH views; validated filters (Material, Requisitioner Department, Plant, Item Category) use useForValidation.

7\. Output & user actions — Fiori Elements renders the list report (default-visible columns + Adapt Columns) and the Object Page facets (FG_GENERAL, FG_ORG, FG_PARTNER, FG_COMMERCIAL, FG_STATUS, FG_ACCOUNTING, FG_TECHNICAL). User can sort, filter, Adapt Columns, navigate via PR Number / Contract links, and Export to Excel (long texts concatenated into single Text-format cells).

### Architecture for RAP Based Model (If used)

*For new RAP based implementation, provide details being implemented and CDS view design*

| Layer | Component | Technology |
|----|----|----|
| Data Source | I_PurchaseRequisitionItemAPI01 (EBAN) + ~20 standard/custom associated views; custom tables ZSCMPUT001/002/003 | Standard & custom CDS (read-only) |
| Data Model | Interface enrichment view ZSCMPUR044 + consumption projection ZSCMPUC044 (+ metadata extension ZSCMPUC044.ddlx) | RAP CDS (ZSCMPUI044 basic → ZSCMPUR044 → ZSCMPUC044) |
| Behaviour Definition | Read-only query report — unmanaged behavior ZSCMPUR044 (impl. class ZCL_SCMPU_PRREPORT) + projection ZSCMPUC044; the declared CheckPublicVariantAuth function has an empty implementation and is not used; no create/update/delete | RAP (read-only) |
| Service Definition | OData V4 interface exposing ZSCMPUC044 (+ ZSCMPUC044_AUTH_SVPB) | ZSCMPUUI_R044 |
| Service Binding | UI binding with metadata extension annotations | ZSCMPUUI_R044_O4 (OData V4 – UI, published) |
| UI | Fiori Elements List Report / Object Page (no UI5 coding) | Smart filter bar, responsive table, Adapt Filters/Columns, Export to Excel |

### CDS View Design

#### Interface View 

Provide details for below -

- View Name:

- ZSCMPUR044 (root enrichment interface view) — fed by basic view ZSCMPUI044 (select from I_PurchaseRequisitionItemAPI01 + ZSCMPUI044_APND, declared extensible, elementSuffix 'ZPR').

- Purpose:

- Read-only root view; ~20 LEFT OUTER joins enriching EBAN PR items with vendor/BP names, texts, department, account assignment, contract, latest PO, custom CPF/Block-Log, final-approval date; computes all derived/\*Display columns at DB level.

- Annotations:

- @AccessControl.authorizationCheck:#CHECK, @Metadata.allowExtensions:true, @Search.searchable:true, @ObjectModel.usageType:{ dataClass:#MIXED, serviceQuality:#A, sizeCategory:#L }; @Consumption.filter.selectionType:#INTERVAL on RequisitionDate; Purchasing Group @Consumption.filter.mandatory:true; 15 virtuals @ObjectModel.virtualElementCalculatedBy:'ABAP:ZCL_SCMPU_PR_REPORT'. Keys: PurchaseRequisition, PurchaseRequisitionItem.

- @AccessControl.authorizationCheck:#CHECK; root view entity; keys PurchaseRequisition, PurchaseRequisitionItem.

- Join Logic:

- joins to I_BusinessPartner (Desired/Fixed vendor), I_PurchasingGroup, I_ProductGroup_2, I_PurchasingDocumentTypeText, I_CompanyCode/I_GLAccountText, domain BANPR text, ZSCMPUR044_DPT, ZSCMPUR044_ACC/I_PurReqnAcctAssgmtAPI01, I_PurchaseContractAPI01, ZSCMPUR044_EXT, ZSCMPUR044_USER, latest-PO chain ZSCMPUR044_LPOK/\_LPOITM/\_LPOD, custom tables via ZSCMPUI044_ZSCMPUT001/002/003, ZSCMPUI044_T163Y, ZSCMPUR044_FAPD, ZSCMPUI044_OPA.

#### Consumption View

Provide details for below -

- View Name:

- ZSCMPUC044 (define root view entity ZSCMPUC044 as projection on ZSCMPUR044).

- Purpose:

- Fiori-facing projection; adds the 15 long-text VIRTUAL elements and exposes selection/line-item/text-element wiring; UI annotations supplied by metadata extension ZSCMPUC044.ddlx.

- Annotations:

#### Behaviour Definition

*Provide details on the behaviour definition*

Read-only. ZSCMPUR044.bdef: unmanaged implementation in class ZCL_SCMPU_PRREPORT unique; strict(2), lock master, authorization master ( instance ), declares — but does not use (implementation class ZCL_SCMPU_PRREPORT is empty) — the static function CheckPublicVariantAuth result \[1\] ZSCMPUR044_AUTH_RESULT. ZSCMPUC044.bdef: projection; strict(2); use function CheckPublicVariantAuth. No create / update / delete / action / draft.

#### Service Definition & Binding Service Definition

*Provide details on the binding service definition*

Service Definition: ZSCMPUUI_R044 — expose ZSCMPUC044; expose ZSCMPUC044_AUTH_SVPB;.

#### Service Binding

*Provide details on the service binding.  
Example:*

- Binding Type: OData V4 - UI

- Preview via Fiori Elements List Report Template

- Service activated in /n/IWFND/MAINT_SERVICE or ADT

## Tools Used

| Tool                              | Usage                         |
|-----------------------------------|-------------------------------|
| ADT (Eclipse)                     | Create CDS views, service def |
| Custom Fields/Logic (GUI)         | Optional – field extension    |
| Fiori Elements Template           | UI auto generated             |
| Gateway Client (/IWFND/GW_CLIENT) | Test OData service            |

## Report Layout (Output)

*Provide details on the report output*

The output is a Fiori Elements List Report ("Monitor Purchase Requisition Items") with a smart filter bar and an ALV-style responsive result table, plus an Object Page for item detail. Mandatory filters Purchasing Group and Opened Quantity are flagged with red asterisks; the toolbar offers Go / Adapt Filters and, on the table, Export to Excel and settings (Adapt Columns).

Bulk-search / Excel-upload UX:

No custom report header/footer or process-flow diagram is provided in the FD; column structure is shown in image10 above.

<img src="./backbone/skills/meowskills-docx/output/.media/media/image19.png" style="width:5.90551in;height:2.62781in" />

<img src="./backbone/skills/meowskills-docx/output/.media/media/image18.png" style="width:5.90551in;height:1.49417in" />

<img src="./backbone/skills/meowskills-docx/output/.media/media/image17.png" style="width:5.90551in;height:4.45899in" />

<img src="./backbone/skills/meowskills-docx/output/.media/media/image16.png" style="width:5.90551in;height:2.91104in" />

**  **

## Report Header & Footer

*Provide details on the specific requirements to be fulfilled for Report Header and Footer*

N/A – framework-handled (Fiori Elements). App title is "Monitor Purchase Requisition Items".

## Sort Criteria

*Provide details if any default sort criteria to be applied*

N/A – default Fiori Elements sorting (user-adjustable; date columns sort on the raw dats element).

## Total Calculation

*Provide details on how the totals is to be displayed – subtotals, or grand totals etc.*

N/A.

## Interactive Capabilities

*Provide details on specific UI Behaviour to be implemented*

PR Number (No.1) is a clickable link → display Purchase Requisition (ME53N). Contract (No.26) is a clickable link → display contract item overview (ME33K). Export to Excel — custom enhancement: the five long texts are each concatenated into a single Excel column (e.g. Procurement Reason 1 + 2 → one "Procurement Reason" column), exported in Text format. Adapt Filters / Adapt Columns — additional filters and the No.36–94 columns are toggled on demand. Bulk search — PR no + Item composite or Excel upload (PR + PR Item template), both subject to the Open Quantity filter, with an info message reporting excluded counts. Standard toolbar: Sort, Filter, Group, Export, layout settings.

## Report Paper Size

*Provide details on any specific Report page requirements to be set for output*

N/A.

## Variants & Constants

*Provide list of variants, Constants to be set for this Report.*

A locked global default layout (public variant) is maintained for all users. Only BA and IT Support roles may create/amend it; other roles cannot overwrite it. Entitlement is governed by the SVPB IsLayoutAdmin flag (ZCL_SCMPU_PR_AUTH_SVPB over ZMMPURT011 parameter IT_AUTH\_\* ⨝ AGR_USERS); the read-only behavior exposes CheckPublicVariantAuth (result entity ZSCMPUR044_AUTH_RESULT). Default filter constants: Approval Status = '05' (Release Completed), Open Quantity = YES, Deletion Indicator ≠ 'X', Closed ≠ 'X'.

## Security Details

*Provide the details of any authorisation / security related details to be implemented*

Row-level (data) security — by Plant. Three DCL roles (ZSCMPUR044, ZSCMPUC044, ZSCMPUC044_PLANT_VH) grant select where Plant = aspect pfcg_auth(M_BANF_WRK, WERKS, ACTVT='03'). No purchasing-org or department restriction; plant scoping segregates data by country. Allowed roles: Requester / PR Creator and Procurement Officer, both restricted to their authorized plants.

Transaction / layout entitlement — SVPB. ZCL_SCMPU_PR_AUTH_SVPB=\>get_auth (AMDP over ZMMPURT011 ⨝ AGR_USERS) returns IsAuthorized (USER_AUTH\_\*) and IsLayoutAdmin (IT_AUTH\_\*) for the logged-on user. A SAP-ID without a Procurement Officer / PR Creator role is blocked (message S#077 "You are not authorized to use transaction &").

| Activity | Authorization |
|----|----|
| Display PR data (by plant) | Auth object M_BANF_WRK (WERKS, ACTVT='03') via DCL; roles Requester/PR Creator, Procurement Officer |
| Use transaction | SVPB IsAuthorized (USER_AUTH\_\* in ZMMPURT011) |
| Amend locked standard layout | SVPB IsLayoutAdmin (IT_AUTH\_\*) — BA & IT Support only |

## Exception Handling

*Provide details on the list of exceptions being handled*

Mandatory field not entered (e.g. Purchasing Group / Open Quantity) before execute → "Fill in all required entry fields". No data matches selection → "No entries found that match selection criteria". Bulk input (PR+Item / Excel) where uploaded items exceed displayed items → "& of &. Some PR items were excluded because they do not meet the Open Quantity filter". Unauthorized transaction access → S#077 "You are not authorized to use transaction &". Unauthorized user attempting to amend the default layout → "Only BA and IT Support can amend the standard layout".

## External Calls

| External Form Calls: | N/A |
|----|----|
| Called Transactions: | ME53N (display PR), ME33K (display contract item overview) — via Fiori navigation links |
| Function Group: | N/A |
| Function Calls: | READ_TEXT (long texts, via ZCL_SCMPU_WRAPPER_READTEXT); currency conversion to USD (CDS currency_conversion, equivalent to CONVERT_TO_FOREIGN_CURRENCY) |

# Enhancement Details

| Enhancement Name                       | N/A                    |
|----------------------------------------|------------------------|
| Enhancement Type                       | N/A                    |
| Project Name                           | For customer functions |
| Method / Sub Routine / Function Module | N/A                    |
| Enhancement Implementation Name        | N/A                    |
| Execution Timing                       | N/A                    |

## Extension Description

*Insert a process flow or screen flow diagram, if necessary, for clarification. Describe tables, transactions, reports, forms, and other objects that need to be created or modified. (Remember to include the report or interface conversion sections, when needed.)*

N/A - Not applicable for this WRICEF (Report PUR-R-044). See Section 4 Report Details.

## SAP Standard Object Enhancement 

*Indicate list of standard objects or processes that will be enhance based on current requirements*

N/A

## Custom Object(s) or Process to be Created or Extended

*Indicate list of Custom objects or processes that will be enhance based on current requirements*

N/A

### Custom Field Design

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 74%" />
</colgroup>
<thead>
<tr>
<th>Field Name</th>
<th>N/A</th>
</tr>
</thead>
<tbody>
<tr>
<td>Field description</td>
<td>N/A</td>
</tr>
<tr>
<td>Type</td>
<td>N/A</td>
</tr>
<tr>
<td>Source</td>
<td>N/A</td>
</tr>
<tr>
<td>Usage</td>
<td>N/A</td>
</tr>
<tr>
<td>Created Using</td>
<td><p>App: Custom Fields and Logic</p>
<p>Business Context: Sales: Sales Document Header</p>
<p>UI Section: Displayed in Header area (Fiori App &amp; VA01)</p></td>
</tr>
</tbody>
</table>

## Screen Layout

*Describe screen fields, screen texts, logical grouping of fields, context sensitive help, function keys, menus, etc. Include a screen flow, if necessary for clarification.*

N/A

## Field Mapping

### Output Fields

| Field Name | Table Field | Remarks |
|------------|-------------|---------|
| N/A        | N/A         | N/A     |
| N/A        | N/A         | N/A     |

## Program Flow / Pseudo Code

*Briefly explain the program flow and provide pseudo code.*

N/A

## Required Transaction Code

*Describe the SAP Menu path/transaction that invokes/uses the customisation*

N/A

## Security Details

*Describe processing required to address Security Requirements defined in the Functional Specifications*

N/A

## Exception Handling Rules

*Describe the exception handling processes to support the rules specified in the Functional Specification. Include any error conditions, error messages, return codes, etc.*

N/A

## Attributes

| Called Transactions: | N/A |
|----------------------|-----|
| Function Group:      | N/A |
| Function Calls:      | N/A |

# Form Details

## Form Information

| Form Name        | N/A                               |
|------------------|-----------------------------------|
| Form Description | N/A                               |
| Type             | SAPScript Smart Forms Adobe Forms |

## Form Architecture Overview

*Provide high level view on Form trigger flow. Sample below*

SAP S/4HANA

- Billing Document (VBRK/VBRP)

- BRF+ Output Determination (ZINV)

- Adobe Form: ZF_BILLING_INVOICE

- Output: Email / Print / Archive (xECM)

## Form Template Design

| Attribute        | Value                          |
|------------------|--------------------------------|
| Adobe Form Name  | N/A                            |
| Interface        | N/A                            |
| Layout Tool      | Adobe LiveCycle Designer / BAS |
| Page Format      | A4 Portrait                    |
| Language Support | EN / MY / TH                   |
| Output Channels  | Email, Print, Archive          |

## Form Attributes

| Object | Name |
|--------|------|
| N/A    | N/A  |
| N/A    | N/A  |
| N/A    | N/A  |

## Field Mapping

### Output Fields

| Field Name | Table Field | Remarks |
|------------|-------------|---------|
| N/A        | N/A         | N/A     |
| N/A        | N/A         | N/A     |
| N/A        | N/A         | N/A     |
| N/A        | N/A         | N/A     |

## Program Logic

*Provide detailed program logic to trigger form (print program)*

N/A - Not applicable for this WRICEF (Report PUR-R-044). See Section 4 Report Details.

### Data Source (CDS Based)

**CDS View Name:**

**Based on:** *\<list of interface views\>*

<u>Details on CDS View:</u>

### Data Source (API Call)

*Provide details on the API call used to trigger the FORM*

*Example below:*

- Use API_BILLING_DOCUMENT_SRV via RAP OData service

- Triggered by Output Determination

### Adobe Form Details 

*Provide details on the adobe form development and technical implementation*

| Tool            | Adobe LiveCycle Designer / BAS        |
|-----------------|---------------------------------------|
| Binding Method  | Schema from Interface CDS             |
| Dynamic Table   | Invoice items table (repeatable rows) |
| Translations    | Managed via Form Text Elements        |
| Version Control | Enabled in SFP transaction            |

## Form Output

*Provide details on the Form Layout details in each section below.*

- Main Heading

- Sub-Heading

- Totalling

- Sort Criteria

- Page Breaks

- Form Paper Size

- Form Layout

## Layout Set

*Describe changes to the layout set in terms of paragraph formats, windows, page windows, page sequence, pages and character formats.*

N/A

## Logos

*Provide the location of the bitmap file (.bmp, .tif, .pcx) or standard text ID.*

N/A

## Barcodes

- Barcode Field Name

- Verification of Barcode Printing Capability

## Standard Text

- Name

- Description

- Paper Size

- Output Device

- Printer Type

- Pre-printed paper: Y/N

- Print Volume

## Output Format

*Determine if this is portrait or landscape, A4 Page format etc.*

## Execution Mode Details

- Transactional

<!-- -->

- Output Type

- Navigation Path

- Batch Job Name

<!-- -->

- Stand Alone

<!-- -->

- Generic Select Options

<!-- -->

- Printer Name

- Paper Size

- Print Preview

## Miscellaneous Requirements

- Address Format

- Date Format

- Language Format

- Decimal Format

## Output Management Setup (BRF+)

*Provide details on the output management configuration for the form.*

N/A

## Security Requirements

*Provide details on the security requirements to be implemented*

N/A

## Exception Handling Rules

*Describe the exception handling processes to support the rules specified in the Functional Specification. Include any error conditions, error messages, return codes, etc.*

N/A

# Workflow Details

## Workflow Description

*Insert a process flow or screen flow diagram, if necessary for clarification. Describe tables, transactions, reports, forms, and other objects that need to be created or modified. (Remember to include the report or interface conversion sections, when needed.)*

N/A - Not applicable for this WRICEF (Report PUR-R-044). See Section 4 Report Details.

## Detailed Workflow Information

| Workflow Name                                   | N/A |
|-------------------------------------------------|-----|
| Start Conditions                                | N/A |
| Business Object                                 | N/A |
| Role Resolution Function Modules / Methods Used | N/A |

New BOR Methods / Attributes / Events / Container Elements Created:

| BOR Element Type  | Element Name | Description |
|-------------------|--------------|-------------|
| method            | N/A          | N/A         |
| method            | N/A          | N/A         |
| container element | N/A          | N/A         |
| container element | N/A          | N/A         |
| container element | N/A          | N/A         |

## Triggering Event

| Object Type | Event |
|-------------|-------|
| N/A         | N/A   |
| N/A         | N/A   |
| N/A         | N/A   |

## Workflow Diagram

*Provide the workflow diagram*

N/A

## Workflow Step Description

*Provide details on the workflow steps to be configured*

<table>
<colgroup>
<col style="width: 29%" />
<col style="width: 70%" />
</colgroup>
<thead>
<tr>
<th>Task Type</th>
<th>N/A</th>
</tr>
</thead>
<tbody>
<tr>
<td>Task ID</td>
<td>N/A</td>
</tr>
<tr>
<td>Node Number</td>
<td>N/A</td>
</tr>
<tr>
<td>Abbreviation</td>
<td>N/A</td>
</tr>
<tr>
<td>Task Name</td>
<td>N/A</td>
</tr>
<tr>
<td>Work Item Text</td>
<td>N/A</td>
</tr>
<tr>
<td>Object Type/ ABAP Class/<br />
Method</td>
<td>N/A</td>
</tr>
<tr>
<td>Execution Mode</td>
<td>N/A</td>
</tr>
<tr>
<td>Triggering Event</td>
<td>N/A</td>
</tr>
<tr>
<td>Terminating Event</td>
<td>N/A</td>
</tr>
<tr>
<td>Escalation Management</td>
<td>N/A</td>
</tr>
<tr>
<td>Purpose</td>
<td>N/A</td>
</tr>
<tr>
<td colspan="2">Agents Determination</td>
</tr>
<tr>
<td>Agent Type</td>
<td>N/A</td>
</tr>
<tr>
<td>Responsible Agent</td>
<td>N/A</td>
</tr>
<tr>
<td>Excluded Agent</td>
<td>N/A</td>
</tr>
<tr>
<td colspan="2">Task Properties</td>
</tr>
<tr>
<td>Possible Agent</td>
<td>N/A</td>
</tr>
<tr>
<td>Attributes</td>
<td>N/A</td>
</tr>
<tr>
<td>Classification of Task</td>
<td>N/A</td>
</tr>
</tbody>
</table>

Event Container \> Workflow Container:

<table style="width:100%;">
<colgroup>
<col style="width: 29%" />
<col style="width: 15%" />
<col style="width: 25%" />
<col style="width: 13%" />
<col style="width: 15%" />
</colgroup>
<thead>
<tr>
<th colspan="5">Container Element</th>
</tr>
</thead>
<tbody>
<tr>
<td>Element Name CHAR(32)</td>
<td>Description<br />
CHAR(80)</td>
<td>Data Dictionary Type</td>
<td>Properties</td>
<td>Initial Value</td>
</tr>
<tr>
<td>N/A</td>
<td>N/A</td>
<td>N/A</td>
<td>N/A</td>
<td>N/A</td>
</tr>
<tr>
<td>N/A</td>
<td>N/A</td>
<td>N/A</td>
<td>N/A</td>
<td>N/A</td>
</tr>
<tr>
<td>N/A</td>
<td>N/A</td>
<td>N/A</td>
<td>N/A</td>
<td>N/A</td>
</tr>
</tbody>
</table>

| Source Container | Import / Export | Target Container |
|------------------|-----------------|------------------|
| N/A              | N/A             | N/A              |

Binding (Event \> Workflow \> Task \> Role):

<table>
<colgroup>
<col style="width: 42%" />
<col style="width: 57%" />
</colgroup>
<thead>
<tr>
<th colspan="2">Binding Definition</th>
</tr>
</thead>
<tbody>
<tr>
<td colspan="2">Workflow 🡺 Task</td>
</tr>
<tr>
<td>N/A</td>
<td>N/A</td>
</tr>
<tr>
<td>N/A</td>
<td>N/A</td>
</tr>
<tr>
<td colspan="2">Workflow 🡸 Task</td>
</tr>
<tr>
<td>N/A</td>
<td>N/A</td>
</tr>
<tr>
<td>N/A</td>
<td>N/A</td>
</tr>
</tbody>
</table>

## STEP Logic

*Provide detailed implementation logic for each workflow step*

N/A

## Business Objects

*Provide details on the business object used and if any enhancements to be made for the business object.*

N/A

## Workflow Process Template

*Provide details on the custom workflow template implementation in the below section*

N/A

### Workflow Custom Template 

N/A

###  Workflow Triggers and start Conditions

N/A

### Workflow Terminating Conditions 

N/A

### Workflow Approver Determination

*Provide details on approver determination and also the below -*

- Role Resolution / Agent Assignment / Org Structure:

- Organization Structure:

- Mention the Possible Agents

- Find the Responsible Agents for each task:

### Workflow Tasks

N/A

### Workflow Routing determination 

N/A

### Workflow e-mail (notification)

N/A

### Email (notification) delivery process design 

N/A

### Email (notification) text template

N/A

### Deadline monitoring / Escalation 

N/A

## Workflow Roles & Authorisation Check

*Provide details on the roles and authorisation checks to be implemented*

N/A

## Customer Enhancements/ User-Exits/ Extensions (if Any)

*Provide details on the enhancement to be implemented for the workflow*

N/A

## Other Considerations

*Provide details on any other considerations to be applied for the workflow creation*

N/A

## Exception Handling

*Describe the exception handling processes. Include any error conditions, error messages, return codes, etc*

N/A

# Conversion Details

<table>
<colgroup>
<col style="width: 28%" />
<col style="width: 71%" />
</colgroup>
<thead>
<tr>
<th>Program Name</th>
<th>N/A</th>
</tr>
</thead>
<tbody>
<tr>
<td>Transaction Code (if Any)</td>
<td>N/A</td>
</tr>
<tr>
<td>Type</td>
<td><p>N/A<img src="./backbone/skills/meowskills-docx/output/.media/media/image5.wmf" style="width:1.50833in;height:0.25in" /><img src="./backbone/skills/meowskills-docx/output/.media/media/image6.wmf" style="width:1.50833in;height:0.25in" /></p>
<p><img src="./backbone/skills/meowskills-docx/output/.media/media/image7.wmf" style="width:1.50833in;height:0.25in" /></p></td>
</tr>
<tr>
<td>Transfer Mechanism:</td>
<td><p><img src="./backbone/skills/meowskills-docx/output/.media/media/image8.wmf" style="width:1.50833in;height:0.25in" /><img src="./backbone/skills/meowskills-docx/output/.media/media/image9.wmf" style="width:1.50833in;height:0.25in" /><img src="./backbone/skills/meowskills-docx/output/.media/media/image10.wmf" style="width:1.50833in;height:0.25in" /><img src="./backbone/skills/meowskills-docx/output/.media/media/image11.wmf" style="width:1.50833in;height:0.25in" /> <img src="./backbone/skills/meowskills-docx/output/.media/media/image12.wmf" style="width:1.50833in;height:0.25in" /><img src="./backbone/skills/meowskills-docx/output/.media/media/image13.wmf" style="width:1.50833in;height:0.25in" /></p>
<p><img src="./backbone/skills/meowskills-docx/output/.media/media/image14.wmf" style="width:0.66667in;height:0.25in" /> _______________________________</p></td>
</tr>
<tr>
<td>Project</td>
<td>N/A</td>
</tr>
<tr>
<td>Object</td>
<td>N/A</td>
</tr>
</tbody>
</table>

## File Information

- File Locations/File Name

- Logical File Names

- Variants

- Legacy File Description

- Legacy File Logical Description

- Sort Requirements

## File Structure

*Provide details on the file structure to be uploaded – Header, Detail, etc*

N/A - Not applicable for this WRICEF (Report PUR-R-044). See Section 4 Report Details.

## Source / Target System

*Provide details on the source and target system for the data upload*

N/A

## Data Mapping

*Provide details on the data mapping matrix source -\> target*

N/A

## Selection Screen

*Describe screen fields, screen texts, logical grouping fields, context sensitive help, etc.*

N/A

## Program Flow Logic

*Describe the upload program flow and pseudo logic to be implemented*

N/A

## Exception Handling

*Provide details on the list of exceptions to be handled within the implemented logic.*

N/A

*  *

# Interface Details

## Interface Overview

*Provide High level overview on the interface flow. Sample as below -  *

SAP S/4HANA (Trigger Point - RAP / Output Type / BAdI)  
↓  
Custom ABAP Class (clean-core compliant)  
↓  
JSON Payload Generation  
↓  
Call BTP Destination (HTTPs REST via \`CL_HTTP_CLIENT\`)  
↓  
SAP CPI iFlow (Message Mapping & Transformation)  
↓  
External Tax Engine

## Technical Components

| Component                 | Description |
|---------------------------|-------------|
| **Interface Name**        | N/A         |
| **Interface Type**        | N/A         |
| **Interface Direction**   | N/A         |
| **ABAP Class**            | N/A         |
| **Interface Trigger**     | N/A         |
| **Frequency**             | N/A         |
| **CPI Endpoint URL**      | N/A         |
| **Authentication Method** | N/A         |
| **Payload Format**        | N/A         |
| **Logging Mechanism**     | N/A         |
| **Retry Mechanism**       | N/A         |

## Systems Involved

*List all systems interfaces. Include legacy systems, and possible intermediate systems.*

| Source System(s):       | N/A |
|-------------------------|-----|
| Intermediate System(s): | N/A |
| Target System(s):       | N/A |

## Attributes

| Function Group:      | N/A |
|----------------------|-----|
| Posting Type:        | N/A |
| Called Transactions: | N/A |
| BAPI Used:           | N/A |
| Logical Database:    | N/A |

## Interface Steps

*Describe all manual and system steps to process this interface.*

N/A - Not applicable for this WRICEF (Report PUR-R-044). See Section 4 Report Details.

## Scheduling Requirements

*Specify whether jobs should run during off-peak hours, frequency, manual or automatic start.*

N/A

## Selection Screen

*Describe screen fields, screen texts, logical grouping of fields, context sensitive help, etc.*

N/A

## Pre-edit Process

*Describe the program structure. Explain how data will be selected, and any processing that occurs. A pseudo code document can be attached*

<table>
<colgroup>
<col style="width: 34%" />
<col style="width: 65%" />
</colgroup>
<thead>
<tr>
<th>Pre-Edit Program Name(s):</th>
<th>N/A</th>
</tr>
</thead>
<tbody>
<tr>
<td>Pre-edit Parameters:</td>
<td>N/A</td>
</tr>
<tr>
<td>Input / Output Directory &amp; Filename:</td>
<td>N/A</td>
</tr>
<tr>
<td colspan="2">Pre-edit Logic:</td>
</tr>
<tr>
<td colspan="2">N/A</td>
</tr>
</tbody>
</table>

## Update Process

*Describe the process that will occur to update the proper data requested. A pseudo code document can be attached.*

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 74%" />
</colgroup>
<thead>
<tr>
<th>Update Program Name(s):</th>
<th>N/A</th>
</tr>
</thead>
<tbody>
<tr>
<td>Transfer Mechanism:</td>
<td>N/A</td>
</tr>
<tr>
<td>Update Parameters:</td>
<td>N/A</td>
</tr>
<tr>
<td colspan="2">Update Logic:</td>
</tr>
<tr>
<td colspan="2">N/A</td>
</tr>
</tbody>
</table>

## Program Flow and Pseudo Code

*Briefly explain the program flow and provide pseudo code. Include any common functions or methods that should be used.*

N/A

## Security Details

*Describe processing required to address Security Requirements defined in the Functional Specifications*

N/A

## Exception Handling Rules

*Describe the exception handling processes to support the rules specified in the Functional Specification. Include any error conditions, error messages, return codes, etc.*

N/A

## Partner Profile

*Describe the partner profile information for IDOC.*

N/A

## Mapping Document

*Attach the field mapping document between middleware and SAP*

N/A

# Data Descriptions

*Describe new tables, structures, domains, data elements, and changes to the existing data dictionary objects. For existing tables and structures, all new fields are to be inserted at the end of the Data Dictionary table.*

PUR-R-044 is a read-only report. This section lists the data-dictionary objects it reads and the three new custom tables it consumes. CDS / RAP build artefacts are documented in Section 4.

## Existing CDS/ADMP/Tables/Structures

<table style="width:100%;">
<colgroup>
<col style="width: 26%" />
<col style="width: 18%" />
<col style="width: 16%" />
<col style="width: 38%" />
</colgroup>
<thead>
<tr>
<th>Object Name:</th>
<th colspan="3">EBAN (Purchase Requisition, via I_PurchaseRequisitionItemAPI01)</th>
</tr>
</thead>
<tbody>
<tr>
<td>Field Name</td>
<td>Data Element</td>
<td>Domain</td>
<td>Description</td>
</tr>
<tr>
<td>BANFN</td>
<td>BANFN</td>
<td>BANFN</td>
<td>Purchase Requisition number (key)</td>
</tr>
<tr>
<td>BNFPO</td>
<td>BNFPO</td>
<td>BNFPO</td>
<td>Purchase Requisition item (key)</td>
</tr>
<tr>
<td>MATNR</td>
<td>MATNR</td>
<td>MATNR</td>
<td>Material number</td>
</tr>
<tr>
<td>TXZ01</td>
<td>TXZ01</td>
<td>TEXT40</td>
<td>Short text</td>
</tr>
<tr>
<td>WERKS</td>
<td>WERKS_D</td>
<td>WERKS</td>
<td>Plant (also the authorization field)</td>
</tr>
<tr>
<td>EKGRP</td>
<td>EKGRP</td>
<td>EKGRP</td>
<td>Purchasing group</td>
</tr>
<tr>
<td>MATKL</td>
<td>MATKL</td>
<td>MATKL</td>
<td>Material group</td>
</tr>
<tr>
<td>BSART</td>
<td>BSART</td>
<td>BSART</td>
<td>Document type</td>
</tr>
<tr>
<td>BANPR</td>
<td>BANPR</td>
<td>BANPR</td>
<td>Approval (release) status</td>
</tr>
<tr>
<td>BADAT</td>
<td>BADAT</td>
<td>DATUM</td>
<td>Requisition date</td>
</tr>
<tr>
<td>MENGE</td>
<td>MENGE_D</td>
<td>MENG13</td>
<td>Requested quantity</td>
</tr>
<tr>
<td>BSMNG</td>
<td>BSMNG</td>
<td>MENG13</td>
<td>Ordered quantity (open-quantity comparison)</td>
</tr>
<tr>
<td>PREIS</td>
<td>PREIS</td>
<td>WERT11</td>
<td>Valuation price</td>
</tr>
<tr>
<td>WAERS</td>
<td>WAERS</td>
<td>WAERS</td>
<td>Currency</td>
</tr>
<tr>
<td>LOEKZ</td>
<td>ELOEK</td>
<td>LOEKZ</td>
<td>Deletion indicator</td>
</tr>
<tr>
<td>EBAKZ</td>
<td>EBAKZ</td>
<td>XFELD</td>
<td>Closed indicator</td>
</tr>
<tr>
<td>PSTYP</td>
<td>PSTYP</td>
<td>PSTYP</td>
<td>Item category</td>
</tr>
<tr>
<td>BLCKD</td>
<td>BLCKD</td>
<td>XFELD</td>
<td>Blocking indicator</td>
</tr>
<tr>
<td>KONNR</td>
<td>KONNR</td>
<td>EVRTN</td>
<td>Outline agreement / contract</td>
</tr>
<tr>
<td>ZZ1_DEPT_PRI</td>
<td>—</td>
<td>—</td>
<td>Requisitioner department (key-user custom field, from PUR-E-041/196)</td>
</tr>
<tr>
<td>ZZ1_BUYER_PRI</td>
<td>—</td>
<td>—</td>
<td>Buyer SAP-ID (key-user custom field)</td>
</tr>
<tr>
<td>ZZ1_SELECTED_GLITEM_PRI</td>
<td>—</td>
<td>—</td>
<td>Selected G/L account (key-user custom field)</td>
</tr>
<tr>
<td>ZZ1_CPF_STATUS_PRI</td>
<td>—</td>
<td>—</td>
<td>PR CPF status (key-user custom field)</td>
</tr>
<tr>
<td>ZZ1_EGP_PRI</td>
<td>—</td>
<td>—</td>
<td>e-GP indicator (key-user custom field)</td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 26%" />
<col style="width: 18%" />
<col style="width: 16%" />
<col style="width: 38%" />
</colgroup>
<thead>
<tr>
<th>Object Name:</th>
<th colspan="3">ZMMPURT011 (existing custom parameter table – transaction/layout authorization driver, read by AMDP ZCL_SCMPU_PR_AUTH_SVPB)</th>
</tr>
</thead>
<tbody>
<tr>
<td>Field Name</td>
<td>Data Element</td>
<td>Domain</td>
<td>Description</td>
</tr>
<tr>
<td>PROGNAME</td>
<td>—</td>
<td>—</td>
<td>Program identifier (filtered to 'ZSCMPUR044')</td>
</tr>
<tr>
<td>ZPARAMETER</td>
<td>—</td>
<td>—</td>
<td>Parameter key (USER_AUTH_* → transaction auth; IT_AUTH_* → layout-admin)</td>
</tr>
<tr>
<td>VALUE</td>
<td>—</td>
<td>—</td>
<td>PFCG role pattern (joined to AGR_USERS, * translated to SQL %)</td>
</tr>
<tr>
<td>FROM_DAT</td>
<td>—</td>
<td>—</td>
<td>Validity start date</td>
</tr>
<tr>
<td>TO_DAT</td>
<td>—</td>
<td>—</td>
<td>Validity end date</td>
</tr>
</tbody>
</table>

## New CDS/ADMP/Tables/Structures

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUT001 — PR Block Log</th>
<th colspan="2">Expected Size:</th>
<th colspan="2">TBC (est. &lt; 10,000 records)</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>BANFN</td>
<td>BANFN</td>
<td colspan="2">BANFN</td>
<td colspan="2">Purchase Requisition number</td>
<td>X</td>
</tr>
<tr>
<td>BNFPO</td>
<td>BNFPO</td>
<td colspan="2">BNFPO</td>
<td colspan="2">Purchase Requisition item</td>
<td>X</td>
</tr>
<tr>
<td>ZSEQ</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Sequence number (latest ZSEQ = current block state)</td>
<td>X</td>
</tr>
<tr>
<td>ZBLOCK</td>
<td>—</td>
<td colspan="2">DATS</td>
<td colspan="2">Blocked date</td>
<td></td>
</tr>
<tr>
<td>ZUNBLOCK</td>
<td>—</td>
<td colspan="2">DATS</td>
<td colspan="2">Unblocked date</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUT002 — CPF Master / Status</th>
<th colspan="2">Expected Size:</th>
<th colspan="2">TBC (est. &lt; 10,000 records)</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>ZCPF_NUMBER</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">CPF number</td>
<td>X</td>
</tr>
<tr>
<td>ZCPF_STATUS</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">CPF status</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUT003 — PR ↔︎ CPF Link</th>
<th colspan="2">Expected Size:</th>
<th colspan="2">TBC (est. &lt; 10,000 records)</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>ZPR_NO</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Purchase Requisition number</td>
<td>X</td>
</tr>
<tr>
<td>ZPR_ITEM</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Purchase Requisition item</td>
<td>X</td>
</tr>
<tr>
<td>ZCPF_NUMBER</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">CPF number (max, non-deleted, grouped by PR/item)</td>
<td></td>
</tr>
<tr>
<td>ZCPF_DEL_INDI</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">CPF deletion indicator (rows with 'X' excluded)</td>
<td></td>
</tr>
</tbody>
</table>

Beyond the three tables above, this development creates the full RAP/CDS stack — 41 CDS views plus behaviour definitions, access controls, a metadata extension, a service definition/binding and five ABAP classes. All are new objects in package ZSCM (namespace ZSCMPU\*/ZCL_SCMPU\_\*).

**Interface (basic) layer — over I_PurchaseRequisitionItemAPI01 (EBAN)**

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUI044 — Purchase Requisition Report interface</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS interface view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>PurchaseRequisition</td>
<td>PurchaseRequisition</td>
<td colspan="2">—</td>
<td colspan="2">Purchase requisition number</td>
<td>X</td>
</tr>
<tr>
<td>PurchaseRequisitionItem</td>
<td>PurchaseRequisitionItem</td>
<td colspan="2">—</td>
<td colspan="2">Purchase requisition item number</td>
<td>X</td>
</tr>
<tr>
<td>DocumentType</td>
<td>PurchaseRequisitionType</td>
<td colspan="2">—</td>
<td colspan="2">PR document type</td>
<td></td>
</tr>
<tr>
<td>ShortText</td>
<td>PurchaseRequisitionItemText</td>
<td colspan="2">—</td>
<td colspan="2">Item short text</td>
<td></td>
</tr>
<tr>
<td>Material</td>
<td>Material</td>
<td colspan="2">—</td>
<td colspan="2">Material number</td>
<td></td>
</tr>
<tr>
<td>MaterialGroup</td>
<td>MaterialGroup</td>
<td colspan="2">—</td>
<td colspan="2">Material group</td>
<td></td>
</tr>
<tr>
<td>Plant</td>
<td>Plant</td>
<td colspan="2">—</td>
<td colspan="2">Plant</td>
<td></td>
</tr>
<tr>
<td>PurchasingGroup</td>
<td>PurchasingGroup</td>
<td colspan="2">—</td>
<td colspan="2">Purchasing group</td>
<td></td>
</tr>
<tr>
<td>PurchasingOrganization</td>
<td>PurchasingOrganization</td>
<td colspan="2">—</td>
<td colspan="2">Purchasing organization</td>
<td></td>
</tr>
<tr>
<td>Quantity</td>
<td>RequestedQuantity</td>
<td colspan="2">—</td>
<td colspan="2">Requested quantity (unit BaseUnit)</td>
<td></td>
</tr>
<tr>
<td>BaseUnit</td>
<td>BaseUnit</td>
<td colspan="2">—</td>
<td colspan="2">Base unit of measure</td>
<td></td>
</tr>
<tr>
<td>Price</td>
<td>PurchaseRequisitionPrice</td>
<td colspan="2">—</td>
<td colspan="2">PR price (currency Currency)</td>
<td></td>
</tr>
<tr>
<td>PriceUnit</td>
<td>PurReqnPriceQuantity</td>
<td colspan="2">—</td>
<td colspan="2">Price unit</td>
<td></td>
</tr>
<tr>
<td>Currency</td>
<td>PurReqnItemCurrency</td>
<td colspan="2">—</td>
<td colspan="2">Item currency</td>
<td></td>
</tr>
<tr>
<td>OrderedQuantity</td>
<td>OrderedQuantity</td>
<td colspan="2">—</td>
<td colspan="2">Ordered quantity (unit BaseUnit)</td>
<td></td>
</tr>
<tr>
<td>DeliveryDate</td>
<td>DeliveryDate</td>
<td colspan="2">—</td>
<td colspan="2">Delivery date</td>
<td></td>
</tr>
<tr>
<td>CreationDate</td>
<td>CreationDate</td>
<td colspan="2">—</td>
<td colspan="2">Creation date</td>
<td></td>
</tr>
<tr>
<td>ProcessingStatus</td>
<td>ProcessingStatus</td>
<td colspan="2">—</td>
<td colspan="2">Processing status</td>
<td></td>
</tr>
<tr>
<td>ApprovalStatus</td>
<td>PurReqnReleaseStatus</td>
<td colspan="2">—</td>
<td colspan="2">PR release/approval status</td>
<td></td>
</tr>
<tr>
<td>IsDeleted</td>
<td>IsDeleted</td>
<td colspan="2">—</td>
<td colspan="2">Deletion indicator</td>
<td></td>
</tr>
<tr>
<td>IsClosed</td>
<td>IsClosed</td>
<td colspan="2">—</td>
<td colspan="2">Closed indicator</td>
<td></td>
</tr>
<tr>
<td>Supplier</td>
<td>Supplier</td>
<td colspan="2">—</td>
<td colspan="2">Supplier</td>
<td></td>
</tr>
<tr>
<td>FixedSupplier</td>
<td>FixedSupplier</td>
<td colspan="2">—</td>
<td colspan="2">Fixed supplier</td>
<td></td>
</tr>
<tr>
<td>SupplierMaterialNumber</td>
<td>SupplierMaterialNumber</td>
<td colspan="2">—</td>
<td colspan="2">Supplier material number</td>
<td></td>
</tr>
<tr>
<td>Contract</td>
<td>PurchaseContract</td>
<td colspan="2">—</td>
<td colspan="2">Purchase contract</td>
<td></td>
</tr>
<tr>
<td>ContractItem</td>
<td>PurchaseContractItem</td>
<td colspan="2">—</td>
<td colspan="2">Purchase contract item</td>
<td></td>
</tr>
<tr>
<td>PurchaseOrder</td>
<td>PurchasingDocument</td>
<td colspan="2">—</td>
<td colspan="2">Purchase order number</td>
<td></td>
</tr>
<tr>
<td>PurchaseOrderItem</td>
<td>PurchasingDocumentItem</td>
<td colspan="2">—</td>
<td colspan="2">Purchase order item</td>
<td></td>
</tr>
<tr>
<td>CreatedByUser</td>
<td>CreatedByUser</td>
<td colspan="2">—</td>
<td colspan="2">Created by user</td>
<td></td>
</tr>
<tr>
<td>RequisitionerId</td>
<td>RequisitionerName</td>
<td colspan="2">—</td>
<td colspan="2">Requisitioner ID</td>
<td></td>
</tr>
<tr>
<td>RequirementTracking</td>
<td>RequirementTracking</td>
<td colspan="2">—</td>
<td colspan="2">Requirement tracking number</td>
<td></td>
</tr>
<tr>
<td>MRPController</td>
<td>MRPController</td>
<td colspan="2">—</td>
<td colspan="2">MRP controller</td>
<td></td>
</tr>
<tr>
<td>PlannedDeliveryTime</td>
<td>MaterialPlannedDeliveryDurn</td>
<td colspan="2">—</td>
<td colspan="2">Planned delivery time</td>
<td></td>
</tr>
<tr>
<td>Batch</td>
<td>Batch</td>
<td colspan="2">—</td>
<td colspan="2">Batch</td>
<td></td>
</tr>
<tr>
<td>CompanyCode</td>
<td>CompanyCode</td>
<td colspan="2">—</td>
<td colspan="2">Company code</td>
<td></td>
</tr>
<tr>
<td>StorageLocation</td>
<td>StorageLocation</td>
<td colspan="2">—</td>
<td colspan="2">Storage location</td>
<td></td>
</tr>
<tr>
<td>AccountAssignmentCategory</td>
<td>AccountAssignmentCategory</td>
<td colspan="2">—</td>
<td colspan="2">Account assignment category</td>
<td></td>
</tr>
<tr>
<td>ItemCategory</td>
<td>PurchasingDocumentItemCategory</td>
<td colspan="2">—</td>
<td colspan="2">Item category</td>
<td></td>
</tr>
<tr>
<td>RequisitionDate</td>
<td>PurReqCreationDate</td>
<td colspan="2">—</td>
<td colspan="2">Requisition creation date</td>
<td></td>
</tr>
<tr>
<td>IsPurReqnBlocked</td>
<td>IsPurReqnBlocked</td>
<td colspan="2">—</td>
<td colspan="2">PR blocked indicator</td>
<td></td>
</tr>
<tr>
<td>PurchaseRequisitionReleaseDate</td>
<td>PurchaseRequisitionReleaseDate</td>
<td colspan="2">—</td>
<td colspan="2">PR release date</td>
<td></td>
</tr>
<tr>
<td>FixedInd</td>
<td>PurchaseRequisitionIsFixed</td>
<td colspan="2">—</td>
<td colspan="2">Fixed indicator</td>
<td></td>
</tr>
<tr>
<td>CreationInd</td>
<td>PurReqnOrigin</td>
<td colspan="2">—</td>
<td colspan="2">Creation/origin indicator</td>
<td></td>
</tr>
<tr>
<td>OrderUnit</td>
<td>Apnd.OrderUnit</td>
<td colspan="2">—</td>
<td colspan="2">Order unit (from EBAN append)</td>
<td></td>
</tr>
<tr>
<td>RequisitionerDeptId</td>
<td>ZZ1_dept_PRI</td>
<td colspan="2">—</td>
<td colspan="2">Requisitioner department ID</td>
<td></td>
</tr>
<tr>
<td>BuyerId</td>
<td>ZZ1_buyer_PRI</td>
<td colspan="2">—</td>
<td colspan="2">Buyer ID</td>
<td></td>
</tr>
<tr>
<td>ReferencePrice</td>
<td>Apnd.zzrefprice</td>
<td colspan="2">—</td>
<td colspan="2">Reference price</td>
<td></td>
</tr>
<tr>
<td>SelectedGLAccount</td>
<td>ZZ1_SELECTED_GLITEM_PRI</td>
<td colspan="2">—</td>
<td colspan="2">Selected G/L account</td>
<td></td>
</tr>
<tr>
<td>CostCenterAssetReq</td>
<td>ZZ1_COSTCENTER_PRI</td>
<td colspan="2">—</td>
<td colspan="2">Cost center / asset request</td>
<td></td>
</tr>
<tr>
<td>IsEGP</td>
<td>ZZ1_EGP_PRI</td>
<td colspan="2">—</td>
<td colspan="2">EGP indicator</td>
<td></td>
</tr>
<tr>
<td>EGPProcPlanNo</td>
<td>Apnd.zzplanprojno</td>
<td colspan="2">—</td>
<td colspan="2">EGP procurement plan number</td>
<td></td>
</tr>
<tr>
<td>ItemIndicator</td>
<td>ZZ1_ITEM_IND1_PRI</td>
<td colspan="2">—</td>
<td colspan="2">Item indicator</td>
<td></td>
</tr>
<tr>
<td>PRCPFStatus</td>
<td>ZZ1_CPF_STATUS_PRI</td>
<td colspan="2">—</td>
<td colspan="2">PR CPF status</td>
<td></td>
</tr>
<tr>
<td>SourcingEventNo</td>
<td>Apnd.zgepeventno</td>
<td colspan="2">—</td>
<td colspan="2">Sourcing event number</td>
<td></td>
</tr>
<tr>
<td>IsOpenQuantity</td>
<td>abap.char(1)</td>
<td colspan="2">—</td>
<td colspan="2">'X' when RequestedQuantity &gt; OrderedQuantity (computed)</td>
<td></td>
</tr>
<tr>
<td>TotalValue</td>
<td>abap.dec(23,5)</td>
<td colspan="2">—</td>
<td colspan="2">Computed total value = Qty × Price / PriceUnit (currency Currency)</td>
<td></td>
</tr>
<tr>
<td>PRItemKey</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Concatenated PR + item key (leading zeros stripped)</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUI044_APND — EBAN append/extension fields for the PR interface</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>PurchaseRequisition</td>
<td>banfn</td>
<td colspan="2">—</td>
<td colspan="2">Purchase requisition number</td>
<td>X</td>
</tr>
<tr>
<td>PurchaseRequisitionItem</td>
<td>bnfpo</td>
<td colspan="2">—</td>
<td colspan="2">Purchase requisition item number</td>
<td>X</td>
</tr>
<tr>
<td>zzrefprice</td>
<td>zzrefprice</td>
<td colspan="2">—</td>
<td colspan="2">Reference price</td>
<td></td>
</tr>
<tr>
<td>zgepeventno</td>
<td>zgepeventno</td>
<td colspan="2">—</td>
<td colspan="2">GEP sourcing event number</td>
<td></td>
</tr>
<tr>
<td>zzplanprojno</td>
<td>zzplanprojno</td>
<td colspan="2">—</td>
<td colspan="2">Plan project number</td>
<td></td>
</tr>
<tr>
<td>OrderUnit</td>
<td>bmein</td>
<td colspan="2">—</td>
<td colspan="2">Order unit of measure</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUI044_AUTH_SVPB — PR transaction/layout authorization check</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS table function</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>Client</td>
<td>abap.clnt</td>
<td colspan="2">—</td>
<td colspan="2">Client</td>
<td>X</td>
</tr>
<tr>
<td>Uname</td>
<td>syuname</td>
<td colspan="2">—</td>
<td colspan="2">User name</td>
<td>X</td>
</tr>
<tr>
<td>IsAuthorized</td>
<td>abap.char(1)</td>
<td colspan="2">—</td>
<td colspan="2">'X' = user holds a ZPARAMETER 'USER_AUTH_%' role (may use the transaction)</td>
<td></td>
</tr>
<tr>
<td>IsLayoutAdmin</td>
<td>abap.char(1)</td>
<td colspan="2">—</td>
<td colspan="2">'X' = user holds a ZPARAMETER 'IT_AUTH_%' role (may amend the standard layout)</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUI044_FAPD — PR final-approval date</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS interface view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>PurchaseRequisition</td>
<td>substring(tabkey,4,10)</td>
<td colspan="2">—</td>
<td colspan="2">PR number parsed from change-doc table key</td>
<td>X</td>
</tr>
<tr>
<td>PurchaseRequisitionItem</td>
<td>substring(tabkey,14,5)</td>
<td colspan="2">—</td>
<td colspan="2">PR item parsed from change-doc table key</td>
<td>X</td>
</tr>
<tr>
<td>ChangeNumber</td>
<td>changenr</td>
<td colspan="2">—</td>
<td colspan="2">Change document number</td>
<td>X</td>
</tr>
<tr>
<td>ApprovedDate</td>
<td>udate</td>
<td colspan="2">—</td>
<td colspan="2">Approval date (status change to '05')</td>
<td></td>
</tr>
<tr>
<td>ApprovedTime</td>
<td>utime</td>
<td colspan="2">—</td>
<td colspan="2">Approval time</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUI044_OPA — PR account-assignment operation/activity</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS interface view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>PurchaseRequisition</td>
<td>PurchaseRequisition</td>
<td colspan="2">—</td>
<td colspan="2">Purchase requisition number</td>
<td>X</td>
</tr>
<tr>
<td>PurchaseRequisitionItem</td>
<td>PurchaseRequisitionItem</td>
<td colspan="2">—</td>
<td colspan="2">Purchase requisition item number</td>
<td>X</td>
</tr>
<tr>
<td>PurchaseReqnAcctAssgmtNumber</td>
<td>PurchaseReqnAcctAssgmtNumber</td>
<td colspan="2">—</td>
<td colspan="2">Account assignment number</td>
<td>X</td>
</tr>
<tr>
<td>OperationActivity</td>
<td>ExtNetworkActivityForPurg</td>
<td colspan="2">—</td>
<td colspan="2">External network activity for purchasing</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUI044_T163Y — PR item-category text</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS interface view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>ExternalItemCategory</td>
<td>epstp</td>
<td colspan="2">—</td>
<td colspan="2">External item category</td>
<td>X</td>
</tr>
<tr>
<td>InternalItemCategory</td>
<td>pstyp</td>
<td colspan="2">—</td>
<td colspan="2">Internal item category</td>
<td></td>
</tr>
<tr>
<td>ItemCategoryText</td>
<td>ptext</td>
<td colspan="2">—</td>
<td colspan="2">Item category text</td>
<td></td>
</tr>
<tr>
<td>Language</td>
<td>spras</td>
<td colspan="2">—</td>
<td colspan="2">Language key (hidden)</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUI044_ZSCMPUT001 — Helper view over PR block/unblock log</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS interface view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>BlockedDate</td>
<td>zblock</td>
<td colspan="2">—</td>
<td colspan="2">Blocked date</td>
<td></td>
</tr>
<tr>
<td>PRNo</td>
<td>banfn</td>
<td colspan="2">—</td>
<td colspan="2">Purchase requisition number</td>
<td></td>
</tr>
<tr>
<td>PRItem</td>
<td>bnfpo</td>
<td colspan="2">—</td>
<td colspan="2">Purchase requisition item number</td>
<td></td>
</tr>
<tr>
<td>Seq</td>
<td>zseq</td>
<td colspan="2">—</td>
<td colspan="2">Sequence number</td>
<td></td>
</tr>
<tr>
<td>UnblockedDate</td>
<td>zunblock</td>
<td colspan="2">—</td>
<td colspan="2">Unblocked date</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUI044_ZSCMPUT002 — Helper view over CPF status</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS interface view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>CPFNo</td>
<td>zcpf_number</td>
<td colspan="2">—</td>
<td colspan="2">CPF number</td>
<td>X</td>
</tr>
<tr>
<td>CPFStatus</td>
<td>zcpf_status</td>
<td colspan="2">—</td>
<td colspan="2">CPF status</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUI044_ZSCMPUT003 — Helper view over PR-to-CPF link</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS interface view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>PRNo</td>
<td>zpr_no</td>
<td colspan="2">—</td>
<td colspan="2">Purchase requisition number</td>
<td>X</td>
</tr>
<tr>
<td>PRItem</td>
<td>zpr_item</td>
<td colspan="2">—</td>
<td colspan="2">Purchase requisition item number</td>
<td>X</td>
</tr>
<tr>
<td>CPFNo</td>
<td>max(zcpf_number)</td>
<td colspan="2">—</td>
<td colspan="2">Latest (max) CPF number for the PR item</td>
<td></td>
</tr>
</tbody>
</table>

**Root (enrichment) layer — ZSCMPUR044 and its helper views**

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUR044 — PR Report enrichment root</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS root view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>PurchaseRequisition</td>
<td>Base.PurchaseRequisition</td>
<td colspan="2">—</td>
<td colspan="2">Purchase requisition number</td>
<td>X</td>
</tr>
<tr>
<td>PurchaseRequisitionItem</td>
<td>Base.PurchaseRequisitionItem</td>
<td colspan="2">—</td>
<td colspan="2">Purchase requisition item number</td>
<td>X</td>
</tr>
<tr>
<td>ShortText</td>
<td>Base.ShortText</td>
<td colspan="2">—</td>
<td colspan="2">Item short text</td>
<td></td>
</tr>
<tr>
<td>Material</td>
<td>Base.Material</td>
<td colspan="2">—</td>
<td colspan="2">Material number</td>
<td></td>
</tr>
<tr>
<td>Plant</td>
<td>Base.Plant</td>
<td colspan="2">—</td>
<td colspan="2">Plant</td>
<td></td>
</tr>
<tr>
<td>PurchasingOrganization</td>
<td>Base.PurchasingOrganization</td>
<td colspan="2">—</td>
<td colspan="2">Purchasing organization</td>
<td></td>
</tr>
<tr>
<td>Quantity</td>
<td>abap.int4</td>
<td colspan="2">—</td>
<td colspan="2">Requisition quantity (cast to integer)</td>
<td></td>
</tr>
<tr>
<td>BaseUnit</td>
<td>Base.BaseUnit</td>
<td colspan="2">—</td>
<td colspan="2">Base unit of measure</td>
<td></td>
</tr>
<tr>
<td>Price</td>
<td>abap.dec(13,2)</td>
<td colspan="2">—</td>
<td colspan="2">Item price (cast)</td>
<td></td>
</tr>
<tr>
<td>PriceUnit</td>
<td>Base.PriceUnit</td>
<td colspan="2">—</td>
<td colspan="2">Price unit</td>
<td></td>
</tr>
<tr>
<td>Currency</td>
<td>Base.Currency</td>
<td colspan="2">—</td>
<td colspan="2">Document currency</td>
<td></td>
</tr>
<tr>
<td>OrderedQuantity</td>
<td>abap.int4</td>
<td colspan="2">—</td>
<td colspan="2">Ordered quantity (cast to integer)</td>
<td></td>
</tr>
<tr>
<td>DeliveryDate</td>
<td>Base.DeliveryDate</td>
<td colspan="2">—</td>
<td colspan="2">Delivery date</td>
<td></td>
</tr>
<tr>
<td>CreationDate</td>
<td>Base.CreationDate</td>
<td colspan="2">—</td>
<td colspan="2">Creation date</td>
<td></td>
</tr>
<tr>
<td>ProcessingStatus</td>
<td>Base.ProcessingStatus</td>
<td colspan="2">—</td>
<td colspan="2">Processing status</td>
<td></td>
</tr>
<tr>
<td>IsDeleted</td>
<td>abap_boolean</td>
<td colspan="2">—</td>
<td colspan="2">Deletion indicator (cast to boolean)</td>
<td></td>
</tr>
<tr>
<td>IsClosed</td>
<td>Base.IsClosed</td>
<td colspan="2">—</td>
<td colspan="2">Closed indicator</td>
<td></td>
</tr>
<tr>
<td>Supplier</td>
<td>Base.Supplier</td>
<td colspan="2">—</td>
<td colspan="2">Desired supplier</td>
<td></td>
</tr>
<tr>
<td>FixedSupplier</td>
<td>Base.FixedSupplier</td>
<td colspan="2">—</td>
<td colspan="2">Fixed supplier</td>
<td></td>
</tr>
<tr>
<td>SupplierMaterialNumber</td>
<td>Base.SupplierMaterialNumber</td>
<td colspan="2">—</td>
<td colspan="2">Supplier material number</td>
<td></td>
</tr>
<tr>
<td>Contract</td>
<td>Base.Contract</td>
<td colspan="2">—</td>
<td colspan="2">Outline agreement / contract</td>
<td></td>
</tr>
<tr>
<td>ContractItem</td>
<td>Base.ContractItem</td>
<td colspan="2">—</td>
<td colspan="2">Contract item</td>
<td></td>
</tr>
<tr>
<td>PurchaseOrder</td>
<td>Base.PurchaseOrder</td>
<td colspan="2">—</td>
<td colspan="2">Purchase order number</td>
<td></td>
</tr>
<tr>
<td>PurchaseOrderItem</td>
<td>Base.PurchaseOrderItem</td>
<td colspan="2">—</td>
<td colspan="2">Purchase order item</td>
<td></td>
</tr>
<tr>
<td>CreatedByUser</td>
<td>Base.CreatedByUser</td>
<td colspan="2">—</td>
<td colspan="2">Created-by user ID</td>
<td></td>
</tr>
<tr>
<td>RequisitionerId</td>
<td>Base.RequisitionerId</td>
<td colspan="2">—</td>
<td colspan="2">Requisitioner ID</td>
<td></td>
</tr>
<tr>
<td>RequirementTracking</td>
<td>Base.RequirementTracking</td>
<td colspan="2">—</td>
<td colspan="2">Requirement tracking number</td>
<td></td>
</tr>
<tr>
<td>MRPController</td>
<td>Base.MRPController</td>
<td colspan="2">—</td>
<td colspan="2">MRP controller</td>
<td></td>
</tr>
<tr>
<td>PlannedDeliveryTime</td>
<td>Base.PlannedDeliveryTime</td>
<td colspan="2">—</td>
<td colspan="2">Planned delivery time</td>
<td></td>
</tr>
<tr>
<td>Batch</td>
<td>Base.Batch</td>
<td colspan="2">—</td>
<td colspan="2">Batch number</td>
<td></td>
</tr>
<tr>
<td>CompanyCode</td>
<td>Base.CompanyCode</td>
<td colspan="2">—</td>
<td colspan="2">Company code</td>
<td></td>
</tr>
<tr>
<td>StorageLocation</td>
<td>Base.StorageLocation</td>
<td colspan="2">—</td>
<td colspan="2">Storage location</td>
<td></td>
</tr>
<tr>
<td>AccountAssignmentCategory</td>
<td>Base.AccountAssignmentCategory</td>
<td colspan="2">—</td>
<td colspan="2">Account assignment category</td>
<td></td>
</tr>
<tr>
<td>ItemCategoryText</td>
<td>catText.ItemCategoryText</td>
<td colspan="2">—</td>
<td colspan="2">Item category text</td>
<td></td>
</tr>
<tr>
<td>ItemCategory</td>
<td>catText.ExternalItemCategory</td>
<td colspan="2">—</td>
<td colspan="2">External item category</td>
<td></td>
</tr>
<tr>
<td>RequisitionDate</td>
<td>Base.RequisitionDate</td>
<td colspan="2">—</td>
<td colspan="2">Requisition date</td>
<td></td>
</tr>
<tr>
<td>IsPurReqnBlocked</td>
<td>Base.IsPurReqnBlocked</td>
<td colspan="2">—</td>
<td colspan="2">PR blocked indicator</td>
<td></td>
</tr>
<tr>
<td>PurchaseRequisitionReleaseDate</td>
<td>Base.PurchaseRequisitionReleaseDate</td>
<td colspan="2">—</td>
<td colspan="2">PR release date</td>
<td></td>
</tr>
<tr>
<td>BuyerId</td>
<td>Base.BuyerId</td>
<td colspan="2">—</td>
<td colspan="2">Buyer ID</td>
<td></td>
</tr>
<tr>
<td>ReferencePrice</td>
<td>Base.ReferencePrice</td>
<td colspan="2">—</td>
<td colspan="2">Reference price</td>
<td></td>
</tr>
<tr>
<td>CostCenterAssetReq</td>
<td>Base.CostCenterAssetReq</td>
<td colspan="2">—</td>
<td colspan="2">Cost center / asset requirement</td>
<td></td>
</tr>
<tr>
<td>IsEGP</td>
<td>Base.IsEGP</td>
<td colspan="2">—</td>
<td colspan="2">e-GP indicator</td>
<td></td>
</tr>
<tr>
<td>EGPProcPlanNo</td>
<td>Base.EGPProcPlanNo</td>
<td colspan="2">—</td>
<td colspan="2">e-GP procurement plan number</td>
<td></td>
</tr>
<tr>
<td>ItemIndicator</td>
<td>Base.ItemIndicator</td>
<td colspan="2">—</td>
<td colspan="2">Item indicator</td>
<td></td>
</tr>
<tr>
<td>PRCPFStatus</td>
<td>Base.PRCPFStatus</td>
<td colspan="2">—</td>
<td colspan="2">PR CPF status</td>
<td></td>
</tr>
<tr>
<td>IsOpenQuantity</td>
<td>abap_boolean</td>
<td colspan="2">—</td>
<td colspan="2">Open quantity indicator (cast to boolean)</td>
<td></td>
</tr>
<tr>
<td>IsOpenQuantityText</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Yes/No/All text derived from IsOpenQuantity</td>
<td></td>
</tr>
<tr>
<td>ExtProcRefDoc</td>
<td>Extra.ExtProcRefDoc</td>
<td colspan="2">—</td>
<td colspan="2">External procurement reference document</td>
<td></td>
</tr>
<tr>
<td>ExtProcRefItem</td>
<td>Extra.ExtProcRefItem</td>
<td colspan="2">—</td>
<td colspan="2">External procurement reference item</td>
<td></td>
</tr>
<tr>
<td>FixedInd</td>
<td>Base.FixedInd</td>
<td colspan="2">—</td>
<td colspan="2">Fixed indicator</td>
<td></td>
</tr>
<tr>
<td>CreationInd</td>
<td>Base.CreationInd</td>
<td colspan="2">—</td>
<td colspan="2">Creation indicator</td>
<td></td>
</tr>
<tr>
<td>OrderUnit</td>
<td>Base.OrderUnit</td>
<td colspan="2">—</td>
<td colspan="2">Order unit</td>
<td></td>
</tr>
<tr>
<td>SourcingEventNo</td>
<td>Base.SourcingEventNo</td>
<td colspan="2">—</td>
<td colspan="2">Sourcing event number</td>
<td></td>
</tr>
<tr>
<td>BuyerName</td>
<td>BuyerUser.FullName</td>
<td colspan="2">—</td>
<td colspan="2">Buyer full name</td>
<td></td>
</tr>
<tr>
<td>RequisitionerName</td>
<td>RequisitionerUser.FullName</td>
<td colspan="2">—</td>
<td colspan="2">Requisitioner full name</td>
<td></td>
</tr>
<tr>
<td>CreatedByName</td>
<td>CreatedByUser.FullName</td>
<td colspan="2">—</td>
<td colspan="2">Created-by full name</td>
<td></td>
</tr>
<tr>
<td>TotalValue</td>
<td>Base.TotalValue</td>
<td colspan="2">—</td>
<td colspan="2">Total value (currency = Currency)</td>
<td></td>
</tr>
<tr>
<td>PRItemKey</td>
<td>Base.PRItemKey</td>
<td colspan="2">—</td>
<td colspan="2">Concatenated PR item key</td>
<td></td>
</tr>
<tr>
<td>GoodsRecipient</td>
<td>PRAcc.GoodsRecipientName</td>
<td colspan="2">—</td>
<td colspan="2">Goods recipient name</td>
<td></td>
</tr>
<tr>
<td>UnloadingPoint</td>
<td>PRAcc.UnloadingPointName</td>
<td colspan="2">—</td>
<td colspan="2">Unloading point name</td>
<td></td>
</tr>
<tr>
<td>Asset</td>
<td>PRAcc.MasterFixedAsset</td>
<td colspan="2">—</td>
<td colspan="2">Master fixed asset</td>
<td></td>
</tr>
<tr>
<td>CostCenter</td>
<td>PRAcc.CostCenter</td>
<td colspan="2">—</td>
<td colspan="2">Cost center</td>
<td></td>
</tr>
<tr>
<td>Network</td>
<td>PRAcc.ProjectNetwork</td>
<td colspan="2">—</td>
<td colspan="2">Project network</td>
<td></td>
</tr>
<tr>
<td>OrderID</td>
<td>PRAcc.OrderID</td>
<td colspan="2">—</td>
<td colspan="2">Internal order ID</td>
<td></td>
</tr>
<tr>
<td>WBSNumber</td>
<td>PRAcc.WBSElementExternalID_2</td>
<td colspan="2">—</td>
<td colspan="2">WBS element external ID</td>
<td></td>
</tr>
<tr>
<td>GLAccountFromAcc</td>
<td>PRAcc.GLAccount</td>
<td colspan="2">—</td>
<td colspan="2">G/L account from account assignment</td>
<td></td>
</tr>
<tr>
<td>NetworkActivityInternalID</td>
<td>PRAcc.NetworkActivityInternalID</td>
<td colspan="2">—</td>
<td colspan="2">Network activity internal ID</td>
<td></td>
</tr>
<tr>
<td>OperationActivity</td>
<td>OpAct.OperationActivity</td>
<td colspan="2">—</td>
<td colspan="2">External operation/activity</td>
<td></td>
</tr>
<tr>
<td>DesiredVendorName</td>
<td>DesiredVendorBP.BusinessPartnerName</td>
<td colspan="2">—</td>
<td colspan="2">Desired vendor name</td>
<td></td>
</tr>
<tr>
<td>FixedVendorName</td>
<td>FixedVendorBP.BusinessPartnerName</td>
<td colspan="2">—</td>
<td colspan="2">Fixed vendor name</td>
<td></td>
</tr>
<tr>
<td>ReqUrgency</td>
<td>Extra.ReqUrgency</td>
<td colspan="2">—</td>
<td colspan="2">Requisition urgency</td>
<td></td>
</tr>
<tr>
<td>ManufacturerID</td>
<td>Extra.ManufacturerID</td>
<td colspan="2">—</td>
<td colspan="2">Manufacturer ID</td>
<td></td>
</tr>
<tr>
<td>ManufacturerName</td>
<td>Extra.ManufacturerName</td>
<td colspan="2">—</td>
<td colspan="2">Manufacturer name</td>
<td></td>
</tr>
<tr>
<td>PartNumber</td>
<td>Extra.PartNumber</td>
<td colspan="2">—</td>
<td colspan="2">Manufacturer part number</td>
<td></td>
</tr>
<tr>
<td>Priority</td>
<td>Extra.Priority</td>
<td colspan="2">—</td>
<td colspan="2">Priority</td>
<td></td>
</tr>
<tr>
<td>BlockingText</td>
<td>Extra.BlockingText</td>
<td colspan="2">—</td>
<td colspan="2">Blocking text</td>
<td></td>
</tr>
<tr>
<td>MPNMaterial</td>
<td>Extra.MPNMaterial</td>
<td colspan="2">—</td>
<td colspan="2">MPN material</td>
<td></td>
</tr>
<tr>
<td>ValuationType</td>
<td>Extra.ValuationType</td>
<td colspan="2">—</td>
<td colspan="2">Valuation type</td>
<td></td>
</tr>
<tr>
<td>PurchaseOrderDate</td>
<td>Extra.PurchaseOrderDate</td>
<td colspan="2">—</td>
<td colspan="2">Purchase order date</td>
<td></td>
</tr>
<tr>
<td>RelatedID</td>
<td>ContractHdr.ZRELATED_ID</td>
<td colspan="2">—</td>
<td colspan="2">Related ID from contract header</td>
<td></td>
</tr>
<tr>
<td>LastPODocumentDate</td>
<td>LastPO.LastPODocumentDate</td>
<td colspan="2">—</td>
<td colspan="2">Last PO document date</td>
<td></td>
</tr>
<tr>
<td>LastPurchaseOrder</td>
<td>LastPO.LastPurchaseOrder</td>
<td colspan="2">—</td>
<td colspan="2">Last purchase order number</td>
<td></td>
</tr>
<tr>
<td>LastPurchaseOrderItem</td>
<td>LastPO.LastPurchaseOrderItem</td>
<td colspan="2">—</td>
<td colspan="2">Last purchase order item</td>
<td></td>
</tr>
<tr>
<td>LastSupplierID</td>
<td>LastPO.LastSupplierID</td>
<td colspan="2">—</td>
<td colspan="2">Last supplier ID</td>
<td></td>
</tr>
<tr>
<td>LastSupplierName</td>
<td>LastPO.LastSupplierName</td>
<td colspan="2">—</td>
<td colspan="2">Last supplier name</td>
<td></td>
</tr>
<tr>
<td>LastUnitPrice</td>
<td>abap.dec(13,2)</td>
<td colspan="2">—</td>
<td colspan="2">Last unit price (cast)</td>
<td></td>
</tr>
<tr>
<td>LastCurrency</td>
<td>LastPO.LastCurrency</td>
<td colspan="2">—</td>
<td colspan="2">Last PO currency</td>
<td></td>
</tr>
<tr>
<td>PRFinalApprovedDate</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Final approved date (when status '05', else initial date)</td>
<td></td>
</tr>
<tr>
<td>UsdCurrency</td>
<td>abap.cuky(5)</td>
<td colspan="2">—</td>
<td colspan="2">Literal 'USD' currency key</td>
<td></td>
</tr>
<tr>
<td>TotalValueUSD</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Total value in USD (direct if USD, else currency_conversion at requisition date)</td>
<td></td>
</tr>
<tr>
<td>BlockedUnblockedDate</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Blocked/unblocked date derived from BlockLog</td>
<td></td>
</tr>
<tr>
<td>CPFNumber</td>
<td>PUT003.CPFNo</td>
<td colspan="2">—</td>
<td colspan="2">CPF number</td>
<td></td>
</tr>
<tr>
<td>CPFStatus</td>
<td>PUT002.CPFStatus</td>
<td colspan="2">—</td>
<td colspan="2">CPF status</td>
<td></td>
</tr>
<tr>
<td>criticality</td>
<td>abap.int1</td>
<td colspan="2">—</td>
<td colspan="2">Literal criticality value (1)</td>
<td></td>
</tr>
<tr>
<td>DesiredVendorDisplay</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Display-ready desired vendor (case)</td>
<td></td>
</tr>
<tr>
<td>FixedVendorDisplay</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Display-ready fixed vendor (case)</td>
<td></td>
</tr>
<tr>
<td>DocumentType</td>
<td>Base.DocumentType</td>
<td colspan="2">—</td>
<td colspan="2">Purchasing document type</td>
<td></td>
</tr>
<tr>
<td>DocumentTypeText</td>
<td>DocTypeText.PurchasingDocumentTypeName</td>
<td colspan="2">—</td>
<td colspan="2">Document type text</td>
<td></td>
</tr>
<tr>
<td>DocumentTypeDisplay</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Key:text display of document type (case)</td>
<td></td>
</tr>
<tr>
<td>MaterialGroup</td>
<td>Base.MaterialGroup</td>
<td colspan="2">—</td>
<td colspan="2">Material group</td>
<td></td>
</tr>
<tr>
<td>MaterialGroupText</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Material group with product group name (concat)</td>
<td></td>
</tr>
<tr>
<td>MaterialGroupDisplay</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Key:text display of material group (case)</td>
<td></td>
</tr>
<tr>
<td>PurchasingGroup</td>
<td>Base.PurchasingGroup</td>
<td colspan="2">—</td>
<td colspan="2">Purchasing group</td>
<td></td>
</tr>
<tr>
<td>PurchasingGroupText</td>
<td>PurchGroup.PurchasingGroupName</td>
<td colspan="2">—</td>
<td colspan="2">Purchasing group text</td>
<td></td>
</tr>
<tr>
<td>PurchasingGroupDisplay</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Key:text display of purchasing group (case)</td>
<td></td>
</tr>
<tr>
<td>ApprovalStatus</td>
<td>Base.ApprovalStatus</td>
<td colspan="2">—</td>
<td colspan="2">Approval status</td>
<td></td>
</tr>
<tr>
<td>ApprovalStatusText</td>
<td>ApprovalStatusText.text</td>
<td colspan="2">BANPR</td>
<td colspan="2">Approval status text</td>
<td></td>
</tr>
<tr>
<td>ApprovalStatusDisplay</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Key:text display of approval status (case)</td>
<td></td>
</tr>
<tr>
<td>SelectedGLAccount</td>
<td>Base.SelectedGLAccount</td>
<td colspan="2">—</td>
<td colspan="2">Selected G/L account</td>
<td></td>
</tr>
<tr>
<td>SelectedGLAccountText</td>
<td>GLText.GLAccountName</td>
<td colspan="2">—</td>
<td colspan="2">Selected G/L account short text</td>
<td></td>
</tr>
<tr>
<td>SelectedGLAccountDisplay</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Key:text display of selected G/L account (case)</td>
<td></td>
</tr>
<tr>
<td>BlockingIndicator</td>
<td>Extra.BlockingIndicator</td>
<td colspan="2">—</td>
<td colspan="2">Blocking indicator</td>
<td></td>
</tr>
<tr>
<td>BlockingIndicatorText</td>
<td>Extra.BlockingIndicatorText</td>
<td colspan="2">—</td>
<td colspan="2">Blocking indicator text</td>
<td></td>
</tr>
<tr>
<td>BlockingIndicatorDisplay</td>
<td>Extra.BlockingIndicatorDisplay</td>
<td colspan="2">—</td>
<td colspan="2">Blocking indicator key:text display</td>
<td></td>
</tr>
<tr>
<td>RequisitionerDeptId</td>
<td>Base.RequisitionerDeptId</td>
<td colspan="2">—</td>
<td colspan="2">Requisitioner department ID</td>
<td></td>
</tr>
<tr>
<td>RequisitionerDepartmentText</td>
<td>DeptText.DepartmentShortText</td>
<td colspan="2">—</td>
<td colspan="2">Requisitioner department text</td>
<td></td>
</tr>
<tr>
<td>RequisitionerDepartmentDisplay</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Key:text display of requisitioner department (case)</td>
<td></td>
</tr>
<tr>
<td>DeliveryDateDisplay</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Delivery date formatted dd.mm.yyyy</td>
<td></td>
</tr>
<tr>
<td>RequisitionDateDisplay</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Requisition date formatted dd.mm.yyyy</td>
<td></td>
</tr>
<tr>
<td>PurchaseOrderDateDisplay</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Purchase order date formatted dd.mm.yyyy</td>
<td></td>
</tr>
<tr>
<td>PRFinalApprovedDateDisplay</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Final approved date formatted dd.mm.yyyy</td>
<td></td>
</tr>
<tr>
<td>LastPODocumentDateDisplay</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Last PO document date formatted dd.mm.yyyy</td>
<td></td>
</tr>
<tr>
<td>CreationDateDisplay</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Creation date formatted dd.mm.yyyy</td>
<td></td>
</tr>
<tr>
<td>BlockedUnblockedDateDisplay</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Blocked/unblocked date formatted dd.mm.yyyy</td>
<td></td>
</tr>
<tr>
<td>PurReqnReleaseDateDisplay</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">PR release date formatted dd.mm.yyyy</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUR044_ACC — First</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>PurchaseRequisition</td>
<td>PurchaseRequisition</td>
<td colspan="2">—</td>
<td colspan="2">Purchase requisition number</td>
<td>X</td>
</tr>
<tr>
<td>PurchaseRequisitionItem</td>
<td>PurchaseRequisitionItem</td>
<td colspan="2">—</td>
<td colspan="2">Purchase requisition item number</td>
<td>X</td>
</tr>
<tr>
<td>PurchaseReqnAcctAssgmtNumber</td>
<td>min(PurchaseReqnAcctAssgmtNumber)</td>
<td colspan="2">—</td>
<td colspan="2">Lowest account assignment number for the item</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUR044_ADRP — Latest name-record date per person number</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>persnumber</td>
<td>persnumber</td>
<td colspan="2">—</td>
<td colspan="2">Person number</td>
<td>X</td>
</tr>
<tr>
<td>DateFrom</td>
<td>max(date_from)</td>
<td colspan="2">—</td>
<td colspan="2">Latest valid-from date of the default name record</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUR044_AUTH_RESULT — Result structure for the public-variant authorizatio…</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS abstract entity</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>CanSeePublicVariant</td>
<td>abap_boolean</td>
<td colspan="2">—</td>
<td colspan="2">Flag whether the user may see the public variant</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUR044_DPT — Department</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>DepartmentID</td>
<td>Org.objid</td>
<td colspan="2">—</td>
<td colspan="2">Department (org unit) object ID, raw NUMC8</td>
<td>X</td>
</tr>
<tr>
<td>DepartmentShortText</td>
<td>Org.short</td>
<td colspan="2">—</td>
<td colspan="2">Department short text</td>
<td></td>
</tr>
<tr>
<td>DepartmentName</td>
<td>Org.stext</td>
<td colspan="2">—</td>
<td colspan="2">Department name</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUR044_EXT — Extra PR fields</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>PurchaseRequisition</td>
<td>PR.banfn</td>
<td colspan="2">—</td>
<td colspan="2">Purchase requisition number</td>
<td>X</td>
</tr>
<tr>
<td>PurchaseRequisitionItem</td>
<td>PR.bnfpo</td>
<td colspan="2">—</td>
<td colspan="2">Purchase requisition item number</td>
<td>X</td>
</tr>
<tr>
<td>ManufacturerID</td>
<td>PR.mfrnr</td>
<td colspan="2">—</td>
<td colspan="2">Manufacturer (business partner) ID</td>
<td></td>
</tr>
<tr>
<td>ReqUrgency</td>
<td>PR.prio_urg</td>
<td colspan="2">—</td>
<td colspan="2">Requirement urgency</td>
<td></td>
</tr>
<tr>
<td>ExtProcRefDoc</td>
<td>PR.eprefdoc</td>
<td colspan="2">—</td>
<td colspan="2">External procurement reference document</td>
<td></td>
</tr>
<tr>
<td>ExtProcRefItem</td>
<td>PR.eprefitm</td>
<td colspan="2">—</td>
<td colspan="2">External procurement reference item</td>
<td></td>
</tr>
<tr>
<td>PartNumber</td>
<td>PR.mfrpn</td>
<td colspan="2">—</td>
<td colspan="2">Manufacturer part number</td>
<td></td>
</tr>
<tr>
<td>Priority</td>
<td>PR.prio_req</td>
<td colspan="2">—</td>
<td colspan="2">Requirement priority</td>
<td></td>
</tr>
<tr>
<td>BlockingText</td>
<td>PR.blckt</td>
<td colspan="2">—</td>
<td colspan="2">Blocking text</td>
<td></td>
</tr>
<tr>
<td>MPNMaterial</td>
<td>PR.ematn</td>
<td colspan="2">—</td>
<td colspan="2">MPN material number</td>
<td></td>
</tr>
<tr>
<td>ValuationType</td>
<td>PR.bwtar</td>
<td colspan="2">—</td>
<td colspan="2">Valuation type</td>
<td></td>
</tr>
<tr>
<td>PurchaseOrderDate</td>
<td>PR.bedat</td>
<td colspan="2">—</td>
<td colspan="2">Purchase order / document date</td>
<td></td>
</tr>
<tr>
<td>ManufacturerName</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Manufacturer name (case over BP name / mfrnr)</td>
<td></td>
</tr>
<tr>
<td>BlockingIndicator</td>
<td>PR.blckd</td>
<td colspan="2">—</td>
<td colspan="2">Blocking indicator</td>
<td></td>
</tr>
<tr>
<td>BlockingIndicatorText</td>
<td>BlockText.ddtext</td>
<td colspan="2">—</td>
<td colspan="2">Blocking indicator text (domain BLCKD, EN)</td>
<td></td>
</tr>
<tr>
<td>BlockingIndicatorDisplay</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Key:text display of blocking indicator (case)</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUR044_FAPD — Final approved date per PR item</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>PurchaseRequisition</td>
<td>PurchaseRequisition</td>
<td colspan="2">—</td>
<td colspan="2">Purchase requisition number</td>
<td>X</td>
</tr>
<tr>
<td>PurchaseRequisitionItem</td>
<td>PurchaseRequisitionItem</td>
<td colspan="2">—</td>
<td colspan="2">Purchase requisition item number</td>
<td>X</td>
</tr>
<tr>
<td>PRFinalApprovedDate</td>
<td>max(ApprovedDate)</td>
<td colspan="2">—</td>
<td colspan="2">Latest final approval date for the item</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUR044_LBLG — Latest</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>PRNo</td>
<td>Log.PRNo</td>
<td colspan="2">—</td>
<td colspan="2">Purchase requisition number</td>
<td>X</td>
</tr>
<tr>
<td>PRItem</td>
<td>Log.PRItem</td>
<td colspan="2">—</td>
<td colspan="2">Purchase requisition item</td>
<td>X</td>
</tr>
<tr>
<td>BlockedDate</td>
<td>abap.dats</td>
<td colspan="2">—</td>
<td colspan="2">Blocked date; blank/zero normalized to '00000000' via CASE</td>
<td></td>
</tr>
<tr>
<td>UnblockedDate</td>
<td>abap.dats</td>
<td colspan="2">—</td>
<td colspan="2">Unblocked date; blank/zero normalized to '00000000' via CASE</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUR044_LBLG_MSQ — Maximum sequence number per PR item in the block log</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>PRNo</td>
<td>PRNo</td>
<td colspan="2">—</td>
<td colspan="2">Purchase requisition number</td>
<td>X</td>
</tr>
<tr>
<td>PRItem</td>
<td>PRItem</td>
<td colspan="2">—</td>
<td colspan="2">Purchase requisition item</td>
<td>X</td>
</tr>
<tr>
<td>MaxSeq</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Maximum sequence number per PR item (MAX aggregate)</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUR044_LPOD — Latest PO detail per material</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>Material</td>
<td>POItm.Material</td>
<td colspan="2">—</td>
<td colspan="2">Material number</td>
<td>X</td>
</tr>
<tr>
<td>LastPurchaseOrderItem</td>
<td>POItm.PurchaseOrderItem</td>
<td colspan="2">—</td>
<td colspan="2">Latest purchase order item</td>
<td></td>
</tr>
<tr>
<td>LastPurchaseOrder</td>
<td>POHdr.PurchaseOrder</td>
<td colspan="2">—</td>
<td colspan="2">Latest purchase order number</td>
<td></td>
</tr>
<tr>
<td>LastPODocumentDate</td>
<td>POHdr.PurchaseOrderDate</td>
<td colspan="2">—</td>
<td colspan="2">Latest PO document date</td>
<td></td>
</tr>
<tr>
<td>LastSupplierID</td>
<td>POHdr.Supplier</td>
<td colspan="2">—</td>
<td colspan="2">Latest supplier/vendor ID</td>
<td></td>
</tr>
<tr>
<td>LastSupplierName</td>
<td>BP.BusinessPartnerFullName</td>
<td colspan="2">—</td>
<td colspan="2">Latest supplier full name</td>
<td></td>
</tr>
<tr>
<td>LastUnitPrice</td>
<td>POItm.NetPriceAmount</td>
<td colspan="2">—</td>
<td colspan="2">Latest net unit price (currency: LastCurrency)</td>
<td></td>
</tr>
<tr>
<td>LastCurrency</td>
<td>POHdr.DocumentCurrency</td>
<td colspan="2">—</td>
<td colspan="2">Document currency of latest PO</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUR044_LPOITM — Latest PO item per material</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>Material</td>
<td>POItm.Material</td>
<td colspan="2">—</td>
<td colspan="2">Material number</td>
<td>X</td>
</tr>
<tr>
<td>LastPurchaseOrderItem</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Highest PO item number per material (MAX aggregate, tie-break)</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUR044_LPOK — Latest PO key per material</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>Material</td>
<td>POItm.Material</td>
<td colspan="2">—</td>
<td colspan="2">Material number</td>
<td>X</td>
</tr>
<tr>
<td>LastPODate</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Most recent purchase order date per material (MAX aggregate)</td>
<td></td>
</tr>
<tr>
<td>LastPurchaseOrder</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Most recent purchase order number per material (MAX aggregate)</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUR044_USER — Resolve user ID to full name</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>UserID</td>
<td>U.UserID</td>
<td colspan="2">—</td>
<td colspan="2">User ID</td>
<td>X</td>
</tr>
<tr>
<td>AddressPersonID</td>
<td>U.AddressPersonID</td>
<td colspan="2">—</td>
<td colspan="2">Address person number</td>
<td></td>
</tr>
<tr>
<td>FirstName</td>
<td>P.name_first</td>
<td colspan="2">—</td>
<td colspan="2">Person first name</td>
<td></td>
</tr>
<tr>
<td>LastName</td>
<td>P.name_last</td>
<td colspan="2">—</td>
<td colspan="2">Person last name</td>
<td></td>
</tr>
<tr>
<td>FullName</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Full name (concat of first/last, else UserDescription) via CASE</td>
<td></td>
</tr>
</tbody>
</table>

**Consumption / UI layer — ZSCMPUC044 and value-help views**

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUC044 — PR Report Fiori-facing projection</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS root projection view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>PurchaseRequisition</td>
<td>PurchaseRequisition</td>
<td colspan="2">—</td>
<td colspan="2">Purchase requisition number</td>
<td>X</td>
</tr>
<tr>
<td>PurchaseRequisitionItem</td>
<td>PurchaseRequisitionItem</td>
<td colspan="2">—</td>
<td colspan="2">Purchase requisition item</td>
<td>X</td>
</tr>
<tr>
<td>ItemText1</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Item long text part 1 (virtual, ZCL_SCMPU_PR_REPORT)</td>
<td></td>
</tr>
<tr>
<td>ItemText2</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Item long text part 2 (virtual)</td>
<td></td>
</tr>
<tr>
<td>ItemText</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Item long text full (virtual)</td>
<td></td>
</tr>
<tr>
<td>MaterialDescription1</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Material description part 1 (virtual)</td>
<td></td>
</tr>
<tr>
<td>MaterialDescription2</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Material description part 2 (virtual)</td>
<td></td>
</tr>
<tr>
<td>MaterialDescription</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Material description full (virtual)</td>
<td></td>
</tr>
<tr>
<td>ProcurementReason1</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Procurement reason part 1 (virtual)</td>
<td></td>
</tr>
<tr>
<td>ProcurementReason2</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Procurement reason part 2 (virtual)</td>
<td></td>
</tr>
<tr>
<td>ProcurementReason</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Procurement reason full (virtual)</td>
<td></td>
</tr>
<tr>
<td>NoteToApprover1</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Note to approver part 1 (virtual)</td>
<td></td>
</tr>
<tr>
<td>NoteToApprover2</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Note to approver part 2 (virtual)</td>
<td></td>
</tr>
<tr>
<td>NoteToApprover</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Note to approver full (virtual)</td>
<td></td>
</tr>
<tr>
<td>ProcurementRejectReason1</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Procurement reject reason part 1 (virtual)</td>
<td></td>
</tr>
<tr>
<td>ProcurementRejectReason2</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Procurement reject reason part 2 (virtual)</td>
<td></td>
</tr>
<tr>
<td>ProcurementRejectReason</td>
<td>—</td>
<td colspan="2">—</td>
<td colspan="2">Procurement reject reason full (virtual)</td>
<td></td>
</tr>
<tr>
<td>PRFinalApprovedDate</td>
<td>PRFinalApprovedDate</td>
<td colspan="2">—</td>
<td colspan="2">PR final approved date (DB-level)</td>
<td></td>
</tr>
<tr>
<td>PRFinalApprovedDateDisplay</td>
<td>PRFinalApprovedDateDisplay</td>
<td colspan="2">—</td>
<td colspan="2">PR final approved date display</td>
<td></td>
</tr>
<tr>
<td>LastPODocumentDate</td>
<td>LastPODocumentDate</td>
<td colspan="2">—</td>
<td colspan="2">Last PO document date</td>
<td></td>
</tr>
<tr>
<td>LastPODocumentDateDisplay</td>
<td>LastPODocumentDateDisplay</td>
<td colspan="2">—</td>
<td colspan="2">Last PO document date display</td>
<td></td>
</tr>
<tr>
<td>LastPurchaseOrder</td>
<td>LastPurchaseOrder</td>
<td colspan="2">—</td>
<td colspan="2">Last purchase order number</td>
<td></td>
</tr>
<tr>
<td>LastPurchaseOrderItem</td>
<td>LastPurchaseOrderItem</td>
<td colspan="2">—</td>
<td colspan="2">Last purchase order item</td>
<td></td>
</tr>
<tr>
<td>LastSupplierID</td>
<td>LastSupplierID</td>
<td colspan="2">—</td>
<td colspan="2">Last supplier ID</td>
<td></td>
</tr>
<tr>
<td>LastSupplierName</td>
<td>LastSupplierName</td>
<td colspan="2">—</td>
<td colspan="2">Last supplier name</td>
<td></td>
</tr>
<tr>
<td>LastUnitPrice</td>
<td>LastUnitPrice</td>
<td colspan="2">—</td>
<td colspan="2">Last unit price</td>
<td></td>
</tr>
<tr>
<td>LastCurrency</td>
<td>LastCurrency</td>
<td colspan="2">—</td>
<td colspan="2">Last currency</td>
<td></td>
</tr>
<tr>
<td>UsdCurrency</td>
<td>UsdCurrency</td>
<td colspan="2">—</td>
<td colspan="2">USD currency code</td>
<td></td>
</tr>
<tr>
<td>TotalValueUSD</td>
<td>TotalValueUSD</td>
<td colspan="2">—</td>
<td colspan="2">Total value converted to USD</td>
<td></td>
</tr>
<tr>
<td>BlockedUnblockedDate</td>
<td>BlockedUnblockedDate</td>
<td colspan="2">—</td>
<td colspan="2">Blocked/unblocked date</td>
<td></td>
</tr>
<tr>
<td>BlockedUnblockedDateDisplay</td>
<td>BlockedUnblockedDateDisplay</td>
<td colspan="2">—</td>
<td colspan="2">Blocked/unblocked date display</td>
<td></td>
</tr>
<tr>
<td>CPFNumber</td>
<td>CPFNumber</td>
<td colspan="2">—</td>
<td colspan="2">CPF number</td>
<td></td>
</tr>
<tr>
<td>CPFStatus</td>
<td>CPFStatus</td>
<td colspan="2">—</td>
<td colspan="2">CPF status</td>
<td></td>
</tr>
<tr>
<td>criticality</td>
<td>criticality</td>
<td colspan="2">—</td>
<td colspan="2">UI criticality indicator</td>
<td></td>
</tr>
<tr>
<td>DocumentType</td>
<td>DocumentType</td>
<td colspan="2">—</td>
<td colspan="2">Document type (text elem DocumentTypeDisplay)</td>
<td></td>
</tr>
<tr>
<td>DocumentTypeDisplay</td>
<td>DocumentTypeDisplay</td>
<td colspan="2">—</td>
<td colspan="2">Document type description</td>
<td></td>
</tr>
<tr>
<td>ShortText</td>
<td>ShortText</td>
<td colspan="2">—</td>
<td colspan="2">Item short text</td>
<td></td>
</tr>
<tr>
<td>Material</td>
<td>Material</td>
<td colspan="2">—</td>
<td colspan="2">Material number</td>
<td></td>
</tr>
<tr>
<td>MaterialGroup</td>
<td>MaterialGroup</td>
<td colspan="2">—</td>
<td colspan="2">Material group (text elem MaterialGroupDisplay)</td>
<td></td>
</tr>
<tr>
<td>MaterialGroupDisplay</td>
<td>MaterialGroupDisplay</td>
<td colspan="2">—</td>
<td colspan="2">Material group description</td>
<td></td>
</tr>
<tr>
<td>Plant</td>
<td>Plant</td>
<td colspan="2">—</td>
<td colspan="2">Plant</td>
<td></td>
</tr>
<tr>
<td>PurchasingGroup</td>
<td>PurchasingGroup</td>
<td colspan="2">—</td>
<td colspan="2">Purchasing group (text elem PurchasingGroupDisplay)</td>
<td></td>
</tr>
<tr>
<td>PurchasingGroupDisplay</td>
<td>PurchasingGroupDisplay</td>
<td colspan="2">—</td>
<td colspan="2">Purchasing group description</td>
<td></td>
</tr>
<tr>
<td>PurchasingOrganization</td>
<td>PurchasingOrganization</td>
<td colspan="2">—</td>
<td colspan="2">Purchasing organization</td>
<td></td>
</tr>
<tr>
<td>BuyerId</td>
<td>BuyerId</td>
<td colspan="2">—</td>
<td colspan="2">Buyer ID (text elem BuyerName)</td>
<td></td>
</tr>
<tr>
<td>BuyerName</td>
<td>BuyerName</td>
<td colspan="2">—</td>
<td colspan="2">Buyer full name</td>
<td></td>
</tr>
<tr>
<td>RequisitionerDeptId</td>
<td>RequisitionerDeptId</td>
<td colspan="2">—</td>
<td colspan="2">Requisitioner department (text elem RequisitionerDepartmentDisplay)</td>
<td></td>
</tr>
<tr>
<td>RequisitionerDepartmentDisplay</td>
<td>RequisitionerDepartmentDisplay</td>
<td colspan="2">—</td>
<td colspan="2">Requisitioner department abbreviation</td>
<td></td>
</tr>
<tr>
<td>RequisitionerId</td>
<td>RequisitionerId</td>
<td colspan="2">—</td>
<td colspan="2">Requisitioner ID (text elem RequisitionerName)</td>
<td></td>
</tr>
<tr>
<td>RequisitionerName</td>
<td>RequisitionerName</td>
<td colspan="2">—</td>
<td colspan="2">Requisitioner full name</td>
<td></td>
</tr>
<tr>
<td>CreatedByUser</td>
<td>CreatedByUser</td>
<td colspan="2">—</td>
<td colspan="2">Created-by user</td>
<td></td>
</tr>
<tr>
<td>CreatedByName</td>
<td>CreatedByName</td>
<td colspan="2">—</td>
<td colspan="2">Created-by full name</td>
<td></td>
</tr>
<tr>
<td>Supplier</td>
<td>Supplier</td>
<td colspan="2">—</td>
<td colspan="2">Supplier</td>
<td></td>
</tr>
<tr>
<td>DesiredVendorName</td>
<td>DesiredVendorName</td>
<td colspan="2">—</td>
<td colspan="2">Desired vendor name</td>
<td></td>
</tr>
<tr>
<td>DesiredVendorDisplay</td>
<td>DesiredVendorDisplay</td>
<td colspan="2">—</td>
<td colspan="2">Desired vendor display</td>
<td></td>
</tr>
<tr>
<td>FixedSupplier</td>
<td>FixedSupplier</td>
<td colspan="2">—</td>
<td colspan="2">Fixed supplier</td>
<td></td>
</tr>
<tr>
<td>FixedVendorName</td>
<td>FixedVendorName</td>
<td colspan="2">—</td>
<td colspan="2">Fixed vendor name</td>
<td></td>
</tr>
<tr>
<td>FixedVendorDisplay</td>
<td>FixedVendorDisplay</td>
<td colspan="2">—</td>
<td colspan="2">Fixed vendor display</td>
<td></td>
</tr>
<tr>
<td>SupplierMaterialNumber</td>
<td>SupplierMaterialNumber</td>
<td colspan="2">—</td>
<td colspan="2">Supplier material number</td>
<td></td>
</tr>
<tr>
<td>Contract</td>
<td>Contract</td>
<td colspan="2">—</td>
<td colspan="2">Contract</td>
<td></td>
</tr>
<tr>
<td>ContractItem</td>
<td>ContractItem</td>
<td colspan="2">—</td>
<td colspan="2">Contract item</td>
<td></td>
</tr>
<tr>
<td>PurchaseOrder</td>
<td>PurchaseOrder</td>
<td colspan="2">—</td>
<td colspan="2">Purchase order</td>
<td></td>
</tr>
<tr>
<td>PurchaseOrderItem</td>
<td>PurchaseOrderItem</td>
<td colspan="2">—</td>
<td colspan="2">Purchase order item</td>
<td></td>
</tr>
<tr>
<td>Quantity</td>
<td>Quantity</td>
<td colspan="2">—</td>
<td colspan="2">Requisition quantity</td>
<td></td>
</tr>
<tr>
<td>BaseUnit</td>
<td>BaseUnit</td>
<td colspan="2">—</td>
<td colspan="2">Base unit of measure</td>
<td></td>
</tr>
<tr>
<td>OrderedQuantity</td>
<td>OrderedQuantity</td>
<td colspan="2">—</td>
<td colspan="2">Ordered quantity</td>
<td></td>
</tr>
<tr>
<td>Price</td>
<td>Price</td>
<td colspan="2">—</td>
<td colspan="2">Price</td>
<td></td>
</tr>
<tr>
<td>PriceUnit</td>
<td>PriceUnit</td>
<td colspan="2">—</td>
<td colspan="2">Price unit</td>
<td></td>
</tr>
<tr>
<td>Currency</td>
<td>Currency</td>
<td colspan="2">—</td>
<td colspan="2">Currency</td>
<td></td>
</tr>
<tr>
<td>TotalValue</td>
<td>TotalValue</td>
<td colspan="2">—</td>
<td colspan="2">Total value</td>
<td></td>
</tr>
<tr>
<td>DeliveryDate</td>
<td>DeliveryDate</td>
<td colspan="2">—</td>
<td colspan="2">Delivery date</td>
<td></td>
</tr>
<tr>
<td>DeliveryDateDisplay</td>
<td>DeliveryDateDisplay</td>
<td colspan="2">—</td>
<td colspan="2">Delivery date display</td>
<td></td>
</tr>
<tr>
<td>CreationDate</td>
<td>CreationDate</td>
<td colspan="2">—</td>
<td colspan="2">Creation date</td>
<td></td>
</tr>
<tr>
<td>CreationDateDisplay</td>
<td>CreationDateDisplay</td>
<td colspan="2">—</td>
<td colspan="2">Creation date display</td>
<td></td>
</tr>
<tr>
<td>ProcessingStatus</td>
<td>ProcessingStatus</td>
<td colspan="2">—</td>
<td colspan="2">Processing status</td>
<td></td>
</tr>
<tr>
<td>ApprovalStatus</td>
<td>ApprovalStatus</td>
<td colspan="2">—</td>
<td colspan="2">Approval status (text elem ApprovalStatusDisplay)</td>
<td></td>
</tr>
<tr>
<td>ApprovalStatusDisplay</td>
<td>ApprovalStatusDisplay</td>
<td colspan="2">—</td>
<td colspan="2">Approval status description</td>
<td></td>
</tr>
<tr>
<td>IsDeleted</td>
<td>IsDeleted</td>
<td colspan="2">—</td>
<td colspan="2">Deletion indicator</td>
<td></td>
</tr>
<tr>
<td>IsClosed</td>
<td>IsClosed</td>
<td colspan="2">—</td>
<td colspan="2">Closed indicator</td>
<td></td>
</tr>
<tr>
<td>IsOpenQuantity</td>
<td>IsOpenQuantity</td>
<td colspan="2">—</td>
<td colspan="2">Open quantity indicator (text elem IsOpenQuantityText)</td>
<td></td>
</tr>
<tr>
<td>IsOpenQuantityText</td>
<td>IsOpenQuantityText</td>
<td colspan="2">—</td>
<td colspan="2">Open quantity text</td>
<td></td>
</tr>
<tr>
<td>ExtProcRefDoc</td>
<td>ExtProcRefDoc</td>
<td colspan="2">—</td>
<td colspan="2">External procurement reference document</td>
<td></td>
</tr>
<tr>
<td>ExtProcRefItem</td>
<td>ExtProcRefItem</td>
<td colspan="2">—</td>
<td colspan="2">External procurement reference item</td>
<td></td>
</tr>
<tr>
<td>FixedInd</td>
<td>FixedInd</td>
<td colspan="2">—</td>
<td colspan="2">Fixed indicator</td>
<td></td>
</tr>
<tr>
<td>CreationInd</td>
<td>CreationInd</td>
<td colspan="2">—</td>
<td colspan="2">Creation indicator</td>
<td></td>
</tr>
<tr>
<td>OrderUnit</td>
<td>OrderUnit</td>
<td colspan="2">—</td>
<td colspan="2">Order unit</td>
<td></td>
</tr>
<tr>
<td>ReqUrgency</td>
<td>ReqUrgency</td>
<td colspan="2">—</td>
<td colspan="2">Requirement urgency</td>
<td></td>
</tr>
<tr>
<td>SourcingEventNo</td>
<td>SourcingEventNo</td>
<td colspan="2">—</td>
<td colspan="2">Sourcing event number</td>
<td></td>
</tr>
<tr>
<td>PartNumber</td>
<td>PartNumber</td>
<td colspan="2">—</td>
<td colspan="2">Part number</td>
<td></td>
</tr>
<tr>
<td>Priority</td>
<td>Priority</td>
<td colspan="2">—</td>
<td colspan="2">Priority</td>
<td></td>
</tr>
<tr>
<td>BlockingText</td>
<td>BlockingText</td>
<td colspan="2">—</td>
<td colspan="2">Blocking text</td>
<td></td>
</tr>
<tr>
<td>MPNMaterial</td>
<td>MPNMaterial</td>
<td colspan="2">—</td>
<td colspan="2">Manufacturer part number material</td>
<td></td>
</tr>
<tr>
<td>ValuationType</td>
<td>ValuationType</td>
<td colspan="2">—</td>
<td colspan="2">Valuation type</td>
<td></td>
</tr>
<tr>
<td>PurchaseOrderDate</td>
<td>PurchaseOrderDate</td>
<td colspan="2">—</td>
<td colspan="2">Purchase order date</td>
<td></td>
</tr>
<tr>
<td>PurchaseOrderDateDisplay</td>
<td>PurchaseOrderDateDisplay</td>
<td colspan="2">—</td>
<td colspan="2">Purchase order date display</td>
<td></td>
</tr>
<tr>
<td>RelatedID</td>
<td>RelatedID</td>
<td colspan="2">—</td>
<td colspan="2">Related ID</td>
<td></td>
</tr>
<tr>
<td>RequirementTracking</td>
<td>RequirementTracking</td>
<td colspan="2">—</td>
<td colspan="2">Requirement tracking number</td>
<td></td>
</tr>
<tr>
<td>MRPController</td>
<td>MRPController</td>
<td colspan="2">—</td>
<td colspan="2">MRP controller</td>
<td></td>
</tr>
<tr>
<td>PlannedDeliveryTime</td>
<td>PlannedDeliveryTime</td>
<td colspan="2">—</td>
<td colspan="2">Planned delivery time</td>
<td></td>
</tr>
<tr>
<td>Batch</td>
<td>Batch</td>
<td colspan="2">—</td>
<td colspan="2">Batch</td>
<td></td>
</tr>
<tr>
<td>CompanyCode</td>
<td>CompanyCode</td>
<td colspan="2">—</td>
<td colspan="2">Company code</td>
<td></td>
</tr>
<tr>
<td>StorageLocation</td>
<td>StorageLocation</td>
<td colspan="2">—</td>
<td colspan="2">Storage location</td>
<td></td>
</tr>
<tr>
<td>AccountAssignmentCategory</td>
<td>AccountAssignmentCategory</td>
<td colspan="2">—</td>
<td colspan="2">Account assignment category</td>
<td></td>
</tr>
<tr>
<td>ItemCategoryText</td>
<td>ItemCategoryText</td>
<td colspan="2">—</td>
<td colspan="2">Item category text</td>
<td></td>
</tr>
<tr>
<td>ItemCategory</td>
<td>ItemCategory</td>
<td colspan="2">—</td>
<td colspan="2">Item category (text elem ItemCategoryText)</td>
<td></td>
</tr>
<tr>
<td>RequisitionDate</td>
<td>RequisitionDate</td>
<td colspan="2">—</td>
<td colspan="2">Requisition date (interval filter)</td>
<td></td>
</tr>
<tr>
<td>RequisitionDateDisplay</td>
<td>RequisitionDateDisplay</td>
<td colspan="2">—</td>
<td colspan="2">Requisition date display</td>
<td></td>
</tr>
<tr>
<td>IsPurReqnBlocked</td>
<td>IsPurReqnBlocked</td>
<td colspan="2">—</td>
<td colspan="2">PR blocked indicator</td>
<td></td>
</tr>
<tr>
<td>PurchaseRequisitionReleaseDate</td>
<td>PurchaseRequisitionReleaseDate</td>
<td colspan="2">—</td>
<td colspan="2">PR release date</td>
<td></td>
</tr>
<tr>
<td>PurReqnReleaseDateDisplay</td>
<td>PurReqnReleaseDateDisplay</td>
<td colspan="2">—</td>
<td colspan="2">PR release date display</td>
<td></td>
</tr>
<tr>
<td>ManufacturerID</td>
<td>ManufacturerID</td>
<td colspan="2">—</td>
<td colspan="2">Manufacturer ID</td>
<td></td>
</tr>
<tr>
<td>ManufacturerName</td>
<td>ManufacturerName</td>
<td colspan="2">—</td>
<td colspan="2">Manufacturer name</td>
<td></td>
</tr>
<tr>
<td>BlockingIndicator</td>
<td>BlockingIndicator</td>
<td colspan="2">—</td>
<td colspan="2">Blocking indicator (text elem BlockingIndicatorDisplay)</td>
<td></td>
</tr>
<tr>
<td>BlockingIndicatorDisplay</td>
<td>BlockingIndicatorDisplay</td>
<td colspan="2">—</td>
<td colspan="2">Blocking indicator description</td>
<td></td>
</tr>
<tr>
<td>GoodsRecipient</td>
<td>GoodsRecipient</td>
<td colspan="2">—</td>
<td colspan="2">Goods recipient</td>
<td></td>
</tr>
<tr>
<td>UnloadingPoint</td>
<td>UnloadingPoint</td>
<td colspan="2">—</td>
<td colspan="2">Unloading point</td>
<td></td>
</tr>
<tr>
<td>Asset</td>
<td>Asset</td>
<td colspan="2">—</td>
<td colspan="2">Asset</td>
<td></td>
</tr>
<tr>
<td>CostCenter</td>
<td>CostCenter</td>
<td colspan="2">—</td>
<td colspan="2">Cost center</td>
<td></td>
</tr>
<tr>
<td>Network</td>
<td>Network</td>
<td colspan="2">—</td>
<td colspan="2">Network</td>
<td></td>
</tr>
<tr>
<td>OrderID</td>
<td>OrderID</td>
<td colspan="2">—</td>
<td colspan="2">Order ID</td>
<td></td>
</tr>
<tr>
<td>WBSNumber</td>
<td>WBSNumber</td>
<td colspan="2">—</td>
<td colspan="2">WBS number</td>
<td></td>
</tr>
<tr>
<td>GLAccountFromAcc</td>
<td>GLAccountFromAcc</td>
<td colspan="2">—</td>
<td colspan="2">G/L account from account assignment</td>
<td></td>
</tr>
<tr>
<td>NetworkActivityInternalID</td>
<td>NetworkActivityInternalID</td>
<td colspan="2">—</td>
<td colspan="2">Network activity internal ID</td>
<td></td>
</tr>
<tr>
<td>OperationActivity</td>
<td>OperationActivity</td>
<td colspan="2">—</td>
<td colspan="2">Operation/activity (EBKN-EXTVORNR)</td>
<td></td>
</tr>
<tr>
<td>ReferencePrice</td>
<td>ReferencePrice</td>
<td colspan="2">—</td>
<td colspan="2">Reference price</td>
<td></td>
</tr>
<tr>
<td>SelectedGLAccount</td>
<td>SelectedGLAccount</td>
<td colspan="2">—</td>
<td colspan="2">Selected G/L account (text elem SelectedGLAccountDisplay)</td>
<td></td>
</tr>
<tr>
<td>SelectedGLAccountDisplay</td>
<td>SelectedGLAccountDisplay</td>
<td colspan="2">—</td>
<td colspan="2">Selected G/L account description</td>
<td></td>
</tr>
<tr>
<td>CostCenterAssetReq</td>
<td>CostCenterAssetReq</td>
<td colspan="2">—</td>
<td colspan="2">Cost center / asset requirement</td>
<td></td>
</tr>
<tr>
<td>IsEGP</td>
<td>IsEGP</td>
<td colspan="2">—</td>
<td colspan="2">EGP indicator</td>
<td></td>
</tr>
<tr>
<td>EGPProcPlanNo</td>
<td>EGPProcPlanNo</td>
<td colspan="2">—</td>
<td colspan="2">EGP procurement plan number</td>
<td></td>
</tr>
<tr>
<td>ItemIndicator</td>
<td>ItemIndicator</td>
<td colspan="2">—</td>
<td colspan="2">Item indicator</td>
<td></td>
</tr>
<tr>
<td>PRCPFStatus</td>
<td>PRCPFStatus</td>
<td colspan="2">—</td>
<td colspan="2">PR CPF status</td>
<td></td>
</tr>
<tr>
<td>PRItemKey</td>
<td>PRItemKey</td>
<td colspan="2">—</td>
<td colspan="2">Helper technical PR item key</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUC044_AUTH_SVPB — Single-row authorization/layout-admin check for the…</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS projection / authorization view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>Uname</td>
<td>Uname</td>
<td colspan="2">—</td>
<td colspan="2">Logged-on user name (one row)</td>
<td>X</td>
</tr>
<tr>
<td>IsAuthorized</td>
<td>IsAuthorized</td>
<td colspan="2">—</td>
<td colspan="2">Authorized-to-use-transaction indicator</td>
<td></td>
</tr>
<tr>
<td>IsLayoutAdmin</td>
<td>IsLayoutAdmin</td>
<td colspan="2">—</td>
<td colspan="2">Layout admin (BA/IT Support) indicator</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUC044_ACC_ASSIGN_VH — Value help for Account Assignment Category</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS value-help view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>value</td>
<td>AccountAssignmentCategory</td>
<td colspan="2">—</td>
<td colspan="2">Account assignment category code (text elem text)</td>
<td>X</td>
</tr>
<tr>
<td>text</td>
<td>AcctAssignmentCategoryName</td>
<td colspan="2">—</td>
<td colspan="2">Account assignment category name</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUC044_DELETION_VH — Fixed value help for the deletion flag</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS value-help view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>DeletionIndicator</td>
<td>abap.char(1)</td>
<td colspan="2">—</td>
<td colspan="2">Deletion indicator code (' ' / 'X')</td>
<td>X</td>
</tr>
<tr>
<td>DeletionText</td>
<td>abap.char(20)</td>
<td colspan="2">—</td>
<td colspan="2">Deletion text ('Not Deleted' / 'Deletion Indicator Set')</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUC044_DOC_TYPE_VH — Value help for PR document type</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS value-help view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>value</td>
<td>PurchasingDocumentType</td>
<td colspan="2">—</td>
<td colspan="2">Document type</td>
<td>X</td>
</tr>
<tr>
<td>name</td>
<td>PurchasingDocumentTypeName</td>
<td colspan="2">—</td>
<td colspan="2">Document type name</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUC044_EXT_PROC_REF_DOC_VH — Distinct value help for External Procurement Referen…</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS value-help view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>ExtProcRefDoc</td>
<td>PR.eprefdoc</td>
<td colspan="2">—</td>
<td colspan="2">External procurement reference document</td>
<td>X</td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUC044_EXT_PROC_REF_ITM_VH — Distinct value help for External Procurement Referen…</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS value-help view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>ExtProcRefItem</td>
<td>PR.eprefitm</td>
<td colspan="2">—</td>
<td colspan="2">External procurement reference item</td>
<td>X</td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUC044_MAT_GRP_VH — Value help for Material Group</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS value-help view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>ProductGroup</td>
<td>ProductGroup</td>
<td colspan="2">—</td>
<td colspan="2">Product group (material group)</td>
<td>X</td>
</tr>
<tr>
<td>ProductGroupText</td>
<td>ProductGroupText</td>
<td colspan="2">—</td>
<td colspan="2">Product group description</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUC044_MATERIAL_VH — Material value help by material/plant</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS value-help view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>Material</td>
<td>Material</td>
<td colspan="2">—</td>
<td colspan="2">Material number (text elem MaterialName)</td>
<td>X</td>
</tr>
<tr>
<td>Plant</td>
<td>Plant</td>
<td colspan="2">—</td>
<td colspan="2">Plant</td>
<td>X</td>
</tr>
<tr>
<td>MaterialName</td>
<td>MaterialName</td>
<td colspan="2">—</td>
<td colspan="2">Material description</td>
<td></td>
</tr>
<tr>
<td>PlantName</td>
<td>PlantName</td>
<td colspan="2">—</td>
<td colspan="2">Plant name</td>
<td></td>
</tr>
<tr>
<td>MaterialGroup</td>
<td>MaterialGroup</td>
<td colspan="2">—</td>
<td colspan="2">Material group</td>
<td></td>
</tr>
<tr>
<td>MaterialGroupName</td>
<td>MaterialGroupName</td>
<td colspan="2">—</td>
<td colspan="2">Material group name</td>
<td></td>
</tr>
<tr>
<td>MaterialType</td>
<td>MaterialType</td>
<td colspan="2">—</td>
<td colspan="2">Material type</td>
<td></td>
</tr>
<tr>
<td>MaterialTypeName</td>
<td>MaterialTypeName</td>
<td colspan="2">—</td>
<td colspan="2">Material type name</td>
<td></td>
</tr>
<tr>
<td>ProductTypeCode</td>
<td>ProductTypeCode</td>
<td colspan="2">—</td>
<td colspan="2">Product type code</td>
<td></td>
</tr>
<tr>
<td>ProductTypeName</td>
<td>ProductTypeName</td>
<td colspan="2">—</td>
<td colspan="2">Product type name</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUC044_OPEN_QTY_VH — Distinct value help for the Open Quantity indicator</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS value-help view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>Code</td>
<td>IsOpenQuantity</td>
<td colspan="2">—</td>
<td colspan="2">Open quantity indicator (text elem Text, TEXT_ONLY)</td>
<td>X</td>
</tr>
<tr>
<td>Text</td>
<td>IsOpenQuantityText</td>
<td colspan="2">—</td>
<td colspan="2">Open quantity text</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUC044_OUTLINE_AGR_VH — Value help for outline agreements</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS value-help view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>Contract</td>
<td>PurchasingDocument</td>
<td colspan="2">—</td>
<td colspan="2">Outline agreement</td>
<td>X</td>
</tr>
<tr>
<td>ContractType</td>
<td>PurchasingDocumentType</td>
<td colspan="2">—</td>
<td colspan="2">Agreement type</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUC044_PLANT_VH — Value help for Plant</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS value-help view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>Plant</td>
<td>Plant</td>
<td colspan="2">—</td>
<td colspan="2">Plant</td>
<td>X</td>
</tr>
<tr>
<td>PlantName</td>
<td>PlantName</td>
<td colspan="2">—</td>
<td colspan="2">Plant name</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUC044_PR_ITEM_CAT_VH — Value help for PR item category</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS value-help view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>ExternalItemCategory</td>
<td>ExternalItemCategory</td>
<td colspan="2">—</td>
<td colspan="2">External item category</td>
<td>X</td>
</tr>
<tr>
<td>ItemCategoryText</td>
<td>ItemCategoryText</td>
<td colspan="2">—</td>
<td colspan="2">Item category description</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUC044_PR_STATUS_VH — Value help for PR status</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS value-help view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>PurchaseRequisitionStatus</td>
<td>DomainValue</td>
<td colspan="2">BANPR</td>
<td colspan="2">PR status domain value</td>
<td>X</td>
</tr>
<tr>
<td>StatusText</td>
<td>DomainText</td>
<td colspan="2">—</td>
<td colspan="2">PR status text (session language, via _DomainFixedValueText)</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUC044_PR_VH — Value help for Purchase Requisition</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS value-help view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>PR</td>
<td>PurchaseRequisition</td>
<td colspan="2">—</td>
<td colspan="2">Purchase requisition</td>
<td>X</td>
</tr>
<tr>
<td>DocType</td>
<td>PurchaseRequisitionType</td>
<td colspan="2">—</td>
<td colspan="2">PR document type</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUC044_PR_WITH_ITEM_VH — Value help for PR with item</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS value-help view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>PRItemKey</td>
<td>PRItemKey</td>
<td colspan="2">—</td>
<td colspan="2">PR with item</td>
<td>X</td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUC044_PROCESS_STS_VH — Value help for PR processing status</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS value-help view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>value</td>
<td>DomainValue</td>
<td colspan="2">BANST</td>
<td colspan="2">PR processing status value</td>
<td>X</td>
</tr>
<tr>
<td>text</td>
<td>DomainText</td>
<td colspan="2">—</td>
<td colspan="2">Processing status text (session language, via _DomainFixedValueText)</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUC044_PUR_GR_VH — Value help for Purchasing Group</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS value-help view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>purGroup</td>
<td>PurchasingGroup</td>
<td colspan="2">—</td>
<td colspan="2">Purchasing group</td>
<td>X</td>
</tr>
<tr>
<td>purGroupText</td>
<td>PurchasingGroupText</td>
<td colspan="2">—</td>
<td colspan="2">Purchasing group text</td>
<td></td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 22%" />
<col style="width: 18%" />
<col style="width: 11%" />
<col style="width: 4%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 17%" />
</colgroup>
<thead>
<tr>
<th>Object Name</th>
<th colspan="2">ZSCMPUC044_REQ_DEPT_VH — Value help for Requisitioner Department</th>
<th colspan="2">Type:</th>
<th colspan="2">CDS value-help view</th>
</tr>
<tr>
<th>Field Name</th>
<th>Data Element</th>
<th colspan="2">Domain</th>
<th colspan="2">Description</th>
<th>Key Field(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td>DepartmentID</td>
<td>DepartmentID</td>
<td colspan="2">—</td>
<td colspan="2">Department ID</td>
<td>X</td>
</tr>
<tr>
<td>DepartmentShortText</td>
<td>DepartmentShortText</td>
<td colspan="2">—</td>
<td colspan="2">Department short text</td>
<td></td>
</tr>
<tr>
<td>DepartmentName</td>
<td>DepartmentName</td>
<td colspan="2">—</td>
<td colspan="2">Department name</td>
<td></td>
</tr>
</tbody>
</table>

**Other new RAP artefacts**

| Object Name | Type | Description |
|----|----|----|
| ZSCMPUR044 (.bdef) | Behavior definition | Unmanaged, read-only; exposes only static function CheckPublicVariantAuth (impl. class ZCL_SCMPU_PRREPORT). |
| ZSCMPUC044 (.bdef) | Behavior definition (projection) | Projection behavior; uses CheckPublicVariantAuth. No create/update/delete/draft. |
| ZSCMPUR044 (.dcls) | Access control (DCL) | Row-level plant authorization (M_BANF_WRK, WERKS, ACTVT '03') on the root view. |
| ZSCMPUC044 (.dcls) | Access control (DCL) | Row-level plant authorization on the consumption projection. |
| ZSCMPUC044_PLANT_VH (.dcls) | Access control (DCL) | Plant authorization on the plant value-help view. |
| ZSCMPUC044 (.ddlx) | Metadata extension | UI annotations: selection fields, line items, field groups/facets, value-help bindings, presentation variant. |
| ZSCMPUUI_R044 (.srvd) | Service definition / binding | Exposes ZSCMPUC044 and ZSCMPUC044_AUTH_SVPB; OData V4 (UI) binding ZSCMPUUI_R044_O4, published. |
| ZCL_SCMPU_PR_REPORT | ABAP class | Computes the 15 long-text virtual elements via READ_TEXT (if_sadl_exit_calc_element_read). |
| ZCL_SCMPU_PR_AUTH_SVPB | ABAP class (AMDP) | get_auth table function over ZMMPURT011 joined AGR_USERS (IsAuthorized / IsLayoutAdmin). |
| ZCL_SCMPU_PRREPORT | ABAP class (RAP behavior pool) | Unmanaged implementation for CheckPublicVariantAuth. |
| ZCL_SCMPU_WRAPPER_READTEXT | ABAP class (utility) | READ_TEXT wrapper; read_split returns full text plus 128-char part1/part2. |
| ZCL_SCMPU_WRAPPER_AGR_USERS | ABAP class (utility) | OpenSQL has_role / has_role_like lookups over AGR_USERS. |

## New Domains

<table>
<colgroup>
<col style="width: 17%" />
<col style="width: 25%" />
<col style="width: 16%" />
<col style="width: 12%" />
<col style="width: 9%" />
<col style="width: 19%" />
</colgroup>
<thead>
<tr>
<th><p>Domain</p>
<p>Name</p></th>
<th>Description</th>
<th><p>Data Type/</p>
<p>Length</p></th>
<th><p>Output</p>
<p>Length</p></th>
<th>Lower Case</th>
<th><p>Check</p>
<p>Table</p></th>
</tr>
</thead>
<tbody>
<tr>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
</tbody>
</table>

*Not Applicable — no new domains are created. The new tables reuse standard data elements / domains (e.g. BANFN, BNFPO, DATS).*

## New Data Elements

| Data Element Name | Description | Domain | Parameter ID | Field Labels |
|-------------------|-------------|--------|--------------|--------------|
|                   |             |        | e            |              |
|                   |             |        |              |              |
|                   |             |        |              |              |

*Not Applicable — no new data elements are created.*

## Update Method for Tables (If needed)

*Describe the method, sequence, function modules, update processes, locking requirements (only for new tables which are updated in this conversion) - Refer Programming Standards*

| Field Name | Data Element | Domain | Description | Key Field(s) |
|------------|--------------|--------|-------------|--------------|
|            |              |        |             |              |
|            |              |        |             |              |

*Not Applicable — PUR-R-044 is read-only. The behaviour definitions (ZSCMPUR044.bdef / ZSCMPUC044.bdef) expose no create / update / delete / action / draft verbs; the report only reads ZSCMPUT001 / 002 / 003 (populated by other processes). No update, locking or write logic is performed.*

# Usage Details

**Frequency and Timing of Run**

*Indicate the frequency that the report should run, i.e. Ad Hoc, Daily, Weekly, Quarterly etc, and any timing considerations that should be applied e.g. must be run before 7am Monday morning.*** **

*The report will be run on as below: *** **

- *a monthly basis  *** **

- *a quarterly basis *** **

- *a yearly basis  *** **

- *Ad Hoc *** **

Ad Hoc / on demand — interactive Fiori Elements List Report run online; no scheduled or background run.

- a monthly basis  

- a quarterly basis 

- a yearly basis  

- Ad Hoc 

**Expected Transaction Volume**

*Provide an indication of the expected number of records that will processed*** **

N/A — result-set size depends on the user's selection (mandatory Purchasing Group and Open Quantity). No fixed volume defined in the FD.

**Triggering Event or point from WRICEF Execution**

*Provide details of any initiating process(es) / transaction(s) / program(s) related to the report*** **

Fiori Launchpad tile "PR Report" (Monitor Purchase Requisition Items), then Go.

**Processing Requirements**

*What is the processing method – batch / on demand etc.* 

*Include details required for processing in line with the areas below:* 

- *Submission* 

- *Scheduling Considerations* 

- *Run Frequency* 

- *Start Date* 

- *Start Time* 

- *Estimated Volume Per Run* 

- *Parameters / File Dependencies* 

- *Job Dependencies* 

- *Constraints* 

- *Variant Required* 

- *Field Text* 

- *Suggested Value* 

- *Description* 

On demand (online / interactive).

- Submission: On demand (online / interactive)

- Scheduling Considerations: N/A

- Run Frequency: Ad Hoc

- Start Date: N/A

- Start Time: N/A

- Estimated Volume Per Run: N/A

- Parameters / File Dependencies: Mandatory Purchasing Group and Open Quantity.

- Job Dependencies: N/A

- Constraints: Row-level Plant authorization (M_BANF_WRK, WERKS, ACTVT 03) plus SVPB entitlement.

- Variant Required: N/A — locked default layout maintainable only by BA and IT Support.

- Field Text: N/A

- Suggested Value: N/A

- Description: N/A

**Distribution**

*Detail the distribution requirements and estimated number of users for the report e.g.*** **

*Procurement Managers, Email, 5 users*** **

*Senior Buyers, Report Execution, 20 users*** **

Procurement Officer and PR Creator, online via Fiori List Report with Export to Excel; number of users TBC. No email or print distribution.

# Technical Unit Test Specifications

## Key Test Conditions and Considerations

*The SI Developer runs unit testing in the development/quality system against the deployed Fiori Elements List Report app ZSCMPUR044 (OData V4 binding ZSCMPUUI_R044_O4). The cases below cover mandatory filters and defaults, Plant (DCL) and SVPB entitlement checks, long-text virtual elements, calculated and key:text columns, Export to Excel, navigation links and error messages, on both positive and negative paths.*

| No | Test ID | Conditions | Expected Results |
|----|----|----|----|
| 1 | TC-FUT_PUR-R-044_01 | Execute the report supplying the mandatory Purchasing Group and Open Quantity = YES, plus optional filters (PR, Material, Plant, Requisition Date, Approval Status) | List Report displays the matching PR items in the default locked layout with all calculated and key:text columns rendered per design |
| 2 | TC-FUT_PUR-R-044_02 | Execute the report without entering Purchasing Group (Negative test) | System blocks execution and shows "Fill in all required entry fields" |
| 3 | TC-FUT_PUR-R-044_03 | Use the Open Quantity dropdown: YES (MENGE \> BSMNG), NO (MENGE = BSMNG) and Blank (all items) | Result set is filtered correctly for each option; YES returns only open-quantity items, Blank returns all items |
| 4 | TC-FUT_PUR-R-044_04 | Set Approval Status filter to its default and verify PR Final Approved Date | Only items with ApprovalStatus '05' show a PR Final Approved Date (sourced from CDHDR/CDPOS latest change to BANPR='05'); other items show blank |
| 5 | TC-FUT_PUR-R-044_05 | Verify on-screen long-text behaviour for Item Text, Material Description, Procurement Reason, Note to Approver and Procurement Reject Reason | Each long text is split into two 128-char columns (…1 = chars 0–127, …2 = chars 128+) read via READ_TEXT (EBAN/B01, MATERIAL/BEST, EBAN/B05, EBANH/B01, EBAN/B06, language EN) |
| 6 | TC-FUT_PUR-R-044_06 | Export the result list to Excel | Excel file is produced with each long text concatenated into a single cell/column (e.g. Procurement Reason 1 + 2 → one column) exported in Text format |
| 7 | TC-FUT_PUR-R-044_07 | Verify Total Value and Total Value (USD) | Total Value = PREIS × MENGE / PEINH with TCURX decimal handling; Total Value USD uses the value directly when currency = USD, otherwise currency-converted at the Requisition Date (type 'M'); non-convertible rates resolve to null |
| 8 | TC-FUT_PUR-R-044_08 | Verify key:text concatenated columns (Material Group, Approval Status, Requisitioner Department, Purchasing Group, Document Type, Selected G/L, Blocking Indicator) and Buyer/Requisitioner name format | Key:text columns show \[Key\] : \[Description\]; Buyer and Requisitioner show First Last resolved from USER_ADDR |
| 9 | TC-FUT_PUR-R-044_09 | Filter by Requisitioner Department entering the Org Abbreviation (SHORT) | System maps SHORT via HRP1000 (PLVAR=01, OTYPE=O, ISTAT=1, date within BEGDA/ENDDA, LANGU=EN) to OBJID and returns matching PR items |
| 10 | TC-FUT_PUR-R-044_10 | Bulk search via "PR no + Item" composite input and via Excel upload (PR + PR Item template) | Items are selected by PR+Item; results remain subject to the Open Quantity filter and an info message "& of &. Some PR items were excluded because they do not meet the Open Quantity filter" is shown when uploaded items exceed displayed items |
| 11 | TC-FUT_PUR-R-044_11 | Execute the report with no PR matching the selection criteria | System shows "No entries found that match selection criteria" |
| 12 | TC-FUT_PUR-R-044_12 | Click the PR Number link and the Contract link on a result row | PR Number navigates to display PR (ME53N); Contract navigates to display contract item overview (ME33K) |
| 13 | TC-FUT_PUR-R-044_13 | Execute the report with two users authorized for different plants (different countries) | Each user sees only PR items for their authorized plants per the M_BANF_WRK (WERKS, ACTVT '03') DCL; data segregated by plant/country |
| 14 | TC-FUT_PUR-R-044_14 | Execute the report with a SAP-ID lacking the Procurement Officer / PR Creator role (Negative test) | Access is blocked; system shows S#077 "You are not authorized to use transaction &" (SVPB IsAuthorized empty) |
| 15 | TC-FUT_PUR-R-044_15 | Attempt to overwrite the standard locked layout as a Procurement Officer / non-admin role (Negative test) | Save of the global layout is rejected with "Only BA and IT Support can amend the standard layout"; only BA and IT Support (SVPB IsLayoutAdmin) may amend it |
| 16 | TC-FUT_PUR-R-044_16 | Verify CPF columns (CPF Number, CPF Status, PR CPF Status) and Blocked/Unblocked Date from custom tables | CPF Number from ZSCMPUT003 (latest non-deleted), CPF Status from ZSCMPUT002, and Blocked/Unblocked Date from ZSCMPUT001 (latest ZSEQ block/unblock) resolve correctly per item |

*For Example:*

*The Conversion testing should satisfy the following testing needs:*

1.  *A test that includes successful upload of Customer Data*

<!-- -->

1.  *A test that includes validation errors while uploading*

*NOTE: Please refer to Unit Test Plan Document for the Unit Test cases and Actual result evidence.*

# Appendix

*Include relevant information, such as communications, emails, screenshots, related to business requirement*

Transport Requests, references and unit-test evidence for PUR-R-044 are listed below.

| TR.No.     | Description                         |
|------------|-------------------------------------|
| S4DK907712 | SHANA_PUR-R-044_New Fiori PR Report |
| S4DK907846 | SHANA_PUR-R-044_New Fiori PR Report |

Refer to Section 12 (Technical Unit Test Specifications) for the key test conditions. The external Unit Test workbook link is to be attached on sign-off (TBC).

| No | Document Type | Reference / Remarks |
|----|----|----|
| 1 | Functional Spec (FD) | PTTEP_SHANA_FD_PUR-R-044_New Fiori PR Report_V1.1 (20260108) |
| 2 | Previous Functional Spec | Legacy FS 1050_ZMMPURR011 V2.1 — "PR Report with Long Text" (predecessor ECC report, transaction ZMMPURR011) |
| 3 | BPE document | BPE 03.03.01 Manage Purchase Requisition / process 03.03.01.02 Update and Approve Purchase Requisition |
| 4 | Related WRICEF | PUR-E-041 and PUR-E-196 — custom PR-screen fields; provide the EBAN ZZ1\_\* extensions this report consumes |

**Unit Test (UT) file**

Refer to the Unit Test Plan Document for the unit test cases and actual result evidence (see Section 12).

**Reference Documents / Communications / Screenshots**

N/A
