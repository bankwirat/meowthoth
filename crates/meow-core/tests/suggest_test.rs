use meow_core::{suggest, Project};
use meow_core::provider::fake::{FakeEmbedder, FakeLlm};
use std::fs;

#[test]
fn suggest_writes_valid_suggestions_only() {
    let dir = tempfile::tempdir().unwrap();
    let n = dir.path().join("sot/nodes"); fs::create_dir_all(&n).unwrap();
    for (id,ty,title) in [("BR-1","BR","refund policy"),("FR-1","FR","refund screen")] {
        fs::write(n.join(format!("{id}.md")),
          format!("---\nid: {id}\ntype: {ty}\ntrack: AI\ntitle: {title}\nstatus: confirmed\n---\nb\n")).unwrap();
    }
    let p = Project::open(dir.path()).unwrap();
    // Scripted LLM: one valid edge to BR-1, one bogus edge to a missing id (must be dropped).
    let llm = FakeLlm { canned: r#"[
      {"to":"BR-1","rel":"COVERS","confidence":0.9,"rationale":"refund"},
      {"to":"NOPE","rel":"COVERS","confidence":0.5,"rationale":"bad"}
    ]"#.into() };

    let count = suggest::suggest(&p, &FakeEmbedder::new(), &llm, 3).unwrap();
    let file = suggest::load_suggestions(&p).unwrap();
    // Every returned suggestion's `to` is a real node; the NOPE edge was dropped.
    assert!(file.suggestions.iter().all(|s| s.to == "BR-1"));
    assert!(count >= 1);
    assert!(p.root.join(".meow/suggestions.json").exists());
}

#[test]
fn suggest_drops_selfloop_alreadylinked_and_leaves_sot_untouched() {
    let dir = tempfile::tempdir().unwrap();
    let n = dir.path().join("sot/nodes"); fs::create_dir_all(&n).unwrap();
    fs::write(n.join("FR-1.md"),
      "---\nid: FR-1\ntype: FR\ntrack: AI\ntitle: refund screen\nstatus: confirmed\nedges:\n  - rel: COVERS\n    to: BR-1\n---\nb\n").unwrap();
    fs::write(n.join("BR-1.md"),
      "---\nid: BR-1\ntype: BR\ntrack: AI\ntitle: refund policy\nstatus: confirmed\n---\nb\n").unwrap();

    let fr1_before = fs::read_to_string(n.join("FR-1.md")).unwrap();
    let br1_before = fs::read_to_string(n.join("BR-1.md")).unwrap();

    let p = Project::open(dir.path()).unwrap();
    // Scripted reply contains a self-loop (to FR-1) and an already-linked edge (to BR-1).
    // Both must be dropped by suggest's existing drop logic.
    let llm = FakeLlm { canned: r#"[
      {"to":"FR-1","rel":"COVERS","confidence":0.9,"rationale":"selfloop"},
      {"to":"BR-1","rel":"COVERS","confidence":0.9,"rationale":"already linked"}
    ]"#.into() };

    suggest::suggest(&p, &FakeEmbedder::new(), &llm, 3).unwrap();
    let file = suggest::load_suggestions(&p).unwrap();
    assert!(!file.suggestions.iter().any(|s| s.from == "FR-1" && s.to == "FR-1"));
    assert!(!file.suggestions.iter().any(|s| s.from == "FR-1" && s.to == "BR-1"));

    // SOT files must remain byte-for-byte unchanged.
    assert_eq!(fs::read_to_string(n.join("FR-1.md")).unwrap(), fr1_before);
    assert_eq!(fs::read_to_string(n.join("BR-1.md")).unwrap(), br1_before);
}
