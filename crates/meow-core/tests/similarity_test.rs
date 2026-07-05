use meow_core::{embed, similarity, Project};
use meow_core::provider::fake::FakeEmbedder;
use std::fs;

#[test]
fn nearest_ranks_similar_text_first() {
    let dir = tempfile::tempdir().unwrap();
    let n = dir.path().join("sot/nodes"); fs::create_dir_all(&n).unwrap();
    for (id, title) in [("A","payment refund flow"),("B","payment refund process"),("C","banana smoothie")] {
        fs::write(n.join(format!("{id}.md")),
          format!("---\nid: {id}\ntype: FR\ntrack: AI\ntitle: {title}\nstatus: confirmed\n---\nb\n")).unwrap();
    }
    let p = Project::open(dir.path()).unwrap();
    embed::embed_nodes(&p, &FakeEmbedder::new()).unwrap();

    let near = similarity::nearest(&p, "A", 2).unwrap();
    assert_eq!(near.len(), 2);
    assert_eq!(near[0].0, "B");         // most similar first
    assert!(near[0].1 >= near[1].1);    // sorted desc
}

#[test]
fn cosine_basics() {
    assert!((similarity::cosine(&[1.0,0.0], &[1.0,0.0]) - 1.0).abs() < 1e-6);
    assert!(similarity::cosine(&[1.0,0.0], &[0.0,1.0]).abs() < 1e-6);
    assert_eq!(similarity::cosine(&[0.0,0.0], &[1.0,1.0]), 0.0);
}
