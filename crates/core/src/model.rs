use crate::error::{Error, Result};
use gray_matter::engine::YAML;
use gray_matter::Matter;
use serde::{Deserialize, Serialize};
use std::path::{Path, PathBuf};

fn default_confidence() -> f64 {
    1.0
}
fn default_status() -> String {
    "confirmed".to_string()
}
fn is_default_status(s: &String) -> bool {
    s == "confirmed"
}
fn is_default_confidence(c: &f64) -> bool {
    *c == 1.0
}

#[derive(Debug, Deserialize, Serialize)]
pub struct EdgeSpec {
    pub rel: String,
    pub to: String,
    #[serde(default = "default_status", skip_serializing_if = "is_default_status")]
    pub status: String,
    #[serde(default = "default_confidence", skip_serializing_if = "is_default_confidence")]
    pub confidence: f64,
}

#[derive(Debug, Deserialize, Serialize)]
pub struct Frontmatter {
    pub id: String,
    #[serde(rename = "type")]
    pub r#type: String,
    pub track: String,
    pub title: String,
    pub status: String,
    #[serde(default, skip_serializing_if = "Vec::is_empty")]
    pub edges: Vec<EdgeSpec>,
    #[serde(default, skip_serializing_if = "Vec::is_empty")]
    pub source_docs: Vec<String>,
}

#[derive(Debug)]
pub struct Node {
    pub fm: Frontmatter,
    pub body: String,
    pub path: PathBuf,
}

impl Node {
    pub fn parse(path: &Path, contents: &str) -> Result<Node> {
        let matter = Matter::<YAML>::new();
        let parsed = matter
            .parse::<Frontmatter>(contents)
            .map_err(|e| Error::Parse {
                path: path.to_path_buf(),
                message: e.to_string(),
            })?;
        let fm = parsed.data.ok_or_else(|| Error::Parse {
            path: path.to_path_buf(),
            message: "missing or invalid YAML frontmatter".to_string(),
        })?;
        Ok(Node {
            fm,
            body: parsed.content,
            path: path.to_path_buf(),
        })
    }
}
