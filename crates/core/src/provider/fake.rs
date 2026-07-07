use crate::error::Result;
use super::{Embedder, Llm};

pub const FAKE_DIM: usize = 16;

pub struct FakeEmbedder;
impl FakeEmbedder {
    pub fn new() -> Self { FakeEmbedder }
}
impl Default for FakeEmbedder { fn default() -> Self { Self::new() } }

impl Embedder for FakeEmbedder {
    fn embed(&self, texts: &[String]) -> Result<Vec<Vec<f32>>> {
        Ok(texts.iter().map(|t| {
            let mut v = vec![0f32; FAKE_DIM];
            for tok in t.to_lowercase().split(|c: char| !c.is_alphanumeric()) {
                if tok.is_empty() { continue; }
                // stable per-token FNV hash → bucket + sign (feature hashing trick);
                // same token always lands in the same bucket with the same sign, so
                // shared tokens between two texts reinforce each other while an
                // unrelated token's random sign tends to cancel rather than pile up.
                let mut h: u32 = 2166136261;
                for b in tok.bytes() { h = (h ^ b as u32).wrapping_mul(16777619); }
                let idx = (h as usize) % FAKE_DIM;
                let sign: f32 = if (h >> 16) & 1 == 0 { 1.0 } else { -1.0 };
                v[idx] += sign;
            }
            v
        }).collect())
    }
}

pub struct FakeLlm { pub canned: String }
impl Llm for FakeLlm {
    fn complete(&self, _system: &str, _user: &str) -> Result<String> {
        Ok(self.canned.clone())
    }
}
