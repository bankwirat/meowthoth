use meow_core::{report, Project};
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
fn markdown_matrix_lists_nodes_and_covers() {
    let dir = setup();
    let project = Project::open(dir.path()).unwrap();
    let md = report::matrix_markdown(&project).unwrap();
    assert!(md.contains("| FR-1 |"));
    assert!(md.contains("BR-1")); // covers cell
    assert!(md.contains("| id | type | track | covers |"));
}

#[test]
fn cytoscape_json_has_nodes_and_edges() {
    let dir = setup();
    let project = Project::open(dir.path()).unwrap();
    let json = report::graph_cytoscape_json(&project).unwrap();
    assert!(json.contains("\"elements\""));
    assert!(json.contains("\"FR-1\""));
    assert!(json.contains("\"COVERS\""));
}

#[test]
fn html_embeds_json_and_cytoscape() {
    let dir = setup();
    let project = Project::open(dir.path()).unwrap();
    let html = report::graph_html(&project).unwrap();
    assert!(html.contains("<div id=\"cy\""));
    assert!(html.contains("cytoscape"));
    assert!(html.contains("FR-1"));
}

#[test]
fn graph_html_escapes_script_tag() {
    let dir = tempfile::tempdir().unwrap();
    let nodes = dir.path().join("sot/nodes");
    fs::create_dir_all(&nodes).unwrap();
    fs::write(nodes.join("FR-1.md"),
        "---\nid: FR-1\ntype: FR\ntrack: AI\ntitle: x</script>y\nstatus: confirmed\n---\nb\n").unwrap();

    let project = Project::open(dir.path()).unwrap();
    let html = report::graph_html(&project).unwrap();
    assert!(!html.contains("x</script>y"));
    assert!(html.contains("x\\u003c/script>y"));
}
