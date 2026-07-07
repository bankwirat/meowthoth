# Terseness & House Style for PTTEP TD Sections

Match the wording and detail level of the reference document
`PTTEP_SHANA_TD_PUR-W-039_079_New Mass approve Flexible WF…`. PTTEP TDs are
**terse, factual, and plain-prose**. Write what a PTTEP consultant would
actually type into the template — not an annotated technical essay.

Apply this to every section unless a `variant-*.md` instruction says otherwise.

## Core rules

1. **Plain text, no Markdown code styling.** Do **not** wrap object names in
   backticks. Write `ZSCMIMC084`, `A_PhysInventoryDocItem`, `VALIDATE_EXCEL`,
   `SY-UNAME` as plain text, in the SAP casing convention (ALL-CAPS for
   structures/classes/actions/CDS, mixed case only where SAP itself uses it).
2. **No inline tooling tags.** Never append `[ABAP]`, `[Fiori]`, `[Standard]`,
   `[ABAP/Fiori]` etc. to sentences or table cells. The reference doc has none.
3. **Declarative, third person, present tense.** "The Fiori application reads
   the uploaded file…", "The program validates…", "Only IT Support execute the
   application." No first person, no marketing adjectives, no hedging
   ("robust", "seamlessly", "in order to", "it should be noted that").
4. **One fact per line / per sentence.** Keep entries to 1–2 lines. Attributes
   are often a single token (e.g. Package = `ZSCM_CLOUD,ZSCM`).
5. **Don't pad.** If a section is genuinely empty in scope, leave the template
   placeholder (`<Content>` / `N/A`) or an empty table rather than inventing
   content. Do not expand a 2-line answer into bullets.
6. **Preserve template scaffolding verbatim.** Keep the italic guidance notes
   (e.g. *"Describe step by step how this process should flow…"*), section
   headings, and table column headers exactly as in the template. Do not add,
   rename, or reorder sections.
7. **Prefer tables for structured data.** Dependencies, Assumptions,
   Terminology, Field Mapping, Validation → tables with short cells. Prose only
   for Overview and short narrative descriptions.
8. **Numbered steps are short imperatives.** One action per step; nest detail as
   sub-bullets only when needed. Mirror the reference's "When press the … button"
   numbered lists.
9. **Diagrams live as images** with a brief narrative beneath; do not narrate the
   diagram node-by-node. Terseness applies to the surrounding prose, **not** to
   diagram/flowchart node labels — keep diagram labels descriptive and specific
   (object/service/fragment names are welcome) so the chart stands on its own.
10. **Acronyms expanded once**, then used bare (PR, PO, OA, PI, FY, ETag).

## Length guidance per section

| Section | Target |
|---|---|
| Overview | 2–4 short paragraphs, 1–3 sentences each |
| Package / Logical DB / Report Category | one short line each |
| Security / Authorization | 1–3 plain lines |
| Transaction Volume | one sentence (or `<Content>` if unknown) |
| Dependencies / Assumptions | terse table rows, no tags/backticks |
| Technical Flow Diagram | guidance note + image + 1 short narrative paragraph |
| Terminology | one short clause per term |
| Program Flow / Pseudo Code | numbered short steps + validation tables |

## Before → After

**Before (too verbose, over-annotated):**
> - **CDS Access Control** [ABAP]: The interface view `ZSCMIMI084` and
>   consumption view `ZSCMIMC084` carry `@AccessControl.authorizationCheck:
>   #CHECK`, so standard SAP authorization checks are enforced when reading PI
>   items. No custom DCL / authorization object is defined for this object.

**After (PTTEP vibe):**
> Only Warehouse Operators execute the application.
>
> CDS access control (#CHECK) enforces standard authorization when reading PI
> items, and count quantities are posted under the logged-in user via the
> standard OData service.

## Self-check before finishing

- No backticks around object names anywhere in the section.
- No `[ABAP]`/`[Fiori]`/`[Standard]` tags.
- Each Attribute entry ≤ 1 line; Security ≤ 3 lines.
- Italic template guidance notes still present and unchanged.
- No invented content in sections that are out of scope (left as placeholder).
- Tables used for structured data; prose kept short and declarative.
