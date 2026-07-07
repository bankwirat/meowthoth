# backbone — plugin & contributor guidelines

The whole `backbone` repo is one Claude Code plugin (mirroring the superpowers
layout). Read this before adding or editing skills, hooks, or the manifest.

## Repo layout (the load-bearing parts)

- `.claude-plugin/plugin.json` — the plugin manifest (`name: backbone`). Its
  `name` is the namespace prefix → skills load as `backbone:<skill>`.
- `.claude-plugin/marketplace.json` — lists this plugin for `/plugin install`.
- `skills/<name>/SKILL.md` — one self-contained skill per folder. `name:` in the
  frontmatter MUST equal the folder name.
- `hooks/` — session wiring (`hooks.json` + scripts; reference bundled files via
  `${CLAUDE_PLUGIN_ROOT}`).
- `crates/` — the Rust `backbone` CLI; coexists with the plugin, not part of it.

Skills and hooks are discovered by convention — never enumerate them in
`plugin.json`.

## Conventions (follow superpowers)

- **One capability = one skill folder** under `skills/`, with a `SKILL.md`.
- **`description` is a trigger**, phrased "Use when…" — it decides activation.
- **Bundle a skill's resources inside its own folder**; reference them from
  `SKILL.md` via `${CLAUDE_PLUGIN_ROOT}/skills/<name>/…`.
- **Compose skills by `backbone:<skill>` name**, never by nesting folders.

## The `.backbone/` project SSOT (every skill must honor this)

Skills operate on a per-project `.backbone/` folder as the single source of truth:

- **Inputs** (user-provided material) → `.backbone/materials/`
  (`specs/`, `source-docx/`, `refs/`).
- **Outputs** (anything generated) → `.backbone/artifacts/<ID>/` — nowhere else.
- **Scratch** → `.backbone/work/`; **graph state** → `.backbone/graph/`.
- **Manifest** → `.backbone/index.json` records every deliverable, its source
  material (path + sha256), and `generated_by`.
- **Missing input → STOP and ask.** A skill never fabricates or guesses a
  required input that isn't present in `.backbone/materials/`.

Full layout and `.gitignore` rules: [`structure.md`](structure.md).

## When adding a skill

1. Create `skills/<kebab-name>/SKILL.md` with `name: <kebab-name>` frontmatter
   and a "Use when…" description.
2. Bundle its scripts/refs inside that folder; reference them with
   `${CLAUDE_PLUGIN_ROOT}`.
3. Add the `.backbone/` SSOT block if the skill reads or writes project files.
4. List it in `README.md`.
