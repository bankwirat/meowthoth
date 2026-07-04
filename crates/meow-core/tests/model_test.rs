use meow_core::model::Node;
use std::path::Path;

const SAMPLE: &str = r#"---
id: FR-CA-001
type: functional-requirement
track: AI
title: Show answer with source citation
status: confirmed
edges:
  - rel: COVERS
    to: BR-CAL-001
source_docs:
  - core-resources/mom/req.md#churn
---
Body text of the requirement.
"#;

#[test]
fn parses_frontmatter_edges_and_body() {
    let node = Node::parse(Path::new("FR-CA-001.md"), SAMPLE).unwrap();
    assert_eq!(node.fm.id, "FR-CA-001");
    assert_eq!(node.fm.track, "AI");
    assert_eq!(node.fm.edges.len(), 1);
    assert_eq!(node.fm.edges[0].rel, "COVERS");
    assert_eq!(node.fm.edges[0].to, "BR-CAL-001");
    // defaults applied when omitted in YAML:
    assert_eq!(node.fm.edges[0].status, "confirmed");
    assert_eq!(node.fm.edges[0].confidence, 1.0);
    assert!(node.body.contains("Body text"));
}

#[test]
fn errors_on_missing_required_field() {
    let bad = "---\ntype: FR\n---\nbody"; // no id/track/title/status
    assert!(Node::parse(Path::new("bad.md"), bad).is_err());
}
