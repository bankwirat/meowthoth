# Conversion Details

<!-- TEMPLATE-DERIVED skeleton mirroring official PTTEP S/4HANA TD section 8. Keep every heading. Replace <...> placeholders. Mark unused sections "Not Applicable" with a one-line reason — do not delete them. -->

| Field | Value |
|---|---|
| **Program Name** | <custom load program or migration object, e.g. ZFIAA_CONV_ASSET / Z_FIXED_ASSET> |
| **Transaction Code (if Any)** | <SE38/SA38 for custom program, LTMC/LTMOM for Migration Cockpit, LSMW; or N/A> |
| **Type** | [ ] LTMC (Migration Cockpit) &nbsp; [ ] LSMW &nbsp; [ ] BAPI / Custom ABAP &nbsp; [ ] Direct Input &nbsp; <tick ONE> |
| **Transfer Mechanism** | [ ] File (CSV/XML via AL11) &nbsp; [ ] Staging Tables (DB) &nbsp; [ ] Batch Input (BDC) &nbsp; [ ] Direct Input &nbsp; [ ] BAPI/FM &nbsp; [ ] IDoc &nbsp; [ ] Other: ______ &nbsp; <tick ONE> |
| **Project** | <cutover wave / LTMC project ID, e.g. S4_GO_LIVE_WAVE1> |
| **Object** | <business / migration object loaded, e.g. Fixed Asset (FAA_X_ASSET_MASTER)> |

## File Information

<!-- MANDATORY for File/AL11 & LTMC-File loads. For staging/direct-BAPI loads, write "N/A — <reason>" against the file bullets but keep Variants/Sort if relevant. -->

- **File Locations/File Name:** <app-server path + file name pattern, e.g. /usr/sap/interfaces/conv/in/ZFIAA_ASSET_<YYYYMMDD>.csv>
- **Logical File Names:** <logical file name from tcode FILE, e.g. Z_FIAA_ASSET_IN — no hard-coded paths>
- **Variants:** <saved selection-screen variant(s), e.g. ZFIAA_ASSET_PROD>
- **Legacy File Description:** <source system, content, delimiter, code page, header row Y/N>
- **Legacy File Logical Description:** <record layout / key fields per record>
- **Sort Requirements:** <pre-sort order, or "None">

## File Structure

*Provide details on the file structure to be uploaded – Header, Detail, etc.*

<!-- One table per record type. If single flat structure, state "Single record type (flat), no Header/Detail split". Note delimiter, code page, record-type indicator. -->

**Header (record type '<H>'):**

| Seq | Field Name | Technical Field | Data Type | Length | Key (Y/N) | Mandatory (Y/N) | Description / Format |
|---|---|---|---|---|---|---|---|
| <1> | <PO_NUMBER> | <EBELN> | <CHAR> | <10> | <Y> | <Y> | <...> |
|  |  |  |  |  |  |  |  |

**Detail (record type '<D>'):** <or "N/A — single record type">

| Seq | Field Name | Technical Field | Data Type | Length | Key (Y/N) | Mandatory (Y/N) | Description / Format |
|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |

## Source / Target System

*Provide details on the source and target system for the data upload.*

| Aspect | Source | Target |
|---|---|---|
| System / SID | <legacy ECC PRD / 3rd-party extract> | <S/4HANA S4P> |
| Client | <n/a> | <100> |
| Data owner / responsible | <name/team> | <name/team> |
| Connection / handover | <SFTP drop / AL11 path / staging schema> | <LTMC project / load program> |

**S/4HANA target object(s) written:** <tables/BAPIs/migration object, e.g. ANLA/ANLB via BAPI_FIXEDASSET_CREATE1 / migration object FAA_X_ASSET_MASTER>

## Data Mapping

*Provide details on the data mapping matrix source -> target.*

| Legacy/Source Field | Source Type/Len | Target Field (Tech.) | Target Table/Struct | Target Type/Len | Mandatory (Y/N) | Conversion Rule / Value Mapping | Default if blank | Remarks |
|---|---|---|---|---|---|---|---|---|
| <ASSET_CLASS> | <CHAR(8)> | <ANLKL> | <ANLA> | <CHAR(8)> | <Y> | <Lookup ZCONV_ASSCLASS_XREF> | <–> | <...> |
| <(none)> | <–> | <BUKRS> | <ANLA> | <CHAR(4)> | <Y> | <Constant from sel-screen> | <P100> | <...> |
|  |  |  |  |  |  |  |  |  |

<!-- Reference any cross-reference/value-mapping tables by name (e.g. ZCONV_*_XREF). Flag legacy fields with no S/4 target and S/4-required fields with no legacy source. -->

## Selection Screen

*Describe screen fields, screen texts, logical grouping fields, context sensitive help, etc.*

<!-- MANDATORY for custom-program/LSMW loads. For pure LTMC loads write: "Not Applicable — load driven by LTMC project, no ABAP selection screen." -->

| Field Name | Technical Field Name | Data Type | Length | Type (SO/P/RB/CB/PB) | Mandatory (Yes/No) | Default Value |
|---|---|---|---|---|---|---|
| <File Path> | <P_FILE> | <STRING> | <—> | <P> | <Yes> | <Z_FIAA_ASSET_IN> |
| <Test Run> | <P_TEST> | <CHAR> | <1> | <RB> | <Yes> | <X> |
| <Update Run> | <P_UPD> | <CHAR> | <1> | <RB> | <Yes> | <> |
| <Commit Pkg Size> | <P_PACK> | <INT4> | <—> | <P> | <No> | <500> |

*SO – Select-option | P – Parameter | RB – Radio button | CB – Checkbox | PB – Pushbutton*

## Program Flow Logic

*Describe the upload program flow and pseudo logic to be implemented.*

<!-- Numbered pseudo-logic. MUST cover: read/extract, pre-edit validation, Test vs Update run, transform, load/post per mechanism, commit packaging, reconciliation, re-runnability, rollback. -->

```
1. OPEN file via logical name <Z_FIAA_ASSET_IN> (tcode FILE); read into internal table.
2. PRE-EDIT: validate mandatory fields + XREF lookups (<ZCONV_*_XREF>); collect errors (no posting).
3. IF Test-run: write error/recon log; EXIT.
4. TRANSFORM: apply §Data Mapping conversion rules.
5. LOAD in packages of <P_PACK>:
     map → CALL <BAPI_FIXEDASSET_CREATE1 / RAALTD11 / RFBIBL00 / BDC>
     IF no 'E' in return: BAPI_TRANSACTION_COMMIT WAIT
     ELSE: rollback package, log key + message.
6. RECONCILIATION: read=<N>, created=<M>, failed=<K>.
7. RE-RUN strategy: <reprocess error file only / full re-run idempotent>.
```

## Exception Handling

*Provide details on the list of exceptions to be handled within the implemented logic.*

| # | Exception / Error Condition | Detected at (phase) | Severity (E/W/I) | Message (ID/Text) | Handling Action | Logged where |
|---|---|---|---|---|---|---|
| <1> | <File not found / empty> | <Read> | <E> | <...> | <Abort> | <Job log + error file> |
| <2> | <Mandatory field blank> | <Pre-edit> | <E> | <...> | <Skip record + log> | <Error file> |
| <3> | <XREF lookup failed> | <Pre-edit> | <E> | <...> | <Skip record + log> | <Error file> |
| <4> | <Duplicate key (already in S/4)> | <Load> | <W> | <...> | <Skip / update per rule> | <Error file> |
| <5> | <BAPI / posting error> | <Load> | <E> | <...> | <Rollback pkg + log> | <Error file> |
|  |  |  |  |  |  |  |

<!-- Sub-variant add-ons (fill only the one matching the metadata Type/Mechanism):
- LTMC File/Staging: migration project name, migration object, simulate→migrate evidence, cockpit value-mapping tasks.
- LSMW: project/subproject/object + conversion method (BI/BAPI/IDoc/Direct Input); note one-time use.
- Custom ABAP (BAPI/DI/BDC): BAPI/program/FM name, commit strategy, Test/Update toggle, (BDC) CTU_PARAMS mode.
- IDoc-based: Partner Profile (WE20), message type/basic type, inbound process code.
- File/AL11: logical file name via FILE, code page, processed-file archiving.
-->
