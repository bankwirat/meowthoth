![](media/image40.png)

**PTTEP SAP S/4HANA IMPLEMENTATION**

**Technical Specification Document**

**\<WRICEF No\> - \<Description\>**

A.  **Guideline to update this document**

- Do not add new sections or change the template without proper document
  change approval.

- Based on the type of WRICEF, update the corresponding section for
  specific details along with general sections common across all WRICEF

- Mark N/A for general sections and sections specific to WRICEF where
  information is not relevant or not required.

- Sections common to each WRICEF type are --

  - Section 1, 2, 3

  - Section 10, 11, 12

B.  **BTP / Interface Application -- WRICEFs**

If this technical design is related to specific Interfacing Application
-- Consolidate all WRICEFs under a single document.

- Update the Title \<WRICEF No\>-Description in cover page with
  Interface Application Name.\
  Example --

  - Interface Application -- GEP

  - BTP -- Shipment Tracking

  - BTP -- Billing Advice

- List down all WRICEFs that will be consolidated in same document for
  Interface Application.

  -----------------------------------------------------------------------
  Module   WRICEF No      Description
  -------- -------------- -----------------------------------------------
                          

                          

                          

                          

                          

                          
  -----------------------------------------------------------------------

**\**

**Document Control Information**

+----------------------------------------------------------------------------------------------------+
| Document Approval                                                                                  |
+===================+====================+===================+===================+===================+
| **Action**        | **Name**           | **Position**      | **Signature**     | **Date**          |
+-------------------+--------------------+-------------------+-------------------+-------------------+
| Prepared by:      |                    |                   | N/A               | DD/MM/YYYY        |
+-------------------+--------------------+-------------------+-------------------+-------------------+
| Reviewed by:      |                    |                   | N/A               | DD/MM/YYYY        |
+-------------------+--------------------+-------------------+-------------------+-------------------+
| Endorsed by:      |                    |                   | N/A               | DD/MM/YYYY        |
+-------------------+--------------------+-------------------+-------------------+-------------------+
| Approved by:      |                    |                   | N/A               | DD/MM/YYYY        |
+-------------------+--------------------+-------------------+-------------------+-------------------+

**NOTE:** Add new rows if more than 1 reviewer/endorser/approver as
required. If soft copy, insert attachment as proof of
review/endorsement/approval.

+-----------------------------------------------------------------------------------------------------------+
| Document Revision History                                                                                 |
+===================+===========================+===================+===================+===================+
| **Version**       | **Amendment / Change**    | **Changed By**    | **Reviewer**      | **Date**          |
+-------------------+---------------------------+-------------------+-------------------+-------------------+
| 1.0               | Creation of document      |                   |                   | DD/MM/YYYY        |
+-------------------+---------------------------+-------------------+-------------------+-------------------+
| 1.1               |                           |                   |                   | DD/MM/YYYY        |
+-------------------+---------------------------+-------------------+-------------------+-------------------+
|                   |                           |                   |                   |                   |
+-------------------+---------------------------+-------------------+-------------------+-------------------+
|                   |                           |                   |                   |                   |
+-------------------+---------------------------+-------------------+-------------------+-------------------+
|                   |                           |                   |                   |                   |
+-------------------+---------------------------+-------------------+-------------------+-------------------+
|                   |                           |                   |                   |                   |
+-------------------+---------------------------+-------------------+-------------------+-------------------+
|                   |                           |                   |                   |                   |
+-------------------+---------------------------+-------------------+-------------------+-------------------+
|                   |                           |                   |                   |                   |
+-------------------+---------------------------+-------------------+-------------------+-------------------+
|                   |                           |                   |                   |                   |
+-------------------+---------------------------+-------------------+-------------------+-------------------+
|                   |                           |                   |                   |                   |
+-------------------+---------------------------+-------------------+-------------------+-------------------+
|                   |                           |                   |                   |                   |
+-------------------+---------------------------+-------------------+-------------------+-------------------+
|                   |                           |                   |                   |                   |
+-------------------+---------------------------+-------------------+-------------------+-------------------+
|                   |                           |                   |                   |                   |
+-------------------+---------------------------+-------------------+-------------------+-------------------+

**NOTE:** Any subsequent revisions after the document is finalised and
signed off must have the section changes listed out above

**\**

# Table of Contents {#table-of-contents .TOC-Heading}

[1 Object Overview [8](#object-overview)](#object-overview)

[1.1 Related Documents [9](#related-documents)](#related-documents)

[1.2 Assumptions [9](#assumptions)](#assumptions)

[1.3 Dependencies / Constraints
[9](#dependencies-constraints)](#dependencies-constraints)

[2 Development Description
[10](#development-description)](#development-description)

[2.1 Overview [10](#overview)](#overview)

[3 Technical Information
[11](#technical-information)](#technical-information)

[3.1 Attributes [11](#attributes)](#attributes)

[3.1.1 Package [11](#package)](#package)

[3.1.2 Logical Database [11](#logical-database)](#logical-database)

[3.1.3 Report Category (Module)
[11](#report-category-module)](#report-category-module)

[3.1.4 Security / Authorization
[11](#security-authorization)](#security-authorization)

[3.2 Transaction Volume [11](#transaction-volume)](#transaction-volume)

[3.3 Dependencies / Pre-requisites
[11](#dependencies-pre-requisites)](#dependencies-pre-requisites)

[3.4 Assumptions [11](#assumptions-1)](#assumptions-1)

[3.5 Technical Flow Diagram
[11](#technical-flow-diagram)](#technical-flow-diagram)

[3.6 Terminology [11](#terminology)](#terminology)

[4 Report Details [13](#report-details)](#report-details)

[4.1 Selection-Screen [13](#selection-screen)](#selection-screen)

[4.2 Selection Validation
[13](#selection-validation)](#selection-validation)

[4.3 Field Mapping [13](#field-mapping)](#field-mapping)

[4.3.1 Output Fields [13](#output-fields)](#output-fields)

[4.4 Program Flow and Processing Logic
[13](#program-flow-and-processing-logic)](#program-flow-and-processing-logic)

[4.4.1 Architecture for RAP Based Model (If used)
[13](#architecture-for-rap-based-model-if-used)](#architecture-for-rap-based-model-if-used)

[4.4.2 CDS View Design [14](#cds-view-design)](#cds-view-design)

[4.5 Tools Used [14](#tools-used)](#tools-used)

[4.6 Report Layout (Output)
[14](#report-layout-output)](#report-layout-output)

[4.7 Report Header & Footer
[15](#report-header-footer)](#report-header-footer)

[4.8 Sort Criteria [15](#sort-criteria)](#sort-criteria)

[4.9 Total Calculation [15](#total-calculation)](#total-calculation)

[4.10 Interactive Capabilities
[15](#interactive-capabilities)](#interactive-capabilities)

[4.11 Report Paper Size [15](#report-paper-size)](#report-paper-size)

[4.12 Variants & Constants
[15](#variants-constants)](#variants-constants)

[4.13 Security Details [15](#security-details)](#security-details)

[4.14 Exception Handling [15](#exception-handling)](#exception-handling)

[4.15 External Calls [15](#external-calls)](#external-calls)

[5 Enhancement Details [16](#enhancement-details)](#enhancement-details)

[5.1 Extension Description
[16](#extension-description)](#extension-description)

[5.2 SAP Standard Object Enhancement
[16](#sap-standard-object-enhancement)](#sap-standard-object-enhancement)

[5.3 Custom Object(s) or Process to be Created or Extended
[16](#custom-objects-or-process-to-be-created-or-extended)](#custom-objects-or-process-to-be-created-or-extended)

[5.3.1 Custom Field Design
[16](#custom-field-design)](#custom-field-design)

[5.4 Screen Layout [16](#screen-layout)](#screen-layout)

[5.5 Field Mapping [16](#field-mapping-1)](#field-mapping-1)

[5.5.1 Output Fields [16](#output-fields-1)](#output-fields-1)

[5.6 Program Flow / Pseudo Code
[16](#program-flow-pseudo-code)](#program-flow-pseudo-code)

[5.7 Required Transaction Code
[17](#required-transaction-code)](#required-transaction-code)

[5.8 Security Details [17](#security-details-1)](#security-details-1)

[5.9 Exception Handling Rules
[17](#exception-handling-rules)](#exception-handling-rules)

[5.10 Attributes [17](#attributes-1)](#attributes-1)

[6 Form Details [18](#form-details)](#form-details)

[6.1 Form Information [18](#form-information)](#form-information)

[6.2 Form Architecture Overview
[18](#form-architecture-overview)](#form-architecture-overview)

[6.3 Form Template Design
[18](#form-template-design)](#form-template-design)

[6.4 Form Attributes [18](#form-attributes)](#form-attributes)

[6.5 Field Mapping [18](#field-mapping-2)](#field-mapping-2)

[6.5.1 Output Fields [18](#output-fields-2)](#output-fields-2)

[6.6 Program Logic [18](#program-logic)](#program-logic)

[6.6.1 Data Source (CDS Based)
[18](#data-source-cds-based)](#data-source-cds-based)

[6.6.2 Data Source (API Call)
[19](#data-source-api-call)](#data-source-api-call)

[6.6.3 Adobe Form Details
[19](#adobe-form-details)](#adobe-form-details)

[6.7 Form Output [19](#form-output)](#form-output)

[6.8 Layout Set [19](#layout-set)](#layout-set)

[6.9 Logos [19](#logos)](#logos)

[6.10 Barcodes [19](#barcodes)](#barcodes)

[6.11 Standard Text [19](#standard-text)](#standard-text)

[6.12 Output Format [20](#output-format)](#output-format)

[6.13 Execution Mode Details
[20](#execution-mode-details)](#execution-mode-details)

[6.14 Miscellaneous Requirements
[20](#miscellaneous-requirements)](#miscellaneous-requirements)

[6.15 Output Management Setup (BRF+)
[20](#output-management-setup-brf)](#output-management-setup-brf)

[6.16 Security Requirements
[20](#security-requirements)](#security-requirements)

[6.17 Exception Handling Rules
[20](#exception-handling-rules-1)](#exception-handling-rules-1)

[7 Workflow Details [21](#workflow-details)](#workflow-details)

[7.1 Workflow Description
[21](#workflow-description)](#workflow-description)

[7.2 Detailed Workflow Information
[21](#detailed-workflow-information)](#detailed-workflow-information)

[7.3 Triggering Event [21](#triggering-event)](#triggering-event)

[7.4 Workflow Diagram [21](#workflow-diagram)](#workflow-diagram)

[7.5 Workflow Step Description
[22](#workflow-step-description)](#workflow-step-description)

[7.6 STEP Logic [22](#step-logic)](#step-logic)

[7.7 Business Objects [22](#business-objects)](#business-objects)

[7.8 Workflow Process Template
[23](#workflow-process-template)](#workflow-process-template)

[7.8.1 Workflow Custom Template
[23](#workflow-custom-template)](#workflow-custom-template)

[7.8.2 Workflow Triggers and start Conditions
[23](#workflow-triggers-and-start-conditions)](#workflow-triggers-and-start-conditions)

[7.8.3 Workflow Terminating Conditions
[23](#workflow-terminating-conditions)](#workflow-terminating-conditions)

[7.8.4 Workflow Approver Determination
[23](#workflow-approver-determination)](#workflow-approver-determination)

[7.8.5 Workflow Tasks [23](#workflow-tasks)](#workflow-tasks)

[7.8.6 Workflow Routing determination
[23](#workflow-routing-determination)](#workflow-routing-determination)

[7.8.7 Workflow e-mail (notification)
[23](#workflow-e-mail-notification)](#workflow-e-mail-notification)

[7.8.8 Email (notification) delivery process design
[23](#email-notification-delivery-process-design)](#email-notification-delivery-process-design)

[7.8.9 Email (notification) text template
[23](#email-notification-text-template)](#email-notification-text-template)

[7.8.10 Deadline monitoring / Escalation
[24](#deadline-monitoring-escalation)](#deadline-monitoring-escalation)

[7.9 Workflow Roles & Authorisation Check
[24](#workflow-roles-authorisation-check)](#workflow-roles-authorisation-check)

[7.10 Customer Enhancements/ User-Exits/ Extensions (if Any)
[24](#customer-enhancements-user-exits-extensions-if-any)](#customer-enhancements-user-exits-extensions-if-any)

[7.11 Other Considerations
[24](#other-considerations)](#other-considerations)

[7.12 Exception Handling
[24](#exception-handling-1)](#exception-handling-1)

[8 Conversion Details [25](#conversion-details)](#conversion-details)

[8.1 File Information [25](#file-information)](#file-information)

[8.2 File Structure [25](#file-structure)](#file-structure)

[8.3 Source / Target System
[25](#source-target-system)](#source-target-system)

[8.4 Data Mapping [25](#data-mapping)](#data-mapping)

[8.5 Selection Screen [25](#selection-screen-1)](#selection-screen-1)

[8.6 Program Flow Logic [25](#program-flow-logic)](#program-flow-logic)

[8.7 Exception Handling
[26](#exception-handling-2)](#exception-handling-2)

[9 Interface Details [27](#interface-details)](#interface-details)

[9.1 Interface Overview [27](#interface-overview)](#interface-overview)

[9.2 Technical Components
[27](#technical-components)](#technical-components)

[9.3 Systems Involved [27](#systems-involved)](#systems-involved)

[9.4 Attributes [27](#attributes-2)](#attributes-2)

[9.5 Interface Steps [28](#interface-steps)](#interface-steps)

[9.6 Scheduling Requirements
[28](#scheduling-requirements)](#scheduling-requirements)

[9.7 Selection Screen [28](#selection-screen-2)](#selection-screen-2)

[9.8 Pre-edit Process [28](#pre-edit-process)](#pre-edit-process)

[9.9 Update Process [28](#update-process)](#update-process)

[9.10 Program Flow and Pseudo Code
[28](#program-flow-and-pseudo-code)](#program-flow-and-pseudo-code)

[9.11 Security Details [29](#security-details-2)](#security-details-2)

[9.12 Exception Handling Rules
[29](#exception-handling-rules-2)](#exception-handling-rules-2)

[9.13 Partner Profile [29](#partner-profile)](#partner-profile)

[9.14 Mapping Document [29](#mapping-document)](#mapping-document)

[10 Data Descriptions [30](#data-descriptions)](#data-descriptions)

[10.1 Existing CDS/ADMP/Tables/Structures
[30](#existing-cdsadmptablesstructures)](#existing-cdsadmptablesstructures)

[10.2 New CDS/ADMP/Tables/Structures
[30](#new-cdsadmptablesstructures)](#new-cdsadmptablesstructures)

[10.3 New Domains [30](#new-domains)](#new-domains)

[10.4 New Data Elements [30](#new-data-elements)](#new-data-elements)

[10.5 Update Method for Tables (If needed)
[30](#update-method-for-tables-if-needed)](#update-method-for-tables-if-needed)

[11 Usage Details [31](#usage-details)](#usage-details)

[12 Technical Unit Test Specifications
[32](#technical-unit-test-specifications)](#technical-unit-test-specifications)

[12.1 Key Test Conditions and Considerations
[32](#key-test-conditions-and-considerations)](#key-test-conditions-and-considerations)

[13 Appendix [32](#appendix)](#appendix)
