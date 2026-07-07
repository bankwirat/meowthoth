#!/usr/bin/env python3
"""
assemble-md.py — build the final MARKDOWN TD from the per-section markdown files.

This is the markdown-only deliverable builder. The `.docx` pipeline
(render-engine/run.py, compile-output.sh, fill_template.py) is currently DISABLED
(see SKILL.md), so the assembled `.md` is the deliverable and the per-section
`.md` files under <app>/output/sections/ are the single source of truth.

What it does (mirrors how render-engine injected sections into the docx, but for md):
  - reads <app>/output/manifest.json for section order / titles / files / na-status,
  - takes each section body from <app>/output/sections/<file>, strips that file's own
    leading H1, and re-heads it with the manifest's canonical "# <no> <title>",
  - stubs na sections as "# <no> <title>\n\nN/A",
  - preserves fenced ```mermaid blocks verbatim (no PNG render, no docx round-trip),
  - front matter: if the target full .md already exists, its hand-tuned front matter
    (everything before "# 1 ...") is reused; otherwise a front matter is synthesized
    from manifest.cover + the standard PTTEP boilerplate + a TOC derived from sections.

Usage:
    python3 assemble-md.py <app-dir> ["<output base name>"]
    # e.g.
    python3 assemble-md.py zscmewe004 "PTTEP_SHANA_TD_WM-E-004_Fiori Apps for Confirm Warehouse Task_V0.1_20260624"
"""
import os, re, sys, json


def ddmmyyyy_to_yyyymmdd(d):
    m = re.match(r"(\d{2})/(\d{2})/(\d{4})", d or "")
    return (m.group(3) + m.group(2) + m.group(1)) if m else "YYYYMMDD"


def derive_basename(manifest):
    wid = manifest.get("wricef_id", "TD")
    title = manifest.get("title", "")
    ver = manifest.get("version", "0.1")
    date = ddmmyyyy_to_yyyymmdd(manifest.get("date", ""))
    return f"PTTEP_SHANA_TD_{wid}_{title}_V{ver}_{date}"


def synth_front_matter(manifest):
    cover = manifest.get("cover", {})
    wid = manifest.get("wricef_id", "")
    title = manifest.get("title", "")
    out = []
    out.append("# PTTEP SAP S/4HANA IMPLEMENTATION")
    out.append("## Technical Specification Document")
    out.append(f"### {wid} — {title}")
    out.append("\n---\n")
    out.append("**Guideline to update this document**\n")
    out.append("1. This Technical Specification (TD) is the technical counterpart of the Functional Specification (FD). It must be completed by the SI/Technical author.")
    out.append("2. Sections 1, 2, 3 and 10, 11, 12 are **common** to every WRICEF type and must always be completed.")
    out.append("3. Of Sections 4–9, complete the section(s) matching the WRICEF type; mark the others **N/A**.")
    out.append("4. Do not delete any common-section heading or its template table; mark inapplicable items **N/A**.")
    out.append("5. Keep all document-control dates in **DD/MM/YYYY** format.")
    out.append("\n---\n")
    cw = cover.get("consolidated_wricef")
    if cw:
        out.append("**Interface / BTP Application — Consolidation**\n")
        out.append("| Module | WRICEF No | Description |")
        out.append("|--------|-----------|-------------|")
        for r in cw:
            out.append(f"| {r.get('Module','')} | {r.get('WRICEF No','')} | {r.get('Description','')} |")
        out.append("\n---\n")
    out.append("**Document Approval**\n")
    out.append("| Action | Name | Position | Signature | Date |")
    out.append("|--------|------|----------|-----------|------|")
    prep = (cover.get("document_approval", {}) or {}).get("Prepared by:", {})
    out.append(f"| Prepared by | {prep.get('Name','')} | {prep.get('Position','')} | | {prep.get('Date','')} |")
    out.append("| Validated by | \\<ACN Team Lead\\> | | | |")
    out.append("| Reviewed by | \\<PTTEP Tech Team\\> | | | |")
    out.append("| Endorsed by | \\<PTTEP Tech Lead\\> | | | |")
    out.append("\n---\n")
    out.append("**Document Revision History**\n")
    out.append("| Version | Amendment | Author | Date |")
    out.append("|---------|-----------|--------|------|")
    for r in cover.get("revision_history", []) or []:
        out.append(f"| {r.get('Version','')} | {r.get('Amendment / Change', r.get('Amendment',''))} | {r.get('Changed By', r.get('Author',''))} | {r.get('Date','')} |")
    out.append("\n---\n")
    out.append("**Table of Contents**\n")
    for s in manifest["sections"]:
        na = " — *N/A*" if s.get("status") == "na" else ""
        out.append(f"{s['no']}. {s['title']}{na}")
    out.append("\n---\n")
    return "\n".join(out) + "\n"


def section_body(sections_dir, sec):
    # Include the section file whenever one exists (authored content OR an N/A stub
    # that reproduces the full sub-heading tree). Only fall back to a bare "N/A" when
    # no file is provided.
    path = os.path.join(sections_dir, sec["file"]) if sec.get("file") else None
    if path and os.path.exists(path):
        raw = open(path, encoding="utf-8").read()
        body = re.sub(r"^\s*#\s+.*\n", "", raw, count=1).strip("\n")
    else:
        body = "N/A"
    return f"# {sec['no']} {sec['title']}\n\n{body}\n"


def main():
    if len(sys.argv) < 2:
        sys.exit('usage: python3 assemble-md.py <app-dir> ["<output base name>"]')
    app = os.path.abspath(sys.argv[1])
    out_dir = os.path.join(app, "output")
    sections_dir = os.path.join(out_dir, "sections")
    manifest = json.load(open(os.path.join(out_dir, "manifest.json"), encoding="utf-8"))
    basename = sys.argv[2] if len(sys.argv) > 2 else derive_basename(manifest)
    target = os.path.join(out_dir, basename + ".md")

    # Front matter: preserve hand-tuned existing front matter if the file exists.
    if os.path.exists(target):
        old = open(target, encoding="utf-8").read()
        anchor = old.find("\n# 1 ")
        front = (old[:anchor].rstrip() + "\n") if anchor != -1 else synth_front_matter(manifest)
    else:
        front = synth_front_matter(manifest)

    parts = [front] + [section_body(sections_dir, s) for s in manifest["sections"]]
    doc = "\n".join(parts).rstrip() + "\n"
    open(target, "w", encoding="utf-8").write(doc)
    print("wrote", target)
    print("bytes:", len(doc.encode("utf-8")))
    print("sections:", [s["no"] for s in manifest["sections"]])


if __name__ == "__main__":
    main()
