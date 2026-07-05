use crate::error::Result;

pub mod fake;

/// Turns text into embedding vectors.
pub trait Embedder {
    fn embed(&self, texts: &[String]) -> Result<Vec<Vec<f32>>>;
}

/// A chat/completion LLM.
pub trait Llm {
    fn complete(&self, system: &str, user: &str) -> Result<String>;
}
