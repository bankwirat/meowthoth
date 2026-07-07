use crate::error::{Error, Result};
use crate::project::Project;
use serde::Deserialize;
use std::fs;

#[derive(Debug, Clone, Deserialize)]
pub struct ProviderConfig {
    #[serde(default = "default_provider")]
    pub provider: String,
    #[serde(default = "default_embed_model")]
    pub embed_model: String,
    #[serde(default = "default_chat_model")]
    pub chat_model: String,
    #[serde(default)]
    pub base_url: Option<String>,
}
fn default_provider() -> String { "openai".into() }
fn default_embed_model() -> String { "text-embedding-3-small".into() }
fn default_chat_model() -> String { "gpt-4o-mini".into() }

impl Default for ProviderConfig {
    fn default() -> Self {
        ProviderConfig {
            provider: default_provider(),
            embed_model: default_embed_model(),
            chat_model: default_chat_model(),
            base_url: None,
        }
    }
}

#[derive(Debug, Deserialize)]
struct ConfigFile { provider: Option<ProviderConfig> }

impl ProviderConfig {
    pub fn load(project: &Project) -> Result<ProviderConfig> {
        let path = project.root.join(".backbone/config.toml");
        if !path.exists() { return Ok(ProviderConfig::default()); }
        let text = fs::read_to_string(&path)
            .map_err(|e| Error::Io { path: path.clone(), source: e })?;
        let parsed: ConfigFile = toml::from_str(&text)
            .map_err(|e| Error::Config(e.to_string()))?;
        Ok(parsed.provider.unwrap_or_default())
    }
}
