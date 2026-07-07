## Module: COMMON SECTIONS (every TD, all WRICEF variants)

These sections appear in **every** PTTEP S/4HANA Technical Design (TD), regardless of WRICEF type (Report / Interface / Conversion / Enhancement / Form / Workflow). The per-type body lives in sections 4–9; this module covers the wrapper: front matter, **1 Object Overview**, **2 Development Description**, **3 Technical Information**, and **10–13** (Data Descriptions, Usage Details, Unit Test Specs, Appendix).

The cover-page guideline states it explicitly: *"Sections common to each WRICEF type are – Section 1, 2, 3 … Section 10, 11, 12."* Author every common section in every doc. Where a section does not apply to the WRICEF, write **N/A** (or **NA**) — do **not** delete the heading or table. Unfilled-but-expected content uses the literal placeholder token `\<Content\>` (angle brackets escaped in markdown).

> RENUMBERING WARNING (SAC-Report variant only): SAC docs repurpose Section 3 and shift the "10-block" up. In SAC TDs, **Data Descriptions → Section 5**, **Usage Details → Section 6**, **Unit Test → Section 7**, **Appendix → Section 8**, and **3.1.2 "Logical Database" → "Dataset / Datamart"**. The canonical numbering below is the non-SAC mega-template; note SAC equivalents inline.

---

### FRONT MATTER (precedes Section 1, every doc)

**Cover page** — mandatory, fixed boilerplate.
- Cover image (`image4.png`), then bold lines: `PTTEP SAP S/4HANA IMPLEMENTATION`, `Technical Specification Document`, then `<WRICEF ID> - <Description>` as the title.
- **Guideline to update this document** block (verbatim, never edited): "Do not add new sections or change the template without proper document change approval", "Mark N/A for general sections…", and the "Sections common to each WRICEF type are – Section 1,2,3 / Section 10,11,12" note.
- **BTP / Interface Application – WRICEFs** consolidation table (Module | WRICEF No | Description). Filled only when several WRICEFs are consolidated under one Interface-Application doc; otherwise left blank.

**Document Control Information** — mandatory.
- **Document Approval** table: Action | Name | Position | Date. Four fixed rows: `Prepared by:` (= the SI developer/author, real name + position + DD/MM/YYYY), `Validated by: <ACN Team Lead>`, `Reviewed by: <PTTEP Tech Team>`, `Endorsed by: <PTTEP Tech Lead>`. The three reviewer rows keep the angle-bracket role tokens and `DD/MM/YYYY` placeholders.
- **Document Revision History** table: Version | Amendment / Change | Changed By | Reviewer | Date. First row always `1.0 | Creation of document | … | … | DD/MM/YYYY`. Subsequent rows (`1.1`, blanks) left empty until revised. Dates are DD/MM/YYYY.
- Closing NOTE: "Any subsequent revisions after the document is finalised and signed off must have the section changes listed out above."

**Table of Contents** — mandatory, auto-generated; lists all sections 1–13 (or 1–8 for SAC).

---

### 1 Object Overview — MANDATORY (always filled, every doc)
Two-column attribute table keyed on `WRICEF ID`. This is the single most reliably-filled section across every variant. Fields (left column verbatim):

| Field | What to write |
|---|---|
| WRICEF ID | `<MODULE>-<LETTER>-<NNN>`, matches the filename. Must agree with the title. (SAC quirk: written `SACR-R-1nn` inside this table even when file/title say `SAC-R-1nn`.) |
| WRICEF Title | Short object name; for interfaces often the CPI iFlow technical name itself. |
| Workstream/Module | Functional area: `FNA/FIAP`, `SCM`, `MNT`, `PPM/PS`, `GRCAC`, or for SAC always `FNA/GR - SACR`. |
| WRICEF Detail Description | 1–4 sentence purpose statement. Interfaces: name direction (Inbound/Outbound), sync/async, source→target, "via SAP CPI". Reports/SAC: why the standard solution cannot meet the need. Often italicised. |
| WRICEF Type | Fixed six-item checklist `Report / Interface / Conversion / Enhancement / Form / Workflow` — the applicable one bolded/ticked (frequently left unmarked in markdown). |
| WRICEF Nature | `New` / `Retrofit from ECC` / `Retrofit from ECC (Change)` / `Retrofit with Change`; SAC uses `SAC-Report`. |
| Business Process | BPE process name/code, or blank. |
| Complexity | `Simple` / `Medium` / `Complex` (occasionally `P1` mis-entered). |
| Priority | `P1` (most common) / Medium / Low. |
| SI Functional | Named functional consultant, or blank. |
| SI Developer | Named developer/author (= Prepared by). |
| Business Owner | Named business owner (e.g. `Group Reporting Accountant`), or blank. |

Real example: `WRICEF ID: PM-I-085 | Title: SAP PM DM-Service: Get Order Time Confirmation Detail API | Module: MNT | Nature: Retrofit from ECC | Complexity: Medium | Priority: P1 | SI Developer: Pabbu Sreenu`.

#### 1.1 Related Documents — MANDATORY (table always present)
Italic guideline first: *"This section is used to list the related documents for Business Process design, Key Design Decision (KDD) and solution design…"*. Then a numbered table.
- Columns: **No | Document Type | URL / Attachment / Remarks**.
- Standard rows: `1 | BPE document |`, `2 | Previous Functional Specification doc |`, `3 | |`. SAC docs relabel row 1 `SAC Report Technical Design doc`.
- When filled, the FD/BPE cells hold SharePoint hyperlinks. FD filename mirrors the TD: `PTTEP_SHANA_FD_<WRICEF>_<desc>_V<x.y>_<YYYYMMDD>.{docx|pdf}`; BPE is `[SHANA]_D2.1_Blueprint/BPE_<code> <name>_VF_<date>.pdf`.

#### 1.2 Assumptions — MANDATORY heading; content OPTIONAL
Italic guideline: *"…list the key assumptions … in designing the RIEFW item."* Then either a bullet/numbered list of assumptions or `\<Content\>` / `N/A`. SAC almost always `N/A`; interfaces usually `\<Content\>`.

#### 1.3 Dependencies / Constraints — MANDATORY heading; content OPTIONAL
Italic guideline: *"…list the key dependencies and/or constraints… Put 'Not Applicable' in case section does not apply."* Then a numbered list, or a small `# | Type | Details` table (Type vocabulary: `SOAP`, `OData`, `Entity`, `ABAP WRICEF`), or `Not Applicable` / `N/A`.

---

### 2 Development Description → 2.1 Overview — MANDATORY heading; content USUALLY filled
One short paragraph of the high-level development objective. Italic guideline: *"Provide an overview of high-level development objective and requirement to be fulfilled using this WRIEF."* Reports/SAC restate the report purpose (often echoing the Detail Description). Interfaces frequently drop concrete technical names here: `Service Name`, `ABAP Proxy Name`, `Class Name`. May be `\<Content\>` in early drafts.

---

### 3 Technical Information — MANDATORY

#### 3.1 Attributes
Four sub-headings, all mandatory headings:
- **3.1.1 Package** — most reliably filled. ABAP package in `Z<DOMAIN>` namespace (`ZFNA`, `ZSCM`, `ZMNT`, `ZPPM`, `ZBW` for SAC/BW). Interfaces also give the CPI package `PTTEP/BC_<System>`. SAC: always `ZBW`.
- **3.1.2 Logical Database** — usually `N/A` / `\<Content\>` (interfaces/reports rarely use one). **SAC replaces this heading with "3.1.2 Dataset / Datamart"** = the BW Query technical name(s), e.g. `ZBIFNAGRIQ022_Q007`.
- **3.1.3 Report Category (Module)** — module code; `N/A` for interfaces. SAC: `FNA/GR - SACR`.
- **3.1.4 Security / Authorization** — for interfaces: OData service-binding auth / monitoring-tcode access. **SAC expands this into a fixed four-part boilerplate skeleton** (never filled, each with `<Security Control considerations 1/2>` bullets): `3.1.4.1 S/4HANA Security Controls`, `3.1.4.2 FIORI Catalogue Security Controls`, `3.1.4.3 BTP Security Control`, `3.1.4.4 GRC Access Risk Control`.

#### 3.2 Transaction Volume — heading mandatory; content RARE
One-line qualitative/quantitative estimate (`Low/Medium/High`, `~200/day`) or `\<Content\>`.

#### 3.3 Dependencies / Pre-requisites — heading mandatory; table USUALLY blank
Empty two-column table: **S/N | Dependency / Pre-requisite Details**. Distinct from 1.3.

#### 3.4 Assumptions — heading mandatory; table USUALLY blank
Empty two-column table: **S/N | Assumptions Detail**. Distinct from 1.2 (technical-level).

#### 3.5 Technical Flow Diagram — MANDATORY (most reliably differentiated section)
An embedded architecture image (`image7.png`/`image4.png`/`.emf`) plus a numbered end-to-end "Steps:" narrative. Interface canonical 6–7 step boilerplate: legacy/source REST-or-JSON call to SAP APIM with OAuth2 → APIM forwards to CPI → CPI transforms (JSON↔XML / XI request) → through SAP Cloud Connector (`PTTEPRISESCC`) to S/4HANA backend → S/4 processes → CPI maps response back. SAC standard sentence: *"The below shows flow diagram show data flow from Source system to BW/4HANA till SAC Reporting."*

#### 3.6 Terminology — heading mandatory; table USUALLY blank
Empty three-column table: **Term | Description | Abbreviation**. Filled only when many acronyms.

---

### 10 Data Descriptions — MANDATORY heading; sub-tables RARELY filled (SAC: Section 5)
Italic guideline: *"Describe new tables, structures, domains, data elements, and changes to existing DDIC objects. For existing tables/structures, all new fields are inserted at the end of the DD table."* Then `\<Content\>` and five sub-tables. For interfaces these are almost always empty (data objects owned by the partner ABAP WRICEF); SAC marks them `N/A` since SAC reports create no DDIC objects (except 5.1).

- **10.1 Existing CDS/ADMP/Tables/Structures** — `Object Name:` header row, then **Field Name | Data Element | Domain | Description**.
- **10.2 New CDS/ADMP/Tables/Structures** — `Object Name` + `Expected Size: Ex. 10000 records` header, then **Field Name | Data Element | Domain | Description | Key Field(s)**. (SAC 5.1 fills this as "New Report Object" / "Existing & New Report Object": Old Object Name N/A, Old Object Type N/A, New Object Name `ZBIFNAGRIxxx`, New Object Type `CDS`, Source System `S/4HANA`.)
- **10.3 New Domains** — **Domain Name | Description | Data Type/Length | Output Length | Lower Case | Check Table**.
- **10.4 New Data Elements** — **Data Element Name | Description | Domain | Parameter ID | Field Labels**.
- **10.5 Update Method for Tables (If needed)** — italic guideline on update sequence/FMs/locking; table **Field Name | Data Element | Domain | Description | Key Field(s)**.

---

### 11 Usage Details — MANDATORY heading; content USUALLY filled (SAC: Section 6)
Five bolded prompts, each with italic guidance:
- **Frequency and Timing of Run** — checklist `a monthly basis / a quarterly basis / a yearly basis / Ad Hoc`. SAC commonly "a monthly basis".
- **Expected Transaction Volume** — record-count estimate.
- **Triggering Event or point from WRICEF Execution** — initiating process/transaction/program.
- **Processing Requirements** — batch/on-demand; long italic sub-bullet list (Submission / Scheduling / Run Frequency / Start Date / Start Time / Estimated Volume Per Run / Parameters-File Dependencies / Job Dependencies / Constraints / Variant Required / Field Text / Suggested Value / Description).
- **Distribution** — distribution + user-count, sample `Procurement Managers, Email, 5 users / Senior Buyers, Report Execution, 20 users`.

For REST-API interfaces this section instead carries the live usage spec: APIM URL, `Authentication: OAuth2`, and a `Sample Payload:` JSON block. Anything not specified stays `\<Content\>`.

---

### 12 Technical Unit Test Specifications → 12.1 Key Test Conditions and Considerations — MANDATORY (SAC: Section 7)
Italic framing on how testing validates accuracy, with the standard conversion example, then either: a `No | Test ID | Conditions | Expected Results` table (SAC; Test IDs `TC-FUT_<WRICEF>_<title>`), or bulleted positive/negative conditions (interfaces), always ending with the verbatim note *"NOTE: Please refer to Unit Test Plan Document for the Unit Test cases and Actual result evidence."* and a SharePoint link to `PTTEP_SHANA_UT_<WRICEF>_<desc>.xlsx`. SAC adds a "Testing Considerations / Dependencies" sub-line (usually `<Not Applicable>`).

---

### 13 Appendix — MANDATORY heading; content RARE (SAC: Section 8)
Italic guideline: *"Include relevant information, such as communications, emails, screenshots, related to business requirement."* Then `\<Content\>` / `N/A`, or a bullet list of supporting artefacts.
