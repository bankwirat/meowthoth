# Report Details

  -----------------------------------------------------------------------
  Program Name      
  ----------------- -----------------------------------------------------
  Transaction Code  

  -----------------------------------------------------------------------

## Selection-Screen

*Provide details on the selection screen for the Report*

+----------+-----------+------+--------+-----------------+-----------+-----------+
| Field    | Technical | Data | Length | Type            | Mandatory | Default   |
| Name     | Field     | Type |        | (SO/P/RB/CB/PB) |           | Value     |
|          | Name      |      |        |                 | ( Yes /   |           |
|          |           |      |        |                 | No )      |           |
+==========+===========+======+========+=================+===========+===========+
|          |           |      |        |                 |           |           |
+----------+-----------+------+--------+-----------------+-----------+-----------+
|          |           |      |        |                 |           |           |
+----------+-----------+------+--------+-----------------+-----------+-----------+

**Note**: Below are the different types that can be used:

  ---------------------------------------------------------------------------
  ***SO** --       ***P** --     ***RB** --     ***CB** --     ***PB** -
  Select-option*   Parameter*    Radio button*  Checkbox*      Pushbutton*
  ---------------- ------------- -------------- -------------- --------------

  ---------------------------------------------------------------------------

## Selection Validation

*Provide validation rules if any to be implemented for the selection
based on screen.*

  -----------------------------------------------------------------------
  Description      Validation
  ---------------- ------------------------------------------------------
                   

                   

                   
  -----------------------------------------------------------------------

## Field Mapping

### Output Fields

*Provide the list of output fields*

  ------------------------------------------------------------------------
  Field Name    Table Field     Remarks
  ------------- --------------- ------------------------------------------
                                

                                

                                
  ------------------------------------------------------------------------

## Program Flow and Processing Logic

*Provide detail report development flow and program pseudo logic to be
implemented*

\<Content\>

### Architecture for RAP Based Model (If used)

*For new RAP based implementation, provide details being implemented and
CDS view design*

  ------------------------------------------------------------------------
  Layer             Component                  Technology
  ----------------- -------------------------- ---------------------------
  Data Source       CDS View (I\_\* views or   Core Data Services (CDS)
                    custom)                    

  Data Model        Interface + Consumption    ZI\_\* and ZC\_\* views
                    CDS                        

  Behavior          Read-only RAP behavior     No create/update/delete
  Definition                                   

  Service           OData V4 interface         ZSRV\_\*
  Definition                                   

  Service Binding   UI (UI annotation +        List Report (Fiori
                    binding)                   Elements)

  UI                Fiori Elements (No UI5     Smart filter bar, smart
                    coding)                    table
  ------------------------------------------------------------------------

### CDS View Design

#### Interface View 

Provide details for below -

- View Name:

- Purpose:

- Annotations:

- Join Logic:

#### Consumption View

Provide details for below -

- View Name:

- Purpose:

- Annotations:

#### Behaviour Definition

*Provide details on the behaviour definition*

\<Content\>

#### Service Definition & Binding Service Definition

*Provide details on the binding service definition*

\<Content\>

#### Service Binding

*Provide details on the service binding.\
Example:*

- Binding Type: OData V4 - UI

- Preview via Fiori Elements List Report Template

- Service activated in /n/IWFND/MAINT_SERVICE or ADT

## Tools Used

  -----------------------------------------------------------------------
  Tool                          Usage
  ----------------------------- -----------------------------------------
  ADT (Eclipse)                 Create CDS views, service def

  Custom Fields/Logic (GUI)     Optional -- field extension

  Fiori Elements Template       UI auto generated

  Gateway Client                Test OData service
  (/IWFND/GW_CLIENT)            
  -----------------------------------------------------------------------

## Report Layout (Output)

*Provide details on the report output*

\<Content\>

**\**

## Report Header & Footer

*Provide details on the specific requirements to be fulfilled for Report
Header and Footer*

\<Content\>

## Sort Criteria

*Provide details if any default sort criteria to be applied*

\<Content\>

## Total Calculation

*Provide details on how the totals is to be displayed -- subtotals, or
grand totals etc.*

\<Content\>

## Interactive Capabilities

*Provide details on specific UI Behaviour to be implemented*

\<Content\>

## Report Paper Size

*Provide details on any specific Report page requirements to be set for
output*

\<Content\>

## Variants & Constants

*Provide list of variants, Constants to be set for this Report.*

\<Content\>

## Security Details

*Provide the details of any authorisation / security related details to
be implemented*

\<Content\>

## Exception Handling

*Provide details on the list of exceptions being handled*

\<Content\>

## External Calls

  -----------------------------------------------------------------------
  External Form Calls:  
  --------------------- -------------------------------------------------
  Called Transactions:  

  Function Group:       

  Function Calls:       
  -----------------------------------------------------------------------
