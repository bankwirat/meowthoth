use meow_core::{embed, Project};
use meow_core::provider::fake::FakeEmbedder;
use std::fs;

fn proj(nodes: &[(&str,&str,&str)]) -> tempfile::TempDir {
    let dir = tempfile::tempdir().unwrap();
    let n = dir.path().join("sot/nodes"); fs::create_dir_all(&n).unwrap();
    for (id,ty,title) in nodes {
        fs::write(n.join(format!("{id}.md")),
          format!("---\nid: {id}\ntype: {ty}\ntrack: AI\ntitle: {title}\nstatus: confirmed\n---\nbody\n")).unwrap();
    }
    dir
}

#[test]
fn embeds_all_then_reuses_unchanged() {
    let dir = proj(&[("A","FR","alpha"),("B","BR","beta")]);
    let p = Project::open(dir.path()).unwrap();
    let e = FakeEmbedder::new();

    let s1 = embed::embed_nodes(&p, &e).unwrap();
    assert_eq!(s1.embedded, 2); assert_eq!(s1.total, 2);
    assert!(p.root.join(".meow/embeddings.json").exists());

    let s2 = embed::embed_nodes(&p, &e).unwrap();     // nothing changed
    assert_eq!(s2.embedded, 0); assert_eq!(s2.reused, 2);

    let store = embed::load_store(&p).unwrap();
    assert_eq!(store.entries.len(), 2);
    assert_eq!(store.entries["A"].vector.len(), 16);
}
