use meow_core::provider::{Embedder, Llm};
use meow_core::provider::fake::{FakeEmbedder, FakeLlm};

#[test]
fn fake_embedder_is_deterministic_and_shaped() {
    let e = FakeEmbedder::new();
    let a = e.embed(&["hello world".into()]).unwrap();
    let b = e.embed(&["hello world".into()]).unwrap();
    assert_eq!(a, b);                       // deterministic
    assert_eq!(a[0].len(), 16);             // fixed dim
}

#[test]
fn fake_embedder_similar_text_closer_than_unrelated() {
    let e = FakeEmbedder::new();
    let v = e.embed(&[
        "payment refund flow".into(),
        "payment refund process".into(),
        "banana smoothie recipe".into(),
    ]).unwrap();
    let cos = |a: &Vec<f32>, b: &Vec<f32>| {
        let d: f32 = a.iter().zip(b).map(|(x, y)| x * y).sum();
        let na: f32 = a.iter().map(|x| x * x).sum::<f32>().sqrt();
        let nb: f32 = b.iter().map(|x| x * x).sum::<f32>().sqrt();
        d / (na * nb)
    };
    assert!(cos(&v[0], &v[1]) > cos(&v[0], &v[2]));
}

#[test]
fn fake_llm_returns_canned() {
    let l = FakeLlm { canned: "hi".into() };
    assert_eq!(l.complete("sys", "user").unwrap(), "hi");
}
