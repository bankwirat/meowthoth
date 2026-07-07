use crate::error::{Error, Result};
use super::{Embedder, Llm};
use serde::{Deserialize, Serialize};

pub struct OpenAiEmbedder {
    pub api_key: String,
    pub model: String,
    pub base_url: String,
}

#[derive(Serialize)]
struct EmbedReq<'a> { model: &'a str, input: &'a [String] }
#[derive(Deserialize)]
struct EmbedResp { data: Vec<EmbedData> }
#[derive(Deserialize)]
struct EmbedData { embedding: Vec<f32> }

impl Embedder for OpenAiEmbedder {
    fn embed(&self, texts: &[String]) -> Result<Vec<Vec<f32>>> {
        if texts.is_empty() { return Ok(vec![]); }
        let client = reqwest::blocking::Client::new();
        let resp = client
            .post(format!("{}/embeddings", self.base_url))
            .bearer_auth(&self.api_key)
            .json(&EmbedReq { model: &self.model, input: texts })
            .send()
            .map_err(|e| Error::Provider(e.to_string()))?;
        if !resp.status().is_success() {
            let code = resp.status();
            let body = resp.text().unwrap_or_default();
            return Err(Error::Provider(format!("embeddings {code}: {body}")));
        }
        let parsed: EmbedResp = resp.json().map_err(|e| Error::Provider(e.to_string()))?;
        Ok(parsed.data.into_iter().map(|d| d.embedding).collect())
    }
}

pub struct OpenAiLlm { pub api_key: String, pub model: String, pub base_url: String }

#[derive(Serialize)]
struct ChatReq<'a> { model: &'a str, messages: Vec<Msg<'a>>, temperature: f32 }
#[derive(Serialize)]
struct Msg<'a> { role: &'a str, content: &'a str }
#[derive(Deserialize)]
struct ChatResp { choices: Vec<Choice> }
#[derive(Deserialize)]
struct Choice { message: MsgOut }
#[derive(Deserialize)]
struct MsgOut { content: String }

impl Llm for OpenAiLlm {
    fn complete(&self, system: &str, user: &str) -> Result<String> {
        let client = reqwest::blocking::Client::new();
        let resp = client
            .post(format!("{}/chat/completions", self.base_url))
            .bearer_auth(&self.api_key)
            .json(&ChatReq {
                model: &self.model,
                messages: vec![
                    Msg { role: "system", content: system },
                    Msg { role: "user", content: user },
                ],
                temperature: 0.0,
            })
            .send().map_err(|e| Error::Provider(e.to_string()))?;
        if !resp.status().is_success() {
            let code = resp.status();
            return Err(Error::Provider(format!("chat {code}: {}", resp.text().unwrap_or_default())));
        }
        let parsed: ChatResp = resp.json().map_err(|e| Error::Provider(e.to_string()))?;
        parsed.choices.into_iter().next()
            .map(|c| c.message.content)
            .ok_or_else(|| Error::Provider("no choices in chat response".into()))
    }
}
