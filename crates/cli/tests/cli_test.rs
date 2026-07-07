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
    Command::cargo_bin("backbone").unwrap()
        .args(["build", "-p"]).arg(dir.path())
        .assert().success().stdout(predicate::str::contains("2 nodes"));

    Command::cargo_bin("backbone").unwrap()
        .args(["query", "-p"]).arg(dir.path())
        .arg("MATCH (n:Item) RETURN n.id")
        .assert().success().stdout(predicate::str::contains("FR-1"));
}

#[test]
fn check_fails_on_uncovered_fr() {
    let dir = project_with(&[("FR-2", "FR", "")]); // uncovered + orphan
    Command::cargo_bin("backbone").unwrap()
        .args(["check", "-p"]).arg(dir.path())
        .assert().failure().stderr(predicate::str::contains("FR-2"));
}

#[test]
fn embed_similar_and_promote_via_fake_provider() {
    let dir = tempfile::tempdir().unwrap();
    let nd = dir.path().join("sot/nodes"); fs::create_dir_all(&nd).unwrap();
    fs::create_dir_all(dir.path().join(".backbone")).unwrap();
    fs::write(dir.path().join(".backbone/config.toml"), "[provider]\nprovider = \"fake\"\n").unwrap();
    for (id,title) in [("A","refund flow"),("B","refund process")] {
        fs::write(nd.join(format!("{id}.md")),
          format!("---\nid: {id}\ntype: FR\ntrack: AI\ntitle: {title}\nstatus: confirmed\n---\nb\n")).unwrap();
    }
    // embed
    Command::cargo_bin("backbone").unwrap().args(["embed","-p"]).arg(dir.path())
        .assert().success().stdout(predicate::str::contains("embedded"));
    // similar
    Command::cargo_bin("backbone").unwrap().args(["similar","A","-p"]).arg(dir.path())
        .assert().success().stdout(predicate::str::contains("B"));
    // promote (seed a suggestion first)
    fs::write(dir.path().join(".backbone/suggestions.json"),
      r#"{"suggestions":[{"from":"A","rel":"RELATES_TO","to":"B","confidence":0.8,"rationale":"x"}]}"#).unwrap();
    Command::cargo_bin("backbone").unwrap().args(["promote","-p"]).arg(dir.path())
        .assert().success().stdout(predicate::str::contains("promoted 1"));
}
