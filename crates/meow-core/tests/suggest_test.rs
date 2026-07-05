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
