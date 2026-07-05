use meow_core::{build, Project};
use std::fs;

fn write_node(nodes: &std::path::Path, id: &str, ty: &str, edges: &str) {
    let content = format!(
        "---\nid: {id}\ntype: {ty}\ntrack: AI\ntitle: t\nstatus: confirmed\n{edges}---\nbody\n"
    );
    fs::write(nodes.join(format!("{id}.md")), content).unwrap();
}

#[test]
fn builds_nodes_and_edges() {
    let dir = tempfile::tempdir().unwrap();
    let nodes = dir.path().join("sot/nodes");
    fs::create_dir_all(&nodes).unwrap();
    write_node(&nodes, "BR-1", "BR", "");
    write_node(&nodes, "FR-1", "FR", "edges:\n  - rel: COVERS\n    to: BR-1\n");

    let project = Project::open(dir.path()).unwrap();
    let stats = build::build(&project).unwrap();
    assert_eq!(stats.nodes, 2);
    assert_eq!(stats.edges, 1);
    assert_eq!(stats.dangling, 0);
    assert!(project.graph_path().exists());
}

#[test]
fn build_reports_dangling_edges() {
    let dir = tempfile::tempdir().unwrap();
    let nodes = dir.path().join("sot/nodes");
    fs::create_dir_all(&nodes).unwrap();
    // FR-1 COVERS a BR that doesn't exist in the project.
    write_node(&nodes, "FR-1", "FR", "edges:\n  - rel: COVERS\n    to: BR-MISSING\n");

    let project = Project::open(dir.path()).unwrap();
    let stats = build::build(&project).unwrap();
    assert_eq!(stats.nodes, 1);
    assert_eq!(stats.edges, 0);
    assert_eq!(stats.dangling, 1);
    assert!(project.graph_path().exists());
}
