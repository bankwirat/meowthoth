# /write-td — WORKFLOW Authoring Module

This module instructs you (the LLM) to produce a fully compliant PTTEP SAP S/4HANA **Workflow** Technical Design (TD) document. It mirrors the official template `PTTEP_SHANA_TD_WRICEF ID_Description_V0.X_YYYYMMDD_WORKFLOW Template.md` — specifically **Section 7 Workflow Details (7.1–7.12, incl. 7.8.1–7.8.10)**.

> **CORPUS NOTE — TEMPLATE-DERIVED MODULE.** Unlike the Interface module (88 real docs), there are ~zero finished Workflow TDs in the corpus. This module is therefore **template-derived**: it is grounded in the official template Section 7 plus standard SAP S/4HANA workflow practice (Flexible Workflow / SWDD scenarios, BRFplus-driven step determination, MDG-style agent rules, OData/Fiori "My Inbox"/SWIA). Wherever guidance goes beyond the literal template it is flagged **(template-derived)**. The one nearby real reference is **PUR-E-329 "PRWF Custom PR WF Notification Approve"** (a custom PR workflow notification/approval), which is technically logged as an Enhancement WRICEF — use it as the model for the **Notification-only** sub-variant.

## 0. Core authoring rules (read first)

- **One master, multi-WRICEF template.** Every TD physically contains ALL WRICEF-type sections: 4 Report, 5 Enhancement, 6 Form, 7 Workflow, 8 Conversion, 9 Interface. For a **Workflow** WRICEF you FILL sections **1, 2, 3, 7, 10, 11, 12, 13** and mark sections **4, 5, 6, 8, 9 as `N/A`** (keep the headings; put `NA` in their stub tables). Do not delete the unused sections.
- **Placeholder tokens.** Use `<Content>` for a not-yet-filled prompt you intend to keep as a stub, and `NA` / `N/A` for genuinely not-applicable. The template uses both verbatim.
- **WRICEF ID** in the cover, filename and section 1 must match: `<MODULE>-W-<NNN>` (e.g. `PUR-W-001`, `FIAP-W-012`). The `-W-` marks Workflow. (Note: PUR-E-329 carries `-E-` only because it predates the dedicated WF type; a net-new workflow uses `-W-`.)
- **Filename:** `PTTEP_SHANA_TD_<WRICEF ID>_<Description>_V<x.y>_<YYYYMMDD>.md`. FD counterpart is the same with `FD` instead of `TD`.
- **Front matter is mandatory and fixed:** cover (`PTTEP SAP S/4HANA IMPLEMENTATION` / `Technical Specification Document` / `<WRICEF-ID> - <Description>`), the "Guideline to update this document" note, the "BTP / Interface Application – WRICEFs" consolidation table (leave `NA`/blank for a workflow unless it is part of an app group), Document Control (Document Approval + Document Revision History), then the Table of Contents. Document Revision History first row is always `1.0 | Creation of document`.
- **PTTEP naming conventions (use these, do not invent others):**
  - ABAP package `Z<DOMAIN>` — e.g. `ZPUR` (Purchasing WF), `ZFNA` (Finance), `ZSCM`, `ZHR`.
  - Classic workflow template (multi-step process) = `WS9xxxxxxx` (e.g. `WS90000123`).
  - Standard/dialog task (single step) = `TS9xxxxxxx` (e.g. `TS90000045`).
  - Business object delegation subtype / ABAP workflow class = `ZCL_*` (e.g. `ZCL_PUR_PR_WF`, or a delegated BOR subtype `ZBUS2105`).
  - Flexible Workflow scenario ID and BRFplus application carry the `Z`/customer prefix.
- **S/4 default = Flexible Workflow.** Prefer the Flexible Workflow sub-variant for net-new approval flows; use Classic SAP Business Workflow only when Flexible Workflow cannot model the requirement (complex sub-workflows, custom BOR events, ad-hoc agent rules). State which you chose in 7.1 and 7.8.1.

---

## Section 1 — Object Overview  *(MANDATORY)*

Fill the fixed 2-column table. Fields: **WRICEF ID, WRICEF Title, Workstream/Module, WRICEF Detail Description, WRICEF Type, WRICEF Nature, Business Process, Complexity, Priority, SI Functional, SI Developer, Business Owner.**

- `WRICEF Type` keeps the full 6-item list; **Workflow** is the applicable one (bold/implied checked).
- `WRICEF Detail Description` = one sentence naming the **business object approved/processed**, the **trigger event**, the **approval pattern** (single-level / multi-level / release-strategy-driven), and whether it is **Flexible** or **Classic** workflow + the channel (My Inbox / email).
- `WRICEF Nature`: `New` | `Retrofit` | `Retrofit with Change` | `Retrofit from ECC` | `Retrofit from ECC (Change)`.
- `Complexity`: Simple / Medium / Complex. `Priority`: P1 / Medium / Low.

Example: `PUR-W-001 | Multi-level Purchase Requisition release workflow with email notification and Fiori My Inbox approval, triggered on PR release strategy, built on SAP Flexible Workflow scenario | PUR | New | Medium | P1 | SI Functional: <name> | SI Developer: <name>`.

### 1.1 Related Documents  *(MANDATORY)*
3-row table `No | Document Type | URL / Attachment / Remarks`: Row 1 = BPE/Blueprint PDF; Row 2 = the source Functional Spec mirroring the TD name with `FD`; Row 3 = the release-strategy / approval-matrix KDD or Jira CR.

### 1.2 Assumptions  *(CONDITIONAL — usually `<Content>`)*
Bullets or `<Content>`: e.g. "Organisational model (PPOME) and HR positions are maintained"; "Approval matrix is governed via BRFplus and maintained by business"; "SCOT/SMTP outbound mail node is configured".

### 1.3 Dependencies / Constraints  *(MANDATORY — content conditional)*
Prose or `# | Type | Details`. Typical rows: dependency on the **release strategy / classification** config, the **org structure (PPOME)**, the **BRFplus decision table** (Flexible), the **agent-rule / responsibility rule** (Classic), and any **OData/My Inbox** task gateway service (`/IWWRK`, task consumption model).

---

## Section 2 — Development Description

### 2.1 Overview  *(MANDATORY)*
Prose stating the workflow objective: which document/business object is routed, the trigger, the number of approval levels, how agents are determined, terminating conditions, and the notification channel. Name the WS template / scenario and TS tasks if already known. If unknown keep `<Content>`.

---

## Section 3 — Technical Information

### 3.1 Attributes  *(MANDATORY)*
- **3.1.1 Package** — give the ABAP package `Z<DOMAIN>` (e.g. `ZPUR`). For Flexible Workflow also note the **scenario ID** and **BRFplus application** here. **(template-derived)**
- **3.1.2 Logical Database** — `N/A`.
- **3.1.3 Report Category (Module)** — `N/A` (or the functional module, e.g. `MM-PUR`).
- **3.1.4 Security / Authorization** — workflow runtime auth: `SAP_BC_BMT_WFM_*` roles, task classification (General Task vs assigned agents), My Inbox business catalog/PFCG role, and SWIA/SWI1 monitoring access for the PTT Digital team.

### 3.2 Transaction Volume  *(CONDITIONAL)*
One-line estimate of workflow instances/day tied to document throughput, or `<Content>`. Example: "~150 PR release work items per day".

### 3.3 Dependencies / Pre-requisites & 3.4 Assumptions  *(stub tables — usually blank `NA`)*
`S/N | Dependency / Pre-requisite Details` and `S/N | Assumptions Detail`. Use for: workflow runtime active (`SWU3` green), event linkage activated, org model loaded.

### 3.5 Technical Flow Diagram  *(MANDATORY)*
Embedded high-level diagram **plus** a numbered narrative: `1. Document saved/released → 2. Event raised (BOR/CDS) → 3. Event linkage starts WS scenario → 4. Step preconditions / BRFplus determine recipients → 5. Work item to My Inbox + email → 6. Approve/Reject → 7. Document status updated / next level or terminate`.

### 3.6 Terminology  *(OPTIONAL)*
`Term | Description | Abbreviation` — e.g. WI = Work Item, SWDD = Workflow Builder, BO = Business Object, FWF = Flexible Workflow.

---

## Sections 4, 5, 6, 8, 9 — Report / Enhancement / Form / Conversion / Interface  *(N/A for Workflow)*
Keep headings; mark `NA`. **Exceptions:** (a) if the workflow needs a **custom BAdI/exit/BRFplus function** beyond the scenario, document it in **Section 5 Enhancement Details** (the PUR-E-329 case is logged this way); (b) if the approval is surfaced through a **custom email form (Smart Form/Adobe)**, document the form in **Section 6** and reference it from 7.8.9.

---

## Section 7 — Workflow Details  *(THE CORE — MANDATORY)*

### 7.1 Workflow Description  *(MANDATORY)*
Prose. Describe the end-to-end process flow; the document/business object being routed; tables, transactions, and objects created or modified; the approval pattern; the notification mechanism; and explicitly **state Flexible vs Classic**. May embed a process/screen-flow diagram. This is the narrative twin of 7.4.

Example: "On release of a Purchase Requisition, event `RELEASESTEPCREATED` (BUS2105) triggers Flexible Workflow scenario `Z_PR_RELEASE`. Step preconditions and a BRFplus decision table determine the approver(s) per release code. Approvers act in Fiori My Inbox; an email notification is sent in parallel. On full release the PR status is updated; on rejection the requisition is sent back to the creator."

### 7.2 Detailed Workflow Information  *(MANDATORY)*
Fill the fixed 2-column table with these exact rows:

| Workflow Name | |
|---|---|
| Start Conditions | |
| Business Object | |
| Role Resolution Function Modules / Methods Used | |

Then the **New BOR Methods / Attributes / Events / Container Elements Created** table — reproduce columns exactly:

| BOR Element Type | Element Name | Description |
|---|---|---|
| method | | |
| attribute | | |
| event | | |
| container element | | |

`BOR Element Type` values: `method`, `attribute`, `event`, `container element`. For **Flexible Workflow** that uses a CDS/class trigger instead of a BOR subtype, list the **class method/event** equivalents here and note `(via ZCL_* / CDS behavior)` **(template-derived)**. For a **Notification-only** workflow with no custom BOR objects, put `NA`.

Example: `Workflow Name = Z_PR_RELEASE (WS90000123) ; Start Conditions = PR release strategy assigned & release step created ; Business Object = BUS2105 (delegated ZBUS2105) ; Role Resolution = ZCL_PUR_PR_WF=>GET_RELEASE_APPROVER / rule AC90000001`.

### 7.3 Triggering Event  *(MANDATORY)*
Reproduce columns exactly. List every event that starts or terminates the workflow.

| Object Type | Event |
|---|---|
| | |

Example: `BUS2105 | RELEASESTEPCREATED`; `BUS2105 | RELEASESTEPREJECTED`; `BUS2105 | SIGNIFICANTLYCHANGED`. For Flexible Workflow note the standard scenario start event (e.g. `RELEASESTEPCREATED`) and whether event linkage is activated in `SWE2`/`SWETYPV`.

### 7.4 Workflow Diagram  *(MANDATORY)*
Embed the SWDD/Flexible Workflow diagram (the visual step model). For Flexible Workflow this is the scenario step sequence; for Classic this is the Workflow Builder graphic. `<Content>` only if pending.

### 7.5 Workflow Step Description  *(MANDATORY — the de-facto core of a Classic WF)*
For **each** task/step reproduce the full **Task table** (2-column) with these exact rows, then the Agents-Determination and Task-Properties sub-blocks:

| Task Type | |
|---|---|
| Task ID | |
| Node Number | |
| Abbreviation | |
| Task Name | |
| Work Item Text | |
| Object Type / ABAP Class / Method | |
| Execution Mode | |
| Triggering Event | |
| Terminating Event | |
| Escalation Management | |
| Purpose | |
| **Agents Determination** | (header row, spans both columns) |
| Agent Type | |
| Responsible Agent | |
| Excluded Agent | |
| **Task Properties** | (header row, spans both columns) |
| Possible Agent | |
| Attributes | |
| Classification of Task | |

Field guidance: `Task Type` = Standard Task (TS) / Activity / User Decision / Background / Send Mail; `Task ID` = `TS9xxxxxxx`; `Execution Mode` = Dialog / Background; `Object Type / ABAP Class / Method` = `BUS2105.<METHOD>` or `ZCL_PUR_PR_WF~APPROVE`; `Agent Type` = Rule / Position (`S`) / Job (`C`) / User (`US`) / Org Unit (`O`) / Expression (`&_WF_INITIATOR&`); `Classification of Task` = General Task / General Forwarding Allowed / customer-restricted.

Then the **Container Element** table — reproduce columns exactly:

| Element Name CHAR(32) | Description CHAR(80) | Data Dictionary Type | Properties | Initial Value |
|---|---|---|---|---|
| | | | | |

`Properties` = Import / Export / Mandatory / Multiline. Example: `PR_NUMBER | Purchase Requisition number | BANFN | Import, Mandatory | <blank>`.

Then the **Source / Import-Export / Target** binding table:

| Source Container | Import / Export | Target Container |
|---|---|---|
| | | |

Then the **Binding Definition (Workflow ⇄ Task)** table — reproduce the directional header rows exactly:

| Binding Definition | |
|---|---|
| **Workflow → Task** | (header row) |
| &PR_NUMBER& | &_WI_OBJECT_ID.Number& |
| **Workflow ← Task** | (header row) |
| &APPROVAL_RESULT& | &_WI_RESULT& |

Repeat the entire 7.5 block once per task/step.

### 7.6 STEP Logic  *(MANDATORY)*
Detailed implementation logic per step in numbered pseudo-logic. Cover: condition evaluation (multi-condition / loop / fork), the determination call, the work-item dispatch, result handling, and the next-step routing. Example:
```
STEP 10  Determine approvers
  CALL ZCL_PUR_PR_WF=>GET_RELEASE_APPROVER( release_code )
  IF approver list empty -> raise exception WF_NO_AGENT (-> 7.12)
STEP 20  Dialog task TS90000045 (Approve PR)
  Send WI to approver (My Inbox) + email notification (7.8.7)
  Deadline 24h -> escalate to deputy (7.8.10)
STEP 30  User decision: Approve / Reject
  Approve -> set RESULT=APPROVED -> loop to next release level
  Reject  -> set RESULT=REJECTED -> STEP 40
STEP 40  Send-mail: notify creator of rejection -> terminate
```

### 7.7 Business Objects  *(MANDATORY)*
Detail the business object used and any enhancement/delegation. State the standard BO (`BUS2105`), the **delegated subtype** (`ZBUS2105`) and its new methods/events, OR — for Flexible Workflow — the **workflow ABAP class** (`ZCL_*` implementing `IF_WORKFLOW`/`BI_OBJECT`) and CDS-based trigger. For Notification-only, may be `NA` if it reuses the standard object purely for email.

### 7.8 Workflow Process Template  *(MANDATORY — the configuration detail)*
Intro prose: "Details of the custom workflow template implementation." Then fill 7.8.1–7.8.10.

#### 7.8.1 Workflow Custom Template  *(MANDATORY)*
The template/scenario identity. **Classic:** WS template ID (`WS90000123`), version, abbreviation, the SWDD container. **Flexible:** the **scenario ID** (`Z_PR_RELEASE`), the scenario it copies/extends, and the SAP-delivered base scenario. **(template-derived for the Flexible split)**

#### 7.8.2 Workflow Triggers and start Conditions  *(MANDATORY)*
How the workflow starts: event linkage (`SWE2`/`SWETYPV`), start condition (`SWB_COND`), or — **Flexible** — the **Start Conditions** maintained in the scenario / "Manage Workflows" Fiori app with the precondition expressions. State activation status.

#### 7.8.3 Workflow Terminating Conditions  *(MANDATORY)*
Events/conditions that end the workflow early (document deleted, rejected, fully released, significantly changed → restart). Map each to a terminating event from 7.3.

#### 7.8.4 Workflow Approver Determination  *(MANDATORY — the heart of approval WFs)*
Provide, as the template prompts:
- Role Resolution / Agent Assignment / Org Structure approach
- Organization Structure (PPOME positions/org units used)
- Possible Agents
- Responsible Agents for each task
**Flexible:** the **BRFplus decision table** (application, function, decision table columns → result = agent/responsibility), input columns (e.g. plant, purchasing group, amount band, release code), output = approver position/user. **Classic:** the **responsibility rule** (`AC9xxxxxxx`) or role-resolution FM/method, and a fallback/default agent. Include an example decision-table row set. **(template-derived for BRFplus specifics)**

#### 7.8.5 Workflow Tasks  *(MANDATORY)*
List all TS tasks with ID, name, dialog/background, object-method, and a one-line purpose — the task inventory that 7.5 details one by one. Example table: `TS90000045 | Approve PR | Dialog | ZCL_PUR_PR_WF~APPROVE | Level-N release approval`.

#### 7.8.6 Workflow Routing determination  *(CONDITIONAL)*
How the work item is routed between levels: sequential vs parallel approval, loop-until-fully-released, multi-line dynamic parallel processing, completion strategy (all/one/quorum). For single-level flows may be brief; for Notification-only often `NA`.

#### 7.8.7 Workflow e-mail (notification)  *(CONDITIONAL — MANDATORY for Notification-only)*
The email/notification design: trigger point, recipients (approver, creator, watchers), Send-Mail step or extended notification (`SWNCONFIG` / `SWN_SELSEN`), link to My Inbox/deep link, and whether it is informational or actionable. This is the primary section for the **Notification-only** sub-variant (PUR-E-329 pattern).

#### 7.8.8 Email (notification) delivery process design  *(CONDITIONAL)*
Delivery mechanics: outbound channel (SMTP/SCOT), `SO_NEW_DOCUMENT_*` / `CL_BCS`, batch job for extended notifications (`SWN_SELSEN` schedule), retry, and the SLG1 application log for failures. **(template-derived)**

#### 7.8.9 Email (notification) text template  *(CONDITIONAL)*
The email body template: source (work-item text, `SO10` standard text, Smart Form/Adobe from Section 6, or extended-notification template), the merge variables (`&PR_NUMBER&`, `&APPROVER&`, `&AMOUNT&`), subject line, and language handling (EN/TH).

#### 7.8.10 Deadline monitoring / Escalation  *(CONDITIONAL)*
Deadline model: requested-start / latest-start / requested-end / latest-end, the duration, the escalation action (reminder mail, forward to deputy/substitute, escalate to next level), and the modeled deadline step. Tie to 7.5 "Escalation Management". For flows with no SLA, `NA`.

### 7.9 Workflow Roles & Authorisation Check  *(MANDATORY)*
Runtime roles and auth: the My Inbox business catalog/PFCG role, task classification (General Task so any possible agent can execute), authorization objects checked in the approve/reject method, and substitution/deputy handling.

### 7.10 Customer Enhancements / User-Exits / Extensions (if Any)  *(CONDITIONAL)*
Any BAdI/exit/class enhancement supporting the workflow (e.g. release-strategy BAdI, `WORKFLOW` BAdIs, a custom BRFplus function). Cross-reference Section 5 if a full Enhancement WRICEF backs it. Else `NA`.

### 7.11 Other Considerations  *(CONDITIONAL)*
Restart/version handling on document change, work-item logical deletion, mass-approval, performance for high volume, transport of scenario + BRFplus + org assignments, client-dependency. Else `<Content>`/`NA`.

### 7.12 Exception Handling  *(MANDATORY)*
Error conditions and handling: no agent found (default agent / administrator inbox), binding errors, BRFplus returning empty, terminating-event misfire, SLG1 logging, and the workflow administrator (`SWIA`/`SWI1`) recovery path. Include error messages/return codes where defined.

---

## Section 10 — Data Descriptions  *(usually blank for workflows)*
Keep 10.1–10.5 skeleton; mark `<Content>`/`NA`. Fill only if the workflow introduces a **custom log/status table** (e.g. `ZPUR_WF_LOG`) or new data elements/domains for container fields. Otherwise workflows own no new DDIC objects.

## Section 11 — Usage Details  *(MANDATORY — content conditional)*
Prompts: Frequency & Timing / Expected Transaction Volume / Triggering Event / Processing Requirements / Distribution. For a workflow: trigger = the document event; volume = work items/day; distribution = approver population (e.g. "Purchasing managers, My Inbox + email, ~30 users"). Background steps run via the workflow runtime (no batch unless extended notifications, then state the `SWN_SELSEN` job schedule).

## Section 12 — Technical Unit Test Specifications  *(MANDATORY — content usually filled)*
**12.1 Key Test Conditions and Considerations**: positive/negative conditions — workflow starts on event; correct approver determined per BRFplus/rule; approve advances to next level; reject returns to creator; no-agent → default/escalation; email received with correct deep link; deadline escalation fires; document-change restart. End with the SharePoint link to `PTTEP_SHANA_UT_<WRICEF>.xlsx` and the "Please refer to Unit Test Plan Document" note.

## Section 13 — Appendix  *(OPTIONAL)*
`<Content>` / `NA`; SWDD screenshots, BRFplus decision-table export, approval-matrix sheet, sample emails.

---

## Sub-variants — pick one

1. **Flexible Workflow (S/4 standard — scenario + BRFplus) — RECOMMENDED.** Net-new approval flows. **MUST have:** the **scenario ID** in 7.2/7.8.1; **step preconditions** (start conditions) in 7.8.2; the **BRFplus decision table** (application, function, input columns → approver) in 7.8.4 with an example row set; tasks listed in 7.8.5; routing/completion strategy in 7.8.6; My Inbox role in 7.9. 7.5's full BOR Task table may be abbreviated (Flexible uses scenario steps, not WS/TS), but you **MUST** still document each step's agent determination, work-item text, and bindings. Trigger via standard event (7.3) with linkage in 7.8.2. Note `(template-derived)` where you describe BRFplus internals.
2. **Classic SAP Business Workflow (WS template + BOR/class, SWDD).** Used when Flexible cannot model the requirement (custom sub-workflows, custom BOR events, ad-hoc rules). **MUST have:** the **WS template** (`WS9xxxxxxx`) in 7.2/7.8.1; **TS tasks** (`TS9xxxxxxx`) in 7.8.5; the **BOR subtype/class binding** (`ZBUS*`/`ZCL_*`) in 7.7; the **7.5 Step Description fully filled per step** (Task table + Container Element table + Source/Target binding + Workflow⇄Task binding); responsibility rule (`AC9xxxxxxx`) or role-resolution FM in 7.8.4; event linkage (`SWE2`) in 7.8.2; terminating events in 7.8.3.
3. **Notification-only workflow (email / SLG1, no approval steps — e.g. PUR-E-329).** Sends notifications, no decision/approval step. **MUST have:** 7.8.7 e-mail notification, 7.8.8 delivery design, 7.8.9 text template all fully filled; 7.3 trigger event; 7.6 STEP Logic limited to event→build mail→send→log. **MAY mark `NA`:** 7.8.4 Approver Determination, 7.8.5 Tasks (if no dialog task), 7.8.6 Routing, 7.5 Task table (no approval task), 7.9 approval roles. Document the SLG1 log object in 7.12. If delivered as an Enhancement (PUR-E-329), also fill Section 5 and keep `-E-` only if that is the registered ID.

---

## Common mistakes / N/A guidance

- **Sections 4, 5, 6, 8, 9** → `N/A` for Workflow (keep headings). Fill **5** only if a BAdI/exit/BRFplus-backing Enhancement WRICEF supports it; fill **6** only if a custom email Smart Form/Adobe is used (then reference from 7.8.9).
- **7.5 Task table** → for **Classic** it is non-negotiable and repeated per step; for **Flexible** it may be abbreviated but agent determination, work-item text and bindings are still required; for **Notification-only** it may be `NA`.
- **7.8.4 Approver Determination** → never leave blank for an approval workflow. Flexible = BRFplus decision table; Classic = responsibility rule/role-resolution FM. `NA` only for Notification-only.
- **7.3 Triggering Event** → always list at least one Object Type/Event row; for Flexible note whether event linkage is active.
- **Do not mix paradigms** — a doc is either Flexible (scenario + BRFplus, no WS/TS) or Classic (WS/TS + BOR/SWDD). State which in 7.1 and 7.8.1; don't half-fill both.
- **Do not invent** WS/TS/scenario IDs, rule numbers, or BRFplus app names if unknown — use `<WS9xxxxxxx>` placeholders.
- **Reproduce table column headers verbatim** (BOR-element table, Triggering-event table, Task table rows, Container-element table, both binding tables) — reviewers check them.
- **Section 10** → blank for workflows unless a custom log/status table is introduced.
- Flag **(template-derived)** wherever you go beyond the literal template (BRFplus internals, extended-notification jobs, My Inbox catalogs).

## Must-have checklist (before sign-off)

- [ ] Filename, cover, and Section 1 all carry the identical WRICEF ID in `<MODULE>-W-<NNN>` form (e.g. PUR-W-001); filename = `PTTEP_SHANA_TD_<WRICEF>_<Desc>_V<x.y>_<YYYYMMDD>.md`
- [ ] Front matter present: cover, Guideline note, BTP/Interface-Application table (NA/blank if standalone), Document Approval, Document Revision History (first row `1.0 Creation of document`), Table of Contents
- [ ] Section 1 Object Overview fully filled (WRICEF Type shows Workflow; Detail Description states business object + trigger + approval pattern + Flexible/Classic + channel); 1.1 links the FD; 1.3 Dependencies filled (release strategy / org model / BRFplus or rule)
- [ ] 3.1.1 Package gives ABAP package Z<DOMAIN> (+ scenario/BRFplus app for Flexible); 3.1.2/3.1.3 = N/A; 3.1.4 covers WF runtime auth + My Inbox role + SWIA/SWI1 monitoring
- [ ] 3.5 Technical Flow Diagram has a diagram plus the numbered event→linkage→determination→work item→decision→update narrative
- [ ] Sections 4, 5, 6, 8, 9 marked N/A (Section 5 filled only if a BAdI/exit/BRFplus Enhancement backs it; Section 6 only if a custom email form is used)
- [ ] 7.1 Workflow Description states Flexible vs Classic explicitly and describes the full process flow
- [ ] 7.2 Detailed Workflow Information table filled (Workflow Name, Start Conditions, Business Object, Role Resolution FM/Method) + New BOR Methods/Attributes/Events/Container table (columns BOR Element Type | Element Name | Description) or NA
- [ ] 7.3 Triggering Event table has at least one row (columns Object Type | Event); event linkage status noted
- [ ] 7.4 Workflow Diagram embedded (SWDD / Flexible scenario step model)
- [ ] 7.5 Workflow Step Description: per step the full Task table (Task Type/Task ID/Node Number/Abbreviation/Task Name/Work Item Text/Object Type-ABAP Class-Method/Execution Mode/Triggering Event/Terminating Event/Escalation Management/Purpose), Agents Determination (Agent Type/Responsible Agent/Excluded Agent), Task Properties (Possible Agent/Attributes/Classification), the Container Element table (Element Name | Description | Data Dictionary Type | Properties | Initial Value), the Source/Import-Export/Target table, and the Workflow→Task / Workflow←Task binding table — fully filled for Classic, abbreviated-but-present for Flexible, NA only for Notification-only
- [ ] 7.6 STEP Logic provided as numbered per-step pseudo-logic (determination, dispatch, result, routing, exceptions)
- [ ] 7.7 Business Objects documents BO/delegated subtype (ZBUS*) for Classic or workflow class (ZCL_*)/CDS trigger for Flexible
- [ ] 7.8.1 Custom Template = WS9xxxxxxx (Classic) or scenario ID (Flexible); 7.8.2 start conditions/linkage; 7.8.3 terminating conditions mapped to 7.3 events
- [ ] 7.8.4 Approver Determination filled — BRFplus decision table (Flexible) or responsibility rule AC9xxxxxxx / role-resolution FM (Classic) with org structure + possible/responsible agents; NA only for Notification-only
- [ ] 7.8.5 Tasks inventory (TS9xxxxxxx) listed; 7.8.6 routing/completion strategy stated (or NA)
- [ ] 7.8.7/7.8.8/7.8.9 e-mail notification, delivery design, and text template filled (mandatory for Notification-only); 7.8.10 deadline/escalation filled or NA
- [ ] 7.9 Roles & Authorisation: My Inbox catalog/PFCG role, task classification (General Task), auth objects, substitution
- [ ] 7.10 Customer Enhancements filled or NA (cross-ref Section 5); 7.11 Other Considerations (restart/transport/volume); 7.12 Exception Handling (no-agent default, SLG1, SWIA recovery)
- [ ] Section 10 Data Descriptions = N/A/blank unless a custom WF log/status table is added
- [ ] Section 11 Usage Details filled (trigger = document event; volume = work items/day; distribution = approver population + channel; SWN_SELSEN job if extended notifications)
- [ ] 12.1 Key Test Conditions has start/approve/reject/no-agent/email/deadline conditions and a SharePoint link to PTTEP_SHANA_UT_<WRICEF>.xlsx with the Unit Test Plan note
- [ ] One paradigm only (Flexible OR Classic) — not half-filled both; (template-derived) flagged where guidance exceeds the literal template; no invented WS/TS/scenario/rule IDs
