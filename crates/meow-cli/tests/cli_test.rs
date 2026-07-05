use assert_cmd::Command;
use predicates::prelude::*;
use std::fs;

fn project_with(nodes_spec: &[(&str, &str, &str)]) -> tempfile::TempDir {
    let dir = tempfile::tempdir().unwrap();
    let nodes = dir.path().join("sot/nodes");
    fs::create_dir_all(&nodes).unwrap();
    for (id, ty, extra) in nodes_spec {
        fs::write(nodes.join(format!("{id}.md")),
            format!("---\nid: {id}\ntype: {ty}\ntrack: AI\ntitle: t\nstatus: confirmed\n{extra}---\nb\n")).unwrap();
    }
    dir
}

#[test]
fn build_then_query() {
    let dir = project_with(&[
        ("BR-1", "BR", ""),
        ("FR-1", "FR", "edges:\n  - rel: COVERS\n    to: BR-1\n"),
    ]);
    Command::cargo_bin("meow").unwrap()
        .args(["build", "-p"]).arg(dir.path())
        .assert().success().stdout(predicate::str::contains("2 nodes"));

    Command::cargo_bin("meow").unwrap()
        .args(["query", "-p"]).arg(dir.path())
        .arg("MATCH (n:Item) RETURN n.id")
        .assert().success().stdout(predicate::str::contains("FR-1"));
}

#[test]
fn check_fails_on_uncovered_fr() {
    let dir = project_with(&[("FR-2", "FR", "")]); // uncovered + orphan
    Command::cargo_bin("meow").unwrap()
        .args(["check", "-p"]).arg(dir.path())
        .assert().failure().stderr(predicate::str::contains("FR-2"));
}
