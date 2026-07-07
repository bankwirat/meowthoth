use crate::error::{Error, Result};
use crate::load::load_nodes;
use crate::model::Node;
use crate::project::Project;
use crate::provider::Embedder;
use serde::{Deserialize, Serialize};
use sha2::{Digest, Sha256};
use std::collections::HashMap;
use std::fs;

#[derive(Debug, Serialize, Deserialize, Default)]
pub struct EmbeddingStore {
    pub dim: usize,
    pub entries: HashMap<String, EmbeddingEntry>,
}
#[derive(Debug, Serialize, Deserialize)]
pub struct EmbeddingEntry { pub hash: String, pub vector: Vec<f32> }

pub struct EmbedStats { pub embedded: usize, pub reused: usize, pub total: usize }

pub fn text_hash(node: &Node) -> String {
    let mut h = Sha256::new();
    h.update(node.fm.title.as_bytes());
    h.update(b"\n");
    h.update(node.body.as_bytes());
    format!("{:x}", h.finalize())
}

fn store_path(project: &Project) -> std::path::PathBuf {
    project.root.join(".backbone/embeddings.json")
}

pub fn load_store(project: &Project) -> Result<EmbeddingStore> {
    let path = store_path(project);
    if !path.exists() { return Ok(EmbeddingStore::default()); }
    let text = fs::read_to_string(&path).map_err(|e| Error::Io { path: path.clone(), source: e })?;
    serde_json::from_str(&text).map_err(|e| Error::Provider(format!("bad embeddings.json: {e}")))
}

pub fn embed_nodes(project: &Project, embedder: &dyn Embedder) -> Result<EmbedStats> {
    let nodes = load_nodes(project)?;
    let mut store = load_store(project)?;
    let current_ids: std::collections::HashSet<&str> = nodes.iter().map(|n| n.fm.id.as_str()).collect();
    store.entries.retain(|id, _| current_ids.contains(id.as_str())); // drop deleted

    let mut to_embed: Vec<(&Node, String)> = Vec::new();
    let mut reused = 0usize;
    for n in &nodes {
        let h = text_hash(n);
        match store.entries.get(&n.fm.id) {
            Some(e) if e.hash == h => reused += 1,
            _ => to_embed.push((n, h)),
        }
    }
    if !to_embed.is_empty() {
        let texts: Vec<String> = to_embed.iter()
            .map(|(n, _)| format!("{}\n{}", n.fm.title, n.body)).collect();
        let vectors = embedder.embed(&texts)?;
        if vectors.len() != to_embed.len() {
            return Err(Error::Provider("embedding count mismatch".into()));
        }
        for ((n, h), vector) in to_embed.iter().zip(vectors) {
            if store.dim == 0 { store.dim = vector.len(); }
            store.entries.insert(n.fm.id.clone(), EmbeddingEntry { hash: h.clone(), vector });
        }
    }
    let path = store_path(project);
    if let Some(parent) = path.parent() {
        fs::create_dir_all(parent).map_err(|e| Error::Io { path: parent.to_path_buf(), source: e })?;
    }
    fs::write(&path, serde_json::to_string_pretty(&store).unwrap())
        .map_err(|e| Error::Io { path: path.clone(), source: e })?;
    Ok(EmbedStats { embedded: to_embed.len(), reused, total: nodes.len() })
}
