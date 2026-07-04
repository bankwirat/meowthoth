use meow_core::Project;
use std::fs;

#[test]
fn open_resolves_paths_and_requires_nodes_dir() {
    let dir = tempfile::tempdir().unwrap();
    fs::create_dir_all(dir.path().join("sot/nodes")).unwrap();

    let project = Project::open(dir.path()).unwrap();
    assert_eq!(project.nodes_dir(), dir.path().join("sot/nodes"));
    assert_eq!(project.graph_path(), dir.path().join(".meow/graph.lbug"));
}

#[test]
fn open_errors_when_sot_missing() {
    let dir = tempfile::tempdir().unwrap();
    assert!(Project::open(dir.path()).is_err());
}
