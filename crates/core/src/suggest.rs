use crate::embed::embed_nodes;
use crate::error::{Error, Result};
use crate::load::load_nodes;
use crate::project::Project;
use crate::provider::{Embedder, Llm};
use crate::similarity::nearest;
use serde::{Deserialize, Serialize};
use std::collections::HashSet;
use std::fs;

#[derive(Debug, Serialize, Deserialize)]
pub struct Suggestion {
    pub from: String, pub rel: String, pub to: String,
    pub confidence: f64, pub rationale: String,
}
#[derive(Debug, Serialize, Deserialize, Default)]
pub struct SuggestionFile { pub suggestions: Vec<Suggestion> }

#[derive(Deserialize)]
struct LlmEdge { to: String, rel: String, confidence: f64, #[serde(default)] rationale: String }

const SYSTEM: &str = "You are a requirements-traceability assistant. Given a node and candidate \
target nodes, propose typed edges that should link them. Reply with ONLY a JSON array of \
objects {\"to\":\"<id>\",\"rel\":\"<COVERS|REALIZES|SPECIFIES|VALIDATES|DERIVES_FROM|RELATES_TO>\",\
\"confidence\":<0..1>,\"rationale\":\"<short>\"}. Use only the candidate ids provided. \
If none apply, reply [].";

fn store_path(p: &Project) -> std::path::PathBuf { p.root.join(".backbone/suggestions.json") }

pub fn load_suggestions(project: &Project) -> Result<SuggestionFile> {
    let path = store_path(project);
    if !path.exists() { return Ok(SuggestionFile::default()); }
    let t = fs::read_to_string(&path).map_err(|e| Error::Io { path: path.clone(), source: e })?;
    serde_json::from_str(&t).map_err(|e| Error::Provider(format!("bad suggestions.json: {e}")))
}

pub fn suggest(project: &Project, embedder: &dyn Embedder, llm: &dyn Llm, k: usize) -> Result<usize> {
    embed_nodes(project, embedder)?;
    let nodes = load_nodes(project)?;
    let ids: HashSet<&str> = nodes.iter().map(|n| n.fm.id.as_str()).collect();

    let mut out: Vec<Suggestion> = Vec::new();
    for n in &nodes {
        let existing: HashSet<&str> = n.fm.edges.iter().map(|e| e.to.as_str()).collect();
        let cands = match nearest(project, &n.fm.id, k) { Ok(c) => c, Err(_) => continue };
        if cands.is_empty() { continue; }
        let cand_ids: Vec<&str> = cands.iter().map(|(id, _)| id.as_str()).collect();
        let user = format!(
            "Node {} (type {}): {}\nCandidates: {}\n",
            n.fm.id, n.fm.r#type, n.fm.title, cand_ids.join(", ")
        );
        let reply = match llm.complete(SYSTEM, &user) { Ok(r) => r, Err(_) => continue };
        let edges: Vec<LlmEdge> = match serde_json::from_str(reply.trim()) {
            Ok(e) => e, Err(_) => continue, // skip malformed reply for this node
        };
        for e in edges {
            if !ids.contains(e.to.as_str()) { continue; }   // must be a real node
            if e.to == n.fm.id { continue; }                 // no self-loop
            if existing.contains(e.to.as_str()) { continue; }// already linked (confirmed)
            out.push(Suggestion {
                from: n.fm.id.clone(), rel: e.rel, to: e.to,
                confidence: e.confidence.clamp(0.0, 1.0), rationale: e.rationale,
            });
        }
    }
    let file = SuggestionFile { suggestions: out };
    let path = store_path(project);
    if let Some(parent) = path.parent() {
        fs::create_dir_all(parent).map_err(|e| Error::Io { path: parent.to_path_buf(), source: e })?;
    }
    fs::write(&path, serde_json::to_string_pretty(&file).unwrap())
        .map_err(|e| Error::Io { path: path.clone(), source: e })?;
    Ok(file.suggestions.len())
}
