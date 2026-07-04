use meow_core::{check, Project};
use std::fs;

fn n(nodes: &std::path::Path, id: &str, ty: &str, extra: &str) {
    fs::write(nodes.join(format!("{id}.md")),
        format!("---\nid: {id}\ntype: {ty}\ntrack: AI\ntitle: t\nstatus: confirmed\n{extra}---\nb\n")).unwrap();
}

#[test]
fn detects_dangling_uncovered_and_orphans() {
    let dir = tempfile::tempdir().unwrap();
    let nodes = dir.path().join("sot/nodes");
    fs::create_dir_all(&nodes).unwrap();
    n(&nodes, "BR-1", "BR", "");                                            // referenced by FR-1
    n(&nodes, "FR-1", "FR", "edges:\n  - rel: COVERS\n    to: BR-1\n");     // covered, ok
    n(&nodes, "FR-2", "FR", "");                                            // uncovered FR + orphan
    n(&nodes, "FR-3", "FR", "edges:\n  - rel: COVERS\n    to: MISSING\n");  // dangling

    let project = Project::open(dir.path()).unwrap();
    let report = check::check(&project).unwrap();

    assert!(report.uncovered_frs.contains(&"FR-2".to_string()));
    assert!(report.orphans.contains(&"FR-2".to_string()));
    assert_eq!(report.dangling_edges.len(), 1);
    assert_eq!(report.dangling_edges[0].to, "MISSING");
    assert!(!report.is_ok());
}
