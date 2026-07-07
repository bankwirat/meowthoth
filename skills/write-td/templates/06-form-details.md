# Form Details

## Form Information

  -----------------------------------------------------------------------
  Form Name      
  -------------- --------------------------------------------------------
  Form           
  Description    

  Type           SAPScript Smart Forms Adobe Forms
  -----------------------------------------------------------------------

## Form Architecture Overview

*Provide high level view on Form trigger flow. Sample below*

SAP S/4HANA

- Billing Document (VBRK/VBRP)

- BRF+ Output Determination (ZINV)

- Adobe Form: ZF_BILLING_INVOICE

- Output: Email / Print / Archive (xECM)

## Form Template Design

  -----------------------------------------------------------------------
  Attribute                Value
  ------------------------ ----------------------------------------------
  Adobe Form Name          

  Interface                

  Layout Tool              Adobe LiveCycle Designer / BAS

  Page Format              A4 Portrait

  Language Support         EN / MY / TH

  Output Channels          Email, Print, Archive
  -----------------------------------------------------------------------

## Form Attributes

  -----------------------------------------------------------------------
  Object                              Name
  ----------------------------------- -----------------------------------
                                      

                                      

                                      
  -----------------------------------------------------------------------

## Field Mapping

### Output Fields

  -----------------------------------------------------------------------
  Field Name              Table Field             Remarks
  ----------------------- ----------------------- -----------------------
                                                  

                                                  

                                                  

                                                  
  -----------------------------------------------------------------------

## Program Logic

*Provide detailed program logic to trigger form (print program)*

\<Content\>

### Data Source (CDS Based)

**CDS View Name:**

**Based on:** *\<list of interface views\>*

[Details on CDS View:]{.underline}

### Data Source (API Call)

*Provide details on the API call used to trigger the FORM*

*Example below:*

- Use API_BILLING_DOCUMENT_SRV via RAP OData service

- Triggered by Output Determination

### Adobe Form Details 

*Provide details on the adobe form development and technical
implementation*

  -----------------------------------------------------------------------
  Tool                Adobe LiveCycle Designer / BAS
  ------------------- ---------------------------------------------------
  Binding Method      Schema from Interface CDS

  Dynamic Table       Invoice items table (repeatable rows)

  Translations        Managed via Form Text Elements

  Version Control     Enabled in SFP transaction
  -----------------------------------------------------------------------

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

*Describe changes to the layout set in terms of paragraph formats,
windows, page windows, page sequence, pages and character formats.*

\<Content\>

## Logos

*Provide the location of the bitmap file (.bmp, .tif, .pcx) or standard
text ID.*

\<Content\>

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

\<Content\>

## Security Requirements

*Provide details on the security requirements to be implemented*

\<Content\>

## Exception Handling Rules

*Describe the exception handling processes to support the rules
specified in the Functional Specification. Include any error conditions,
error messages, return codes, etc.*

\<Content\>
