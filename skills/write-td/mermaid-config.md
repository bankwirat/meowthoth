# Mermaid Rendering Config for PTTEP TD Diagrams

All Mermaid flowcharts in TD sections are rendered **black & white** with
**ELK orthogonal (grid) edge routing** so they match the PTTEP document style.

## Config

Save this as `mermaid-config.json` (next to the section being rendered, or in a
shared location) and pass it to `mmdc` with `-c`:

```json
{
  "theme": "base",
  "themeVariables": {
    "background": "#ffffff",
    "primaryColor": "#ffffff",
    "primaryTextColor": "#000000",
    "primaryBorderColor": "#000000",
    "lineColor": "#000000",
    "secondaryColor": "#ffffff",
    "tertiaryColor": "#ffffff",
    "mainBkg": "#ffffff",
    "nodeBorder": "#000000",
    "clusterBkg": "#ffffff",
    "clusterBorder": "#000000",
    "edgeLabelBackground": "#ffffff",
    "titleColor": "#000000",
    "fontFamily": "arial"
  },
  "layout": "elk"
}
```

## What each part does

- `theme: base` + `themeVariables` — forces pure black-on-white: white node/cluster
  fills, black borders, black edge lines, black text.
- `layout: elk` — orthogonal (right-angle) edge routing — the "grid line" look
  instead of diagonal/curved edges.

## How to render

```bash
mmdc -i input.mmd -o output.png -c mermaid-config.json -b white -s 3
```

- `-c mermaid-config.json` — apply this config.
- `-b white` — white page background (matches the config; avoids transparent PNG).
- `-s 3` — 3x scale for crisp images in Word.

## Notes

- `layout: elk` needs the ELK layout support bundled with current Mermaid /
  `@mermaid-js/mermaid-cli`. If ELK is unavailable, fall back to the default
  layout and add `"flowchart": { "curve": "step" }` for right-angle (stepped)
  edges, or `"curve": "linear"` for straight diagonal segments.
- To apply per-diagram instead of a shared file, put the same object under a
  YAML `config:` frontmatter block at the top of each ```mermaid fence.
- Keep node-label wording per the diagram rule in `terseness.md` (descriptive
  labels are fine inside charts; terseness applies to surrounding prose).
