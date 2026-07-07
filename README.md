# backbone

A Claude Code **plugin** for PTTEP SAP S/4HANA delivery work, plus a Rust CLI
(`backbone`) for source-of-truth traceability. The whole repo is one installable
plugin — the same layout as [superpowers](https://github.com/obra/superpowers):
`.claude-plugin/` holds the manifest, `skills/` holds the skills, `hooks/` wires
it into every session. See [`structure.md`](structure.md) for the full anatomy.

## Skills

| Skill | Use it to |
|-------|-----------|
| `backbone:write-td` | Author a PTTEP SAP S/4HANA Technical Design (TD) from a functional spec / WRICEF requirement. |
| `backbone:meowskills-docx` | Surgically edit a styled `.docx` (format-preserving REPLACE/APPEND/INSERT ops + md↔docx diff). |
| `backbone:prepare` | Convert deliverable `.docx` → sibling `.md` before commit so the binary shows up as a readable git diff. |

## The `.backbone/` project SSOT

Every skill reads its inputs from and writes its outputs to a per-project
`.backbone/` single-source-of-truth folder (materials in, artifacts out, tracked
by `index.json`). If a required input is missing, the skill stops and asks rather
than guessing. Layout and rules: [`structure.md`](structure.md).

## Install

```bash
/plugin marketplace add https://github.com/bankwirat/backbone.git
/plugin install backbone
```

## The `backbone` CLI (Rust)

The `crates/` workspace builds a `backbone` binary that maintains a traceability
graph over the project's SOT files (`build` / `query` / `check` / `report` /
`embed` / `similar` / `suggest` / `promote`).

```bash
cargo build --release      # produces target/release/backbone
```

## License

MIT — see [LICENSE](LICENSE).
