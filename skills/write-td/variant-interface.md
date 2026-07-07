# /write-td — INTERFACE Authoring Module

This module instructs you (the LLM) to produce a fully compliant PTTEP SAP S/4HANA **Interface** Technical Design (TD) document. It mirrors the official template `PTTEP_SHANA_TD_WRICEF ID_Description_V0.X_YYYYMMDD_INTERFACE Template.md` and is grounded in 88 real Interface TDs (FIAP-I-*, GRCAC-I-*, HR-I-*, IM-I-*, PM-I-*, PPM-I-*, BCM-I-*, CO-I-*, FIAA-I-*).

## 0. Core authoring rules (read first)

- **One master, multi-WRICEF template.** Every TD physically contains ALL WRICEF-type sections: 4 Report, 5 Enhancement, 6 Form, 7 Workflow, 8 Conversion, 9 Interface. For an **Interface** WRICEF you FILL sections **1, 2, 3, 9, 10, 11, 12, 13** and mark sections **4–8 as `N/A`** (keep the headings; put `NA` in their stub tables). Do not delete the unused sections.
- **Placeholder tokens.** Use `<Content>` for a not-yet-filled prompt you intend to keep as a stub, and `NA` / `N/A` for genuinely not-applicable. Real corpus docs use both verbatim.
- **WRICEF ID** in the cover, filename and section 1 must match: `<MODULE>-I-<nnn>` (e.g. `FIAP-I-001`, `GRCAC-I-029`, `IM-I-089`, `PM-I-044`). The `-I-` marks Interface.
- **Filename:** `PTTEP_SHANA_TD_<WRICEF ID>_<Description>_V<x.y>_<YYYYMMDD>.md`. FD counterpart is the same with `FD` instead of `TD`.
- **Front matter is mandatory and fixed:** cover (`PTTEP SAP S/4HANA IMPLEMENTATION` / `Technical Specification Document` / `<WRICEF-ID> - <Description>`), the "Guideline to update this document" note, the "BTP / Interface Application – WRICEFs" consolidation table, Document Control (Document Approval + Document Revision History), then the Table of Contents.
- **Reuse the verbatim connectivity constants** seen across the corpus (do not invent new ones): Cloud Connector Location ID `PTTEPRISESCC` (RISE) / `PTTEPLOCALSCC` (local); on-prem host `http://s4dhttps:443` with `sap-client=120`; CPI runtime base `https://integration-suite-dev-3ywew9sp.it-cpi004-rt.cfapps.ap11.hana.ondemand.com/<http|cxf>/<path>`; APIM base `https://pttepapim.test01.apimanagement.ap11.hana.ondemand.com/v1/<module>/<resource>`; credential aliases `SM_S4D_HTTP_BASIC`, `SM_S4D_SFTP_BASIC`, `SM_<sys>_APIGEE_OAuth_ClientCred`, `clientCertAuth4APIM`; SSH key aliases `sshkey_<partner>_sftp`; JMS retry queue `PIPX01`.
- **Reuse the verbatim boilerplate** (do not paraphrase): Logging = "If business critical, email alert will be triggered (Configurable through Externalization Parameters)"; Retry = "No Retry from SAP CPI, Send Again from <Legacy/Concur/ClickNGo>" or "JMS is enabled for retries. The message will be retried 3 more times." or `NA`; Exception = "Call global error email notification process direct adapter in case of business critical is 'Y'".

---

## Section 1 — Object Overview  *(MANDATORY)*

Fill the fixed 2-column table. Every field is expected; leave `Business Owner` blank only if genuinely unknown.

Fields: **WRICEF ID, WRICEF Title, Workstream/Module, WRICEF Detail Description, WRICEF Type, WRICEF Nature, Business Process, Complexity, Priority, SI Functional, SI Developer, Business Owner.**

- `WRICEF Type` keeps the full 6-item list (Report / Interface / Conversion / Enhancement / Form / Workflow) — Interface is the applicable one (bold/implied checked).
- `WRICEF Detail Description` = one sentence naming **direction (Inbound/Outbound), sync/async, source→target, "via SAP CPI"**, and ideally the ABAP class/proxy or OData service.
- `WRICEF Nature` vocabulary: `New` | `Retrofit` | `Retrofit with Change` | `Retrofit from ECC` | `Retrofit from ECC (Change)` | (overloaded) `OData synchronous`.
- `Complexity`: Simple / Medium / Complex (some docs mis-enter `P1` here). `Priority`: P1 / Medium / Low.

Example: `HR-I-002 | Inbound synchronous interface to transfer approved delegation transactions from BC Delegation to SAP S/4HANA via SAP CPI | CROSS | Retrofit with Change | Medium | P1 | SI Functional: Henry Widjojo | SI Developer: Suresh Narra`.

### 1.1 Related Documents  *(MANDATORY)*
3-row table: `No | Document Type | URL / Attachment / Remarks`. Row 1 = BPE document (Blueprint PDF link); Row 2 = the source Functional Spec with a live SharePoint URL whose name mirrors the TD with `FD`. Example: `PTTEP_SHANA_FD_FIAP-I-003_V1.0_20250926.pdf`; `[SHANA]_D2.1_Blueprint_01.01.03 Payables Management (Purchase to Pay)_VF_20250708.pdf`. May also add an Approved CR (Jira) row.

### 1.2 Assumptions  *(CONDITIONAL — usually `<Content>`)*
Free-text bullets or `<Content>`. When filled: add-on/master-data prerequisites, monitoring tooling, reused custom tables. Example: "All vendor master data (BP) must be onboarded on SAP Business Network before interface testing"; "ZFNAAPA092 / ZFNAAPA007 reused".

### 1.3 Dependencies / Constraints  *(MANDATORY — content conditional)*
Either prose business constraints OR a `# | Type | Details` table where `Type ∈ {SOAP, OData, Entity, ABAP WRICEF}`. For OData interfaces the `OData` row = full S/4 service URL, `Entity` row = entity set names, `ABAP WRICEF` row = the dependent ABAP object. Example: `OData | http://s4dhttps:443/sap/opu/odata4/sap/zcrshrui_hri030/srvd_a2x/sap/zcrshrui_hri030/0001/`; `Entity | EmployeeInfo, Organization, OrganizationActing`; `ABAP WRICEF | HR-E-024`.

---

## Section 2 — Development Description

### 2.1 Overview  *(MANDATORY)*
Prose stating the integration objective: what data flows where, in what format, the trigger, and the ABAP class/proxy/OData service/iFlow name. Often followed by embedded flow-diagram images. Example: "Vendor Invoice data from S/4 … converts it to JSON, and sends it to BC Doc Center via HTTP. ABAP Class/Method: ZFIAPXI011." If unknown keep `<Content>`.

---

## Section 3 — Technical Information

### 3.1 Attributes  *(MANDATORY)*
- **3.1.1 Package** — always filled. Give the **SAP CPI Package name** `PTTEP/<App>` (e.g. `PTTEP/BC_Delegation`, `PTTEP/BC_DMService`, `PTTEP/CROSS`) and the **ABAP Package** `Z<DOMAIN>` (e.g. `ZFNA`, `ZSCM`, `ZMNT`, `ZCROSS`).
- **3.1.2 Logical Database** — `N/A` for interfaces.
- **3.1.3 Report Category (Module)** — `N/A`.
- **3.1.4 Security / Authorization** — OData service-binding auth, or monitoring-transaction access (`WE02/WE05/BD87/SRT_MONI/SLG1 access for PTT Digital team`), else `N/A`.

### 3.2 Transaction Volume  *(CONDITIONAL)*
One-line estimate tied to source throughput, or `<Content>`. Example: "~200 changes per day"; "Dependent on number of invoices processed in VIM per day".

### 3.3 Dependencies / Pre-requisites & 3.4 Assumptions  *(stub tables — usually blank `NA`)*
`S/N | Dependency / Pre-requisite Details` and `S/N | Assumptions Detail`.

### 3.5 Technical Flow Diagram  *(MANDATORY)*
Embedded architecture image **plus** a numbered end-to-end hop narrative (the high-level twin of 9.1). Use the canonical 6/7-step boilerplate per sub-variant:
- **Inbound REST/OData:** `1. <App> makes REST call (JSON) to SAP APIM with OAuth2 Token 2. APIM forwards to SAP CPI by REST 3. CPI transforms to OData/XI request 4. request goes through SAP Cloud Connector to S/4HANA backend 5. S/4HANA processes and returns 6. CPI transforms response back to caller`.
- **Outbound SFTP/file:** "S/4HANA generates files into AL11 directory … CPI retrieves via SFTP, archives processed files, transmits to <partner> SFTP".

### 3.6 Terminology  *(OPTIONAL)*
Empty `Term | Description | Abbreviation` table; almost always blank.

---

## Sections 4–8 — Report / Enhancement / Form / Workflow / Conversion  *(N/A for Interface)*
Keep headings; mark `NA` in stub tables. **Exception:** if the interface is delivered via an ABAP **customer-exit/user-exit** (SBN/Ariba CIG case, e.g. FIAP-I-003), document the exit in **Section 5 Enhancement Details** (Project Name `MM06E001`; Method/FM `EXIT_SAPLEINM_002`, `EXIT_SAPLEINM_011`; custom class `zcl_fnaap_ariba_fields` with a Method | Description table). Also, RAP/OData inbound interfaces may use **4.4.1/4.4.2** (Architecture for RAP + CDS View Design) — see Sub-variants.

---

## Section 9 — Interface Details  *(THE CORE — MANDATORY)*

### 9.1 Interface Overview  *(MANDATORY)*
A CPI design-time artifact inventory grouped under four headings, each `Package Name | Object Name`:
- **Integration Flow** — `PTTEP/<App>` + the iFlow name following `IF_<scope>_<src>_<tgt>_<entity>_<MEP>_<dir>_SI` (scope=FNA/CROSS/SCM/MNT/PPM; MEP=Sync/Async; dir=In/Out).
- **Value Mapping** — package + object or `N/A`.
- **Script Collection** — global reusables: `PTTEP/GLB_ScriptCollection → SC_extractTokenfromJSON`, `PTTEP/GLB_ERROR_HANDLING → SC_GLB_ErrorHandling`, else `N/A`.
- **Other** — e.g. `PTTEP/GLB_S4HANA_INBOUND → IF_GLB_CPI_S4HANA_XI_Sync`, else `N/A`.

Examples: `PTTEP/BC_DOCCENTER | IF_FNA_S4_BC_DOCCENTER_ZFIAPXI011_Async_Out_SI`; `PTTEP/BC_FAFE | IF_SCM_FAFE_S4_ReservationDocument_ASYNC_IN`; `IF_CROSS_S4_AC_ZPIPII038_Async_Out_SI_AC`. For a **bidirectional** interface, list both the IN and OUT iFlows.

### 9.2 Technical Components  *(MANDATORY — the single most consistently filled table)*
2-col `Component | Description`. Include every row:
**Interface Name** (the `IF_*` id), **Interface Type** (Synchronous/Asynchronous), **Interface Direction** (Inbound/Outbound), **ABAP Class / ABAP Object** (proxy class, or `XI(<interface>, <namespace>)` / `SOAP(<msg>)` / `Proxy` / OData service), **Interface Trigger** (`Real Time per transaction event` / `Based on event trigger` / `Based on Schedule`), **Frequency** (`Realtime` / `Daily` / `Twice a day (Mid-day and Mid-night)` / `Annual` / `Once a day`), **CPI Endpoint URL** (full cfapps runtime URL `/http/…`, `/cxf/XIDispatcher`, `/cxf/IDocDispatcher`), **Authentication Method** (`OAuth2` / `Basic` / `Certificate Based` / `Public Key` / `User Role`), **Payload Format** (or split `Payload Format (Source)` / `(Destination)`, e.g. JSON→XML; or Flat File / Text File / Encrypted file / iDoc / CSV), **Logging Mechanism** (boilerplate), **Retry Mechanism** (boilerplate).

Example row set: `ABAP Class ZFIAPXI011 | Synchronous | Outbound | Based on event trigger | Real time per transaction event | <cfapps>/http/… | Certificate Based | Source XML / Destination JSON`. For one TD covering multiple iFlows, repeat 9.2 (and 9.3/9.4/9.11/9.14) once per iFlow.

### 9.3 Systems Involved  *(MANDATORY)*
3 rows: `Source System(s)`, `Intermediate System(s)`, `Target System(s)`. Intermediate is almost always `SAP CPI` or `SAP APIM + SAP CPI`. Order encodes direction (S/4 first = outbound; external first = inbound). Examples: `S4HANA → SAP CPI → BC_DOCCENTER`; `ClickNGo → SAP APIM → S4HANA`; `CITIBANK → SAP CPI → S4HANA`.

### 9.4 Attributes  *(MANDATORY for CPI interfaces — repurposed)*
Do **not** use the template's Function Group/Posting Type/BAPI fields for CPI interfaces (leave those blank/`NA`). Instead provide **CPI adapter configuration tables**:
1. Summary: `Configuration (Sender/Receiver) | Adapter Type | Parameter Name | Description | Example Value`.
2. Per-channel detail: `Adapter Type | Parameter Description | Default value | Configured Value | Externalized value`.
3. Externalized Parameter table: `SAP_Sender, SAP_Receiver, Email_To, Email_From, Email_CC, isBusinessCritical (default N), Rec_interface, Rec_Namespace`.

Adapter types: `HTTPS, HTTP, ProcessDirect, XI, OData/HCIOData, SOAP, SFTP, JMS, Mail`. Examples: `Sender ProcessDirect Address /BC_DocCenter/VendorsInvoiceInfo_Async_In_SI`; `Receiver XI Address http://s4dhttps:443/sap/xi/engine?type=entry&sap-client=120 ; Proxy On-Premise ; Location ID PTTEPRISESCC ; Credential Name SM_S4D_HTTP_BASIC`. **SFTP channels** must list: Directory, Address, File Name glob (`*FPCS#5FW*`, `*_ZAUTHXR007_*.txt_*`, `RKPF_*.txt`), Proxy Type, Location ID, Authentication, Credential Name/Private Key Alias, Read Lock Strategy, Empty File Handling, Max Messages per Poll, Timeout, Max Reconnect, Reconnect Delay, Post-Processing=Move File, Archive Directory, Scheduler cron. **JMS** receiver: Queue `PIPX01`, Access Type Non-Exclusive, Expiration Period, Encrypt Stored Message. The classic Function Group/BAPI table is filled only for non-CPI/ABAP-posting cases (BAPI used, e.g. `BAPI_RESERVATION_CREATE1`, `BAPI_GOODSMVT_CREATE`).

### 9.5 Interface Steps  *(MANDATORY — the narrative core / de-facto pseudo-code)*
Header lines `Main Integration Process` + `Integration Process - <iFlow name>`, an iFlow screenshot, then a numbered/tabular BPMN walkthrough. Two styles: (a) `Step No. | iFlow Component/Step | Description`; (b) `No. | Step Name | Type` listing concrete CPI step types (Start Event, Content Modifier, Router, Request Reply, Process Call, Message Mapping, JSON↔XML Converter, Iterating/General Splitter, Persist, Filter, getToken, PGPEncryptor, Error Start/End). Standard step names: `CM_SetMailData`, `Set Header`, `Router_BusinessCritical` (`Route_SendEmail = ${header.isBusinessCritical}='Y'`), ProcessDirect `/s4hana_xi` (sync) / `/s4hana_xi_async` (async) / `/EmailAlert`. Sub-process tables for Request/Response Message Mapping. **Outbound file:** describe AL11 pickup → Router (skip files, e.g. exclude `*ZAUTHXR007_ROLETCODE_SUB_*.txt`) → PGP encrypt → SFTP send. **Synchronous round-trip:** add a `Response Message Mapping` step.

### 9.6 Scheduling Requirements  *(CONDITIONAL)*
`<Content>` for event/real-time interfaces; for scheduled SFTP/file interfaces state cadence/cron. Examples: "Run Daily (polling interval: 1 minute)"; "Twice a day (Mid-day and Mid-night)"; cron `0/10 * 0-23 ? * *`.

### 9.7 Selection Screen  *(OPTIONAL — usually `<Content>`)*
Only relevant if an ABAP extractor report drives the file (AL11/SFTP). Otherwise `<Content>`.

### 9.8 Pre-edit Process & 9.9 Update Process  *(OPTIONAL — usually blank)*
`9.8`: `Pre-Edit Program Name(s) | Pre-edit Parameters | Input/Output Directory & Filename | Pre-edit Logic`. `9.9`: `Update Program Name(s) | Transfer Mechanism | Update Parameters | Update Logic`. Fill only for file-based AL11 interfaces; else leave blank.

### 9.10 Program Flow and Pseudo Code  *(CONDITIONAL)*
`<Content>`/`NA` for pure-CPI passthroughs. **REQUIRED when an ABAP proxy/BAPI posts data**: numbered pseudo-logic — receive XML payload via named structure → validate (e.g. check DiW number not already in `RESB-RSNUM`) → populate header/items (`BAPIRKPFC`/`BAPIRESBC`) → call BAPI → COMMIT → build `BAPIRETURN` log → send to outbound interface; include batching (split >5000 records) and `BAPI_GOODSMVT_CANCEL` compensation where relevant. For RAP/OData inbound, the logic may live in 4.4: Service Binding → Service Definition → CDS → AMDP SQLScript.

### 9.11 Security Details  *(MANDATORY — content usually filled)*
Split **SENDER** and **RECEIVER** blocks. Each has Security Materials / KeyStore (`Name | Type | File`) and a Security table: `Transport Level Security | Message Level Security | Authentication | Authorization`. Transport = HTTPS/HTTP/SFTP; Message Level = `XI 3.0` or `N/A`; Authentication = Certificate Based / OAuth2 / Basic / Public Key / User Role / API key. KeyStore Name references CPI credential/key alias (`SM_S4D_HTTP_BASIC`, `clientCertAuth4APIM`, `sshkey_<partner>_sftp`).

### 9.12 Exception Handling Rules  *(MANDATORY)*
Header `Local Integration Process - LIP Exception Sub Process` + diagram, then the 3 boilerplate bullets: (1) create content modifier and configure the business-critical externalize parameter; (2) add router and check for business critical; (3) call global error email notification ProcessDirect adapter when `isBusinessCritical = 'Y'`. Content Modifier builds the standard XML `<Error>` envelope (`PackageName/IFlowName/StepID/ErrorResponseCode/ErrorDetails/MessageID/CorrelationID/DateTime`). For async, add `Router_MaxcountCheck: ${header.SAPJMSRetries} > ${header.maxJMSRetries}`. `NA` only for thin inbound API docs.

### 9.13 Partner Profile  *(CONDITIONAL — iDoc only)*
**`NA` for REST/OData/Proxy/SFTP interfaces.** For **iDoc** interfaces give `Message Type` and `Basic Type` (e.g. `Message Type: ZMBGMCR`, `Basic Type: ZMBGMCR03`) and the partner-profile directories to maintain for i/b and o/b.

### 9.14 Mapping Document  *(MANDATORY — `NA` only for trivial file passthroughs)*
Per-mapping header `PARAMETER | VALUE` table: `Name of Mapping` (`<Src>_TO_<Tgt>_MM.mmap`), Description, Name of Source/Target Messages, Name of Source/Target Files (`.wsdl`/`.xsd`/`.edmx.xml`). Then a `SOURCE | Mapping | TARGET` (or `TARGET | MAPPING | SOURCE`) field-level table of XPath rows. Mapping values: `Direct Mapping`, `Transformation logic applied`, `Token Logic Applied`, or CPI graphical functions `mapWithDefault()`, `trim()`, `const()`, `iFS()`, `stringEquals()`, `TransformDate("yyyy-MM-dd","dd.MM.yyyy",…)`, `concat()`, `SplitByValue()`, `useOneAsMany()`, `GetTokenWithPayloadDocCenter()`, `customFunc1-4()`. Paths use ns prefixes: source `/ns0:<Msg>/I_<Msg>/item/<FIELD>`, target BAPI structures `/ns1:BAPI_RESERVATION_CREATE1/RESERVATIONHEADER/…`. Document Request and Response mappings separately for sync round-trips.

### 9.15 API Management  *(EXTRA — CONDITIONAL: present for APIM/APIGEE-fronted REST/OData inbound)*
Not in the canonical 9.x list but standard for APIM-fronted interfaces; mark `NA` if not exposed via APIM. Contents: APIM block `APIM URL | Token url | Client id | Client secret | Grant_type (client_credentials) | API Type (REST) | Host name | Whitelisted IPAddress`; a `Proxy Details` table (`Name | Title | Host Alias | Short Text | API Base Path | Version | API Proxy URL`); Proxy & Target endpoint screenshots; and a `# | Policy Type | Policy Name | Description` Policies List. Reuse the standard APIGEE policy chain verbatim: `StatisticsCollector; OAuthV2 VerifyAccess; KeyValueMapOperations getAllowedIPs; Javascript verifyIP; RaiseFault InvalidIP; XMLThreatProtection CheckXMLThreat; JSONThreatProtection checkJSonThreat; RegularExpressionProtection checksqlthreat; ServiceCallout scCSRF; AssignMessage amCSRF/RemoveAuthHeader; defaultRaiseFaultPolicy`.

---

## Section 10 — Data Descriptions  *(usually blank for interfaces)*
Keep 10.1–10.5 skeleton; mark `<Content>`/`NA`. Interfaces reuse existing structures and own no new DDIC objects (those belong to the partner ABAP WRICEF). 10.1 Existing, 10.2 New CDS/Tables (with Expected Size + Key Field(s)), 10.3 New Domains, 10.4 New Data Elements, 10.5 Update Method. Note numbering variant: HR-I-026 nested these as 9.16–9.20.

## Section 11 — Usage Details  *(MANDATORY — content conditional)*
Prompts: Frequency & Timing of Run / Expected Transaction Volume / Triggering Event / Processing Requirements / Distribution. For REST APIs, write a concise block: consuming app, **APIM URL**, **Authentication**, and a **Sample Payload JSON**. Example: "This is REST service triggering from DMService. APIM url: …/v1/pm/Notifications ; Authentication: OAuth2 ; Sample Payload: {…}". For file interfaces (best example HR-I-026): cadence, prerequisite ABAP program that must finish first (e.g. `HR-E-024`), file count/size/row limits, archive path.

## Section 12 — Technical Unit Test Specifications  *(MANDATORY — content usually filled)*
**12.1 Key Test Conditions and Considerations**: bulleted positive/negative conditions (valid input → correct list; invalid/missing mandatory → validation error) OR enumerated `Condition N — <name>` blocks for file flows. Always end with a SharePoint link to the UT workbook `PTTEP_SHANA_UT_<WRICEF>.xlsx` and the note "Please refer to Unit Test Plan Document".

## Section 13 — Appendix  *(OPTIONAL)*
`<Content>` / `NA`; emails, screenshots, related comms.

---

## Sub-variants — pick one (or document multiple iFlows in one TD)

1. **Inbound Synchronous REST/OData via APIM + CPI** (PM-I-044/045/046/047, HR-I-002, FIAP-I-086): JSON in → CPI JSON-to-XML → S/4 via XI/SOAP/Proxy (sync) → response mapping XML-to-JSON back. **MUST have:** 9.15 API Management (proxy + OAuth2 block + Policies List), Sender HTTPS + Receiver XI/SOAP adapter config in 9.4, Request **and** Response mapping in 9.14, OAuth2/Certificate auth in 9.11, Sample Payload in 11. RAP-backed ones (FIAP-I-086 OData V4) **MUST** also fill 4.4.1/4.4.2 (CDS Interface/Consumption views `ZI_*`/`ZC_*`, Service Definition `ZSRV_*`/`Z<MOD>UI_*`, Service Binding `Z<MOD>API_*`, AMDP `ZCL_*`) and Dependencies 1.3 with OData URL + Entity sets.
2. **Inbound/Outbound Asynchronous with JMS retry** (IM-I-089, IM-I-134/135): **MUST have** Retry = "JMS is enabled for retries…", JMS receiver `PIPX01` in 9.4, ProcessDirect `/s4hana_xi_async`, and `Router_MaxcountCheck` in 9.12. Bidirectional → separate IN + OUT iFlows, each with its own 9.2/9.3/9.4/9.11/9.14.
3. **Outbound Asynchronous SFTP flat/encrypted file from AL11** (FIAP-I-092/093/109, HR-I-026, GRCAC-I-022/028/029): **MUST have** SFTP adapter parameter tables in 9.4 (Directory, File Name glob, Private Key Alias `sshkey_<partner>_sftp`, Archive Directory, Max Messages per Poll, Scheduler cron), a **PGPEncryptor** step in 9.5, 9.6 Scheduling filled, Public Key auth in 9.11, and the prerequisite extractor program named in 11. 9.15 = `NA`.
4. **Inbound Asynchronous SFTP file pickup from bank/partner** (FIAP_I_074 Citibank, BCM-I-047/048/049): **MUST have** Sender SFTP with file glob (`*FPCS#5FW*`), the posting ABAP program (`FIAP-E-075`) named, Public Key auth.
5. **iDoc via CPI IDocDispatcher / standard partner profile** (CO-I-019/054, IM-I-062): **MUST have** 9.13 Partner Profile filled (Message Type + Basic Type), CPI endpoint `/cxf/IDocDispatcher`, iDoc payload format.
6. **SOAP/Proxy outbound via XIDispatcher** (IM-I-066 SMART, PM-I-052 MSM): **MUST have** ABAP proxy class (`ZMM_CO_…_SYN_OUT_SI`), endpoint `/cxf/XIDispatcher` or `/sap/bc/srt/scs/sap/<service>?sap-client=120`, certificate auth.
7. **Outbound via SAP Business Network (Ariba CIG)** (FIAP-I-003): delivered through standard CIG add-on IDoc/Proxy↔cXML + an ABAP **customer-exit** → document the exit in **Section 5** (Project `MM06E001`, `EXIT_SAPLEINM_002/011`, class `zcl_fnaap_ariba_fields`), not a custom CPI iFlow. 9.13 = `NA` (uses exits, not partner profile).
8. **Consolidated multi-WRICEF Interface-Application doc** (PM-I-109): fill the front-matter "BTP / Interface Application – WRICEFs" table with all grouped WRICEFs and repeat section 9 per interface.

---

## Common mistakes / N/A guidance

- **Sections 4–8** → `N/A` for Interface (keep headings). Only fill **5** when a user-exit/BAdI delivers the interface; only fill **4.4** when RAP/OData backs it.
- **9.13 Partner Profile** → `NA` unless the sub-variant is **iDoc**.
- **9.15 API Management** → `NA` unless fronted by SAP APIM/APIGEE.
- **9.4 Function Group/Posting Type/BAPI** classic fields → leave blank/`NA` for CPI interfaces; use the CPI adapter-config matrices instead.
- **9.7/9.8/9.9** → blank/`<Content>` unless a file-based AL11 extractor is involved.
- **9.10** → don't leave blank if an ABAP proxy/BAPI actually posts data; pseudo-code is required there.
- **Section 10** → blank for interfaces (no new DDIC objects).
- Do **not** invent endpoints, credential aliases, or Location IDs — reuse the corpus constants.
- Do **not** paraphrase the Logging / Retry / Exception boilerplate.
- Ensure WRICEF ID is consistent across filename, cover, and section 1; Document Revision History first row is always `1.0 | Creation of document`.

## Must-have checklist (before sign-off)

- [ ] Filename, cover, and Section 1 all carry the identical WRICEF ID in <MODULE>-I-<nnn> form (e.g. FIAP-I-001); filename = PTTEP_SHANA_TD_<WRICEF>_<Desc>_V<x.y>_<YYYYMMDD>.md
- [ ] Front matter present: cover (PTTEP SAP S/4HANA IMPLEMENTATION / Technical Specification Document / <WRICEF>-<Desc>), Guideline note, BTP/Interface-Application WRICEFs table, Document Approval table, Document Revision History (first row 1.0 'Creation of document'), Table of Contents
- [ ] Section 1 Object Overview table fully filled (WRICEF Type shows Interface; Detail Description states direction + sync/async + source→target + 'via SAP CPI'); 1.1 Related Documents links the FD; 1.3 Dependencies filled (OData URL/Entity/ABAP WRICEF where applicable)
- [ ] 3.1.1 Package gives both SAP CPI package PTTEP/<App> and ABAP package Z<DOMAIN>; 3.1.2/3.1.3 = N/A
- [ ] 3.5 Technical Flow Diagram has an architecture image plus the numbered end-to-end hop narrative using the corpus connectivity constants (APIM → CPI → Cloud Connector PTTEPRISESCC → S4 host http://s4dhttps:443 sap-client=120)
- [ ] Sections 4-8 marked N/A (Section 5 filled only if a user-exit/BAdI delivers the interface; 4.4 filled only for RAP/OData inbound)
- [ ] 9.1 Interface Overview lists the CPI iFlow under Integration Flow with name IF_<scope>_<src>_<tgt>_<entity>_<Sync|Async>_<In|Out>_SI and package PTTEP/<App>; Value Mapping/Script Collection/Other filled or N/A
- [ ] 9.2 Technical Components fully populated: Interface Name, Type, Direction, ABAP Class/Object, Trigger, Frequency, CPI Endpoint URL (cfapps runtime), Authentication, Payload Format, Logging boilerplate, Retry boilerplate
- [ ] 9.3 Systems Involved has Source/Intermediate(=SAP CPI or SAP APIM+SAP CPI)/Target with order matching direction
- [ ] 9.4 Attributes uses CPI Sender/Receiver adapter-configuration tables (Default/Configured/Externalized) including SFTP/JMS parameters where applicable; classic Function Group/BAPI fields not misused
- [ ] 9.5 Interface Steps has an iFlow screenshot and a numbered/tabular BPMN walkthrough of the CPI steps (and PGPEncryptor for outbound files, Response Mapping for sync round-trips)
- [ ] 9.10 Program Flow/Pseudo Code provided whenever an ABAP proxy/BAPI posts data (BAPI call, validation, COMMIT, BAPIRETURN, batching/cancel)
- [ ] 9.11 Security Details split into SENDER and RECEIVER blocks with KeyStore + Transport/Message-Level/Authentication/Authorization, referencing real credential aliases (SM_S4D_HTTP_BASIC, clientCertAuth4APIM, sshkey_<partner>_sftp)
- [ ] 9.12 Exception Handling Rules has the LIP Exception Sub Process + the three boilerplate bullets ending in 'Call global error email notification process direct adapter in case of business critical is Y'
- [ ] 9.13 Partner Profile = NA unless iDoc; if iDoc, Message Type + Basic Type given
- [ ] 9.14 Mapping Document present (or NA only for trivial file passthrough): mapping-metadata table (.mmap, source/target messages + WSDL/XSD) plus SOURCE|Mapping|TARGET XPath rows with Direct Mapping or named CPI functions
- [ ] 9.15 API Management present for APIM/APIGEE-fronted REST/OData (APIM URL + OAuth2 token block + Proxy Details + standard APIGEE Policies List), else NA
- [ ] Section 10 Data Descriptions = N/A/blank (no new DDIC objects for interfaces)
- [ ] Section 11 Usage Details filled (REST: consuming app + APIM URL + Auth + Sample Payload JSON; file: cadence + prerequisite extractor program + archive path)
- [ ] 12.1 Key Test Conditions has positive/negative conditions and a SharePoint link to PTTEP_SHANA_UT_<WRICEF>.xlsx with the Unit Test Plan note
- [ ] Logging/Retry/Exception boilerplate quoted verbatim; no invented endpoints, credential aliases, or Location IDs
