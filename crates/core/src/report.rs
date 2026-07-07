use crate::error::Result;
use crate::load::load_nodes;
use crate::project::Project;
use serde_json::json;

pub fn matrix_markdown(project: &Project) -> Result<String> {
    let nodes = load_nodes(project)?;
    let mut out = String::from("| id | type | track | covers |\n|---|---|---|---|\n");
    for n in &nodes {
        let covers: Vec<&str> = n.fm.edges.iter()
            .filter(|e| e.rel == "COVERS").map(|e| e.to.as_str()).collect();
        out.push_str(&format!(
            "| {} | {} | {} | {} |\n",
            n.fm.id, n.fm.r#type, n.fm.track, covers.join(", ")
        ));
    }
    Ok(out)
}

pub fn graph_cytoscape_json(project: &Project) -> Result<String> {
    let nodes = load_nodes(project)?;
    let mut cy_nodes = Vec::new();
    let mut cy_edges = Vec::new();
    for n in &nodes {
        cy_nodes.push(json!({ "data": {
            "id": n.fm.id, "type": n.fm.r#type, "track": n.fm.track, "title": n.fm.title
        }}));
        for (i, e) in n.fm.edges.iter().enumerate() {
            cy_edges.push(json!({ "data": {
                "id": format!("{}-{}-{}", n.fm.id, i, e.to),
                "source": n.fm.id, "target": e.to,
                "rel": e.rel, "status": e.status, "confidence": e.confidence
            }}));
        }
    }
    let doc = json!({ "elements": { "nodes": cy_nodes, "edges": cy_edges } });
    Ok(serde_json::to_string_pretty(&doc).unwrap())
}

pub fn graph_html(project: &Project) -> Result<String> {
    let data = graph_cytoscape_json(project)?;
    // serde_json doesn't escape `</script>`; escape it ourselves so untrusted
    // node content (titles, ids, etc.) can't break out of the <script> block.
    let data = data.replace('<', "\\u003c");
    // Cytoscape.js loaded from CDN for v1; vendoring/inlining the UMD bundle for full
    // offline self-containment is a follow-up refinement (spec §8).
    Ok(format!(r#"<!doctype html>
<html><head><meta charset="utf-8"><title>backbone traceability graph</title>
<script src="https://unpkg.com/cytoscape@3/dist/cytoscape.min.js"></script>
<style>#cy{{width:100vw;height:100vh;display:block}}</style></head>
<body><div id="cy"></div>
<script>
const data = {data};
cytoscape({{
  container: document.getElementById('cy'),
  elements: data.elements,
  style: [
    {{ selector: 'node', style: {{ 'label': 'data(id)', 'background-color': '#6c8ebf' }} }},
    {{ selector: 'node[type="FR"]', style: {{ 'background-color': '#b85450' }} }},
    {{ selector: 'edge', style: {{ 'label': 'data(rel)', 'curve-style': 'bezier',
       'target-arrow-shape': 'triangle', 'width': 1.5 }} }}
  ],
  layout: {{ name: 'breadthfirst', directed: true }}
}});
</script></body></html>"#, data = data))
}
