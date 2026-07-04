use meow_core::{load, Project};
use std::fs;

fn node_md(id: &str, ty: &str) -> String {
    format!("---\nid: {id}\ntype: {ty}\ntrack: AI\ntitle: t\nstatus: confirmed\n---\nbody\n")
}

#[test]
fn loads_all_nodes() {
    let dir = tempfile::tempdir().unwrap();
    let nodes = dir.path().join("sot/nodes");
    fs::create_dir_all(&nodes).unwrap();
    fs::write(nodes.join("BR-CAL-001.md"), node_md("BR-CAL-001", "BR")).unwrap();
    fs::write(nodes.join("FR-CA-001.md"), node_md("FR-CA-001", "FR")).unwrap();

    let project = Project::open(dir.path()).unwrap();
    let mut ids: Vec<String> = load::load_nodes(&project).unwrap()
        .into_iter().map(|n| n.fm.id).collect();
    ids.sort();
    assert_eq!(ids, vec!["BR-CAL-001", "FR-CA-001"]);
}

#[test]
fn errors_on_duplicate_id() {
    let dir = tempfile::tempdir().unwrap();
    let nodes = dir.path().join("sot/nodes");
    fs::create_dir_all(&nodes).unwrap();
    fs::write(nodes.join("a.md"), node_md("DUP-1", "FR")).unwrap();
    fs::write(nodes.join("b.md"), node_md("DUP-1", "FR")).unwrap();

    let project = Project::open(dir.path()).unwrap();
    assert!(load::load_nodes(&project).is_err());
}
