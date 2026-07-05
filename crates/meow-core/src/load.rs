use crate::error::{Error, Result};
use crate::model::Node;
use crate::project::Project;
use std::collections::HashMap;
use std::fs;
use std::path::PathBuf;

pub fn load_nodes(project: &Project) -> Result<Vec<Node>> {
    let dir = project.nodes_dir();
    let mut nodes = Vec::new();
    let mut seen: HashMap<String, PathBuf> = HashMap::new();

    let entries = fs::read_dir(&dir).map_err(|e| Error::Io { path: dir.clone(), source: e })?;
    for entry in entries {
        let entry = entry.map_err(|e| Error::Io { path: dir.clone(), source: e })?;
        let path = entry.path();
        if path.extension().and_then(|s| s.to_str()) != Some("md") {
            continue;
        }
        let contents = fs::read_to_string(&path)
            .map_err(|e| Error::Io { path: path.clone(), source: e })?;
        let node = Node::parse(&path, &contents)?;
        if let Some(first) = seen.get(&node.fm.id) {
            return Err(Error::DuplicateId { id: node.fm.id.clone(), first: first.clone() });
        }
        seen.insert(node.fm.id.clone(), path.clone());
        nodes.push(node);
    }
    Ok(nodes)
}
