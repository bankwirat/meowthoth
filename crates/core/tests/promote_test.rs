use core::{promote, suggest, Project};
use core::model::Node;
use std::fs;

#[test]
fn promote_writes_confirmed_edge_into_frontmatter_and_keeps_body() {
    let dir = tempfile::tempdir().unwrap();
    let nd = dir.path().join("sot/nodes"); fs::create_dir_all(&nd).unwrap();
    fs::write(nd.join("FR-1.md"),
      "---\nid: FR-1\ntype: FR\ntrack: AI\ntitle: refund screen\nstatus: confirmed\n---\nImportant body text.\n").unwrap();
    fs::write(nd.join("BR-1.md"),
      "---\nid: BR-1\ntype: BR\ntrack: AI\ntitle: refund policy\nstatus: confirmed\n---\nb\n").unwrap();
    // Seed a suggestion file directly.
    fs::create_dir_all(dir.path().join(".backbone")).unwrap();
    fs::write(dir.path().join(".backbone/suggestions.json"),
      r#"{"suggestions":[{"from":"FR-1","rel":"COVERS","to":"BR-1","confidence":0.9,"rationale":"x"}]}"#).unwrap();

    let p = Project::open(dir.path()).unwrap();
    let n = promote::promote(&p, &[]).unwrap();     // empty = promote all
    assert_eq!(n, 1);

    let text = fs::read_to_string(nd.join("FR-1.md")).unwrap();
    assert!(text.contains("Important body text."));  // body preserved
    // Re-parse the node: the edge is now present and confirmed.
    let node = Node::parse(std::path::Path::new("FR-1.md"), &text).unwrap();
    let edge = node.fm.edges.iter().find(|e| e.to == "BR-1").expect("edge added");
    assert_eq!(edge.rel, "COVERS");
    assert_eq!(edge.status, "confirmed");
    // Suggestion consumed.
    assert!(suggest::load_suggestions(&p).unwrap().suggestions.is_empty());
}

#[test]
fn promote_resolves_node_path_via_load_nodes_not_filename() {
    let dir = tempfile::tempdir().unwrap();
    let nd = dir.path().join("sot/nodes"); fs::create_dir_all(&nd).unwrap();
    // File name deliberately does NOT match the frontmatter id.
    fs::write(nd.join("weird.md"),
      "---\nid: FR-1\ntype: FR\ntrack: AI\ntitle: refund screen\nstatus: confirmed\n---\nImportant body text.\n").unwrap();
    fs::write(nd.join("BR-1.md"),
      "---\nid: BR-1\ntype: BR\ntrack: AI\ntitle: refund policy\nstatus: confirmed\n---\nb\n").unwrap();
    fs::create_dir_all(dir.path().join(".backbone")).unwrap();
    fs::write(dir.path().join(".backbone/suggestions.json"),
      r#"{"suggestions":[{"from":"FR-1","rel":"COVERS","to":"BR-1","confidence":0.9,"rationale":"x"}]}"#).unwrap();

    let p = Project::open(dir.path()).unwrap();
    let n = promote::promote(&p, &[]).unwrap();
    assert_eq!(n, 1);

    // The correct file (weird.md) was modified, not a wrongly-assumed FR-1.md.
    assert!(!nd.join("FR-1.md").exists());
    let text = fs::read_to_string(nd.join("weird.md")).unwrap();
    assert!(text.contains("Important body text."));
    let node = Node::parse(std::path::Path::new("weird.md"), &text).unwrap();
    let edge = node.fm.edges.iter().find(|e| e.to == "BR-1").expect("edge added");
    assert_eq!(edge.rel, "COVERS");
    assert!(suggest::load_suggestions(&p).unwrap().suggestions.is_empty());
}
