use meow_core::{build, query, Project};
use std::fs;

fn setup() -> tempfile::TempDir {
    let dir = tempfile::tempdir().unwrap();
    let nodes = dir.path().join("sot/nodes");
    fs::create_dir_all(&nodes).unwrap();
    fs::write(nodes.join("BR-1.md"),
        "---\nid: BR-1\ntype: BR\ntrack: AI\ntitle: rule\nstatus: confirmed\n---\nb\n").unwrap();
    fs::write(nodes.join("FR-1.md"),
        "---\nid: FR-1\ntype: FR\ntrack: AI\ntitle: req\nstatus: confirmed\nedges:\n  - rel: COVERS\n    to: BR-1\n---\nb\n").unwrap();
    dir
}

#[test]
fn query_returns_matching_rows() {
    let dir = setup();
    let project = Project::open(dir.path()).unwrap();
    build::build(&project).unwrap();

    let out = query::run(&project,
        "MATCH (fr:Item {type:'FR'})-[:LINK]->(br:Item) RETURN fr.id, br.id").unwrap();
    assert_eq!(out.rows.len(), 1);
    assert_eq!(out.rows[0], vec!["FR-1".to_string(), "BR-1".to_string()]);
}

#[test]
fn query_before_build_errors() {
    let dir = setup();
    let project = Project::open(dir.path()).unwrap();
    // Note: no build::build(&project) call here.
    let err = query::run(&project, "MATCH (n:Item) RETURN n.id").err().unwrap();
    assert!(err.to_string().contains("build"), "error was: {err}");
}
