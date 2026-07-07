# Plugin & Skill Structure — the superpowers convention

This is the reference layout for building a **Claude Code plugin** and the
**skills** it bundles, aligned exactly with how `superpowers` does it. Follow
this shape when adding a plugin or skill to the project.

Two nested units, each with a manifest:

| Unit | Manifest | Purpose | Namespace it creates |
|------|----------|---------|----------------------|
| **Marketplace** | `.claude-plugin/marketplace.json` | a catalog that lists installable plugins | — |
| **Plugin** | `.claude-plugin/plugin.json` | one installable bundle of skills + hooks | the `pluginname:` prefix |
| **Skill** | `skills/<name>/SKILL.md` | one self-contained capability | `pluginname:skillname` |

Skills are **flat** inside a plugin (all siblings under `skills/`). "Sub-skills"
are a *runtime* relationship — one `SKILL.md` telling you to invoke another by
its `plugin:skill` name — never folder nesting.

---

## 1. Plugin repo layout

One git repo = one plugin. This is the whole anatomy (superpowers, trimmed):

```
my-plugin/                        ← one git repo, one installable plugin
├── .claude-plugin/
│   ├── plugin.json               ← REQUIRED — plugin manifest (name, version, author…)
│   └── marketplace.json          ← OPTIONAL — present if THIS repo is also a marketplace
├── skills/                       ← the skills (flat; one folder each)
│   ├── some-skill/
│   │   └── SKILL.md              ← minimal skill = just this one file
│   └── bigger-skill/
│       ├── SKILL.md              ← entry point (always named SKILL.md, always frontmatter)
│       ├── reference-doc.md      ← supporting docs the skill links to
│       └── scripts/             ← private helper scripts the skill runs
│           └── helper.sh
├── hooks/                        ← OPTIONAL — event hooks (e.g. inject skills at SessionStart)
│   ├── hooks.json               ← hook registration
│   └── session-start            ← the hook script itself
├── CLAUDE.md                     ← plugin-wide instructions (AGENTS.md → symlink to it)
├── README.md
└── LICENSE
```

Nothing outside `.claude-plugin/`, `skills/`, and `hooks/` is load-bearing —
`docs/`, `tests/`, `scripts/` etc. are yours to organize.

---

## 2. `plugin.json` — the plugin manifest

`.claude-plugin/plugin.json`. Verbatim shape from superpowers:

```json
{
  "name": "superpowers",
  "description": "Core skills library for Claude Code: TDD, debugging, collaboration patterns, and proven techniques",
  "version": "6.0.3",
  "author": { "name": "Jesse Vincent", "email": "jesse@fsck.com" },
  "homepage": "https://github.com/obra/superpowers",
  "repository": "https://github.com/obra/superpowers",
  "license": "MIT",
  "keywords": ["skills", "tdd", "debugging", "collaboration", "best-practices", "workflows"]
}
```

- `name` is the namespace prefix → skills load as `name:skillname`.
- `skills/` and `hooks/` are **discovered by convention** — you do NOT list them
  in `plugin.json`. Drop a folder under `skills/` and it's picked up.

---

## 3. `SKILL.md` — the skill itself

Every skill is a folder under `skills/` with a `SKILL.md`. The file starts with
**YAML frontmatter** (only two fields), then Markdown body. From
`skills/brainstorming/SKILL.md`:

```markdown
---
name: brainstorming
description: "You MUST use this before any creative work - creating features, building components, adding functionality, or modifying behavior. Explores user intent, requirements and design before implementation."
---

# Brainstorming Ideas Into Designs

Help turn ideas into fully formed designs and specs...

## Checklist
- [ ] ...
```

Frontmatter contract:

| Field | Rule |
|-------|------|
| `name` | kebab-case, **must equal the folder name** (`skills/brainstorming/` → `name: brainstorming`) |
| `description` | the *trigger* — start with "Use when…"; this is what Claude reads to decide whether to fire the skill. Write it as activation conditions, not a summary. |

Body conventions superpowers follows:
- Lead with a one-line statement of what the skill does.
- Use a **`## Checklist`** with `- [ ]` items → the reader makes one todo per item.
- Gate irreversible/creative work behind an explicit `<HARD-GATE>` block.

### Minimal vs. multi-file skills

- **Minimal** — just `skills/<name>/SKILL.md` (e.g. `dispatching-parallel-agents`,
  a single 185-line file). Start here.
- **Multi-file** — add supporting files *beside* `SKILL.md` and link to them:
  - `skills/brainstorming/` bundles `scripts/server.cjs`, `frame-template.html`, a
    `visual-companion.md`.
  - `skills/systematic-debugging/` bundles `root-cause-tracing.md`,
    `find-polluter.sh`, and reference docs.
  Keep every resource a skill needs *inside its own folder* — the skill is
  self-contained.

---

## 4. Cross-referencing skills (composition, not nesting)

Skills call each other by their **namespaced name**, which is how "sub-skills"
work. Real examples from superpowers:

```
REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development
Use the superpowers:test-driven-development skill for writing failing tests
```

And they can reach a sibling's *file* by relative path:

```
../requesting-code-review/code-reviewer.md
```

So: reference a whole skill by `plugin:skill`; reference a specific file inside a
sibling skill by `../sibling-skill/file.md`. Never nest one skill folder inside
another.

---

## 5. Hooks (optional) — how a plugin injects itself

`hooks/hooks.json` registers scripts against lifecycle events. Superpowers uses a
`SessionStart` hook to inject the "using-superpowers" bootstrap into every
session:

```json
{
  "hooks": {
    "SessionStart": [
      {
        "matcher": "startup|clear|compact",
        "hooks": [
          { "type": "command",
            "command": "\"${CLAUDE_PLUGIN_ROOT}/hooks/run-hook.cmd\" session-start",
            "async": false }
        ]
      }
    ]
  }
}
```

- `${CLAUDE_PLUGIN_ROOT}` resolves to the installed plugin dir — always reference
  bundled scripts through it, never with an absolute path.
- The command points at a script (`hooks/session-start`) that lives in the repo.

---

## 6. `marketplace.json` — distributing the plugin

A marketplace is a repo whose `.claude-plugin/marketplace.json` lists plugins
users can install. Shape from `superpowers-marketplace`:

```json
{
  "name": "superpowers-marketplace",
  "owner": { "name": "Jesse Vincent", "email": "jesse@fsck.com" },
  "metadata": { "description": "Skills, workflows, and productivity tools", "version": "1.0.13" },
  "plugins": [
    {
      "name": "superpowers",
      "source": { "source": "url", "url": "https://github.com/obra/superpowers.git" },
      "description": "Core skills library: TDD, debugging, collaboration patterns...",
      "version": "6.0.3",
      "strict": true
    }
    // …one entry per plugin
  ]
}
```

Each entry points at the plugin's own repo (`source.url`). The marketplace repo
and a plugin repo are separate: the marketplace *catalogs*, each plugin repo
*contains* its `.claude-plugin/plugin.json` + `skills/`.

---

## Conventions checklist (the shape to keep following)

- **One repo = one plugin**, with `.claude-plugin/plugin.json` at its root.
- **One capability = one folder under `skills/`** with a `SKILL.md`; `name` in
  frontmatter equals the folder name.
- **`description` is a trigger**, phrased "Use when…" — it decides activation.
- **Bundle a skill's resources inside its own folder**; link to them from
  `SKILL.md`.
- **Compose skills by `plugin:skill` name**, not by nesting folders.
- **Reference bundled files via `${CLAUDE_PLUGIN_ROOT}`** (hooks) or
  `../sibling-skill/file.md` (cross-skill).
- **Skills & hooks are discovered by convention** — never enumerated in
  `plugin.json`.
- **Publish via a marketplace repo** whose `marketplace.json` lists each plugin's
  source URL + version.

---

# The `.backbone/` project SSOT

Separate from the plugin's own layout above: when the **backbone** skills run
inside a *target* project, every material and deliverable lives under that
project's `.backbone/` single-source-of-truth folder. (This also houses the
Rust `backbone` CLI's `config.toml` + graph state.)

```
<target-project>/.backbone/
├── config.toml           # TRACKED — provider/model + skill settings
│
├── materials/            # INPUTS — raw source-of-truth the USER provides
│   ├── specs/            #   functional specs, WRICEF requirements (write-td input)
│   ├── source-docx/      #   original styled .docx to edit (meowskills-docx input)
│   └── refs/             #   house-style, standards, reference docs
│
├── artifacts/            # OUTPUTS — everything a skill GENERATES (deliverable SSOT)
│   └── <WRICEF-ID>/      #   one folder per deliverable, e.g. PUR-R-044/
│       ├── sections/NN-name.md
│       ├── <ID>.md · <ID>.docx
│       ├── media/*.png
│       └── manifest.json
│
├── work/                 # INTERMEDIATE — scratch/ops, safe to delete & regenerate
│   └── ops/              #   YAML ops for meowskills-docx
│
├── graph/                # backbone(Rust CLI) graph DB + embedding cache
├── suggestions.json      # `backbone suggest` output → consumed by `backbone promote`
└── index.json            # MANIFEST — what exists, where, provenance + content hash
```

## The two rules that make it an SSOT

1. **Every generated file lands under `.backbone/artifacts/` — nowhere else.** No
   scattered `<app>/output/` dirs. `index.json` can then always answer "what have
   we produced, from what source, and is it stale."
2. **Inputs resolve from `.backbone/materials/`; if missing → the skill STOPS and
   asks.** It never invents or guesses a required input. This is the standard
   human-in-the-loop gate.

## `index.json` — the manifest

```json
{
  "deliverables": {
    "PUR-R-044": {
      "materials": { "spec": { "path": "materials/specs/PUR-R-044-fs.docx", "sha256": "…" } },
      "artifacts": {
        "md":   { "path": "artifacts/PUR-R-044/PUR-R-044.md",   "sha256": "…" },
        "docx": { "path": "artifacts/PUR-R-044/PUR-R-044.docx", "sha256": "…" }
      },
      "generated_by": "backbone:write-td",
      "status": "draft"
    }
  }
}
```

`generated_by` + hashes give provenance, staleness detection (spec hash changed →
deliverable stale), and a clean audit trail.

## `.gitignore` for the target project's `.backbone/`

```
.backbone/*
!.backbone/config.toml
!.backbone/index.json
!.backbone/materials/       # track inputs — they're source-of-truth
!.backbone/artifacts/       # track deliverables — they ARE the output
.backbone/work/             # ignore scratch
.backbone/graph/            # ignore rebuildable DB/embeddings
```
