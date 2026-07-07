---
name: prepare
description: Use BEFORE every git commit in this repo. Runs ./prepare.sh, which uses pandoc to convert each app's output/*.docx into a sibling .md so the binary docx shows up as a readable git diff. Trigger whenever you are about to commit, or when the user says "prepare", "commit", or mentions the docx/diff being unreadable.
---

# prepare

## Project SSOT — `.backbone/` (READ FIRST)

Deliverables live under the project SSOT at **`<project>/.backbone/artifacts/**/*.docx`**.
`prepare.sh` walks that SSOT (and still picks up the legacy `<app>/output/` layout during
migration), converting each `.docx` into its sibling `.md` for a readable diff. There is nothing to
ask the user for here: if no `.docx` exists, there is simply nothing to prepare. Everything else
(`--force`, the pre-commit hook, pandoc flags) is unchanged.

This repo stores generated documents as **binary `.docx` files** (one per app, at
`<app>/output/<name>.docx`). Git cannot diff binary files, so before every commit
we convert each `.docx` into a sibling Markdown file (`<app>/output/<name>.md`)
with pandoc. The `.md` is what reviewers actually read in the diff.

## Always run before committing

```bash
# The script ships in the plugin; run it from the target project root.
"${CLAUDE_PLUGIN_ROOT}/skills/prepare/prepare.sh"          # convert docx whose .md is missing or stale
"${CLAUDE_PLUGIN_ROOT}/skills/prepare/prepare.sh" --force  # reconvert everything, even if the .md looks current
```

Then stage and commit as usual. The generated `.md` (and any extracted media
under `output/.media/`) should be committed alongside the `.docx`.

## Automation

A git pre-commit hook (`.githooks/pre-commit`) runs `prepare.sh` automatically and
stages the regenerated Markdown on **every** commit — including manual
`git commit` outside Claude. Enable it once per clone:

```bash
git config core.hooksPath .githooks
```

So even though the hook covers you, still run `./prepare.sh` yourself before
committing through Claude so you can review the resulting diff first.

## How it works

`prepare.sh` walks every top-level app folder, finds the single `.docx` under
`<app>/output/`, and runs:

```bash
pandoc --from=docx --to=gfm --wrap=none \
       --extract-media=<app>/output/.media \
       --output=<app>/output/<name>.md \
       <app>/output/<name>.docx
```

- `--to=gfm` — GitHub-flavored Markdown, renders cleanly in diffs and on GitHub.
- `--wrap=none` — keeps paragraphs on one line so edits don't reflow the whole
  block and create noisy diffs.
- It skips files whose `.md` is already newer than the `.docx` (use `--force`
  to override).

## Requirements

`pandoc` must be on PATH (`brew install pandoc`). The script exits with a clear
error if it is missing.
