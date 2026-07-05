use crate::error::Result;

pub mod fake;
pub mod openai;

use crate::config::ProviderConfig;
use crate::error::Error;

/// Turns text into embedding vectors.
pub trait Embedder {
    fn embed(&self, texts: &[String]) -> Result<Vec<Vec<f32>>>;
}

/// A chat/completion LLM.
pub trait Llm {
    fn complete(&self, system: &str, user: &str) -> Result<String>;
}

/// Builds an `Embedder` for the configured provider.
///
/// Returns `FakeEmbedder` when `cfg.provider == "fake"`, else an
/// `OpenAiEmbedder` reading `OPENAI_API_KEY` from the environment.
/// `base_url` defaults to the OpenAI API but is overridable via
/// `cfg.base_url` — this is the OpenRouter seam.
pub fn build_embedder(cfg: &ProviderConfig) -> Result<Box<dyn Embedder>> {
    if cfg.provider == "fake" {
        return Ok(Box::new(fake::FakeEmbedder::new()));
    }
    let key = std::env::var("OPENAI_API_KEY")
        .map_err(|_| Error::Provider("OPENAI_API_KEY not set".into()))?;
    let base_url = cfg.base_url.clone()
        .unwrap_or_else(|| "https://api.openai.com/v1".into());
    Ok(Box::new(openai::OpenAiEmbedder {
        api_key: key, model: cfg.embed_model.clone(), base_url,
    }))
}

/// Builds an `Llm` for the configured provider.
///
/// Returns `FakeLlm { canned: "{}" }` when `cfg.provider == "fake"`, else an
/// `OpenAiLlm` reading `OPENAI_API_KEY` from the environment.
/// `base_url` defaults to the OpenAI API but is overridable via
/// `cfg.base_url` — this is the OpenRouter seam.
pub fn build_llm(cfg: &ProviderConfig) -> Result<Box<dyn Llm>> {
    if cfg.provider == "fake" {
        return Ok(Box::new(fake::FakeLlm { canned: "{}".into() }));
    }
    let key = std::env::var("OPENAI_API_KEY")
        .map_err(|_| Error::Provider("OPENAI_API_KEY not set".into()))?;
    let base_url = cfg.base_url.clone()
        .unwrap_or_else(|| "https://api.openai.com/v1".into());
    Ok(Box::new(openai::OpenAiLlm {
        api_key: key, model: cfg.chat_model.clone(), base_url,
    }))
}
