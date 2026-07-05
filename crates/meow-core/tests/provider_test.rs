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

use meow_core::config::ProviderConfig;
use meow_core::provider::build_embedder;

#[test]
fn build_embedder_returns_fake_when_configured() {
    let cfg = ProviderConfig { provider: "fake".into(), ..Default::default() };
    let e = build_embedder(&cfg).unwrap();
    let v = e.embed(&["x".into()]).unwrap();
    assert_eq!(v.len(), 1);
}

#[test]
#[ignore] // needs OPENAI_API_KEY; run with: cargo test -- --ignored
fn openai_embedder_live() {
    let cfg = ProviderConfig::default(); // provider=openai
    let e = build_embedder(&cfg).unwrap();
    let v = e.embed(&["hello".into()]).unwrap();
    assert!(v[0].len() >= 256);
}

use meow_core::provider::build_llm;

#[test]
fn build_llm_returns_fake_when_configured() {
    let cfg = meow_core::config::ProviderConfig { provider: "fake".into(), ..Default::default() };
    let l = build_llm(&cfg).unwrap();
    assert_eq!(l.complete("s","u").unwrap(), "{}");
}
