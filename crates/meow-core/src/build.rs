use crate::error::{Error, Result};
use crate::load::load_nodes;
use crate::project::Project;
use lbug::{Connection, Database, SystemConfig, Value};
use std::collections::HashSet;
use std::fs;

pub struct BuildStats {
    pub nodes: usize,
    pub edges: usize,
    pub dangling: usize,
}

fn engine_err<E: std::fmt::Display>(e: E) -> Error {
    Error::Engine(e.to_string())
}

/// Open (or create) the graph database at the project's graph path.
/// Returns only the Database — callers make their own Connection locally
/// (Connection borrows Database, so they cannot be returned together).
pub fn open_database(project: &Project) -> Result<Database> {
    let path = project.graph_path();
    if let Some(parent) = path.parent() {
        fs::create_dir_all(parent).map_err(|e| Error::Io { path: parent.to_path_buf(), source: e })?;
    }
    Database::new(path.to_string_lossy().to_string(), SystemConfig::default())
        .map_err(engine_err)
}

pub fn build(project: &Project) -> Result<BuildStats> {
    let nodes = load_nodes(project)?;

    // Fresh, disposable rebuild: remove any prior on-disk graph.
    let path = project.graph_path();
    if path.exists() {
        // lbug stores the DB at this path (dir or file); remove either.
        if path.is_dir() {
            fs::remove_dir_all(&path).map_err(|e| Error::Io { path: path.clone(), source: e })?;
        } else {
            fs::remove_file(&path).map_err(|e| Error::Io { path: path.clone(), source: e })?;
        }
    }

    let db = open_database(project)?;
    let conn = Connection::new(&db).map_err(engine_err)?;

    // Schema.
    conn.query(
        "CREATE NODE TABLE Item(id STRING PRIMARY KEY, type STRING, track STRING, title STRING, status STRING)",
    ).map_err(engine_err)?;
    conn.query(
        "CREATE REL TABLE LINK(FROM Item TO Item, rel STRING, status STRING, confidence DOUBLE)",
    ).map_err(engine_err)?;

    // Insert nodes (prepared statement, no interpolation).
    let mut node_stmt = conn.prepare(
        "CREATE (:Item {id: $id, type: $type, track: $track, title: $title, status: $status})",
    ).map_err(engine_err)?;
    for n in &nodes {
        conn.execute(&mut node_stmt, vec![
            ("id", Value::String(n.fm.id.clone())),
            ("type", Value::String(n.fm.r#type.clone())),
            ("track", Value::String(n.fm.track.clone())),
            ("title", Value::String(n.fm.title.clone())),
            ("status", Value::String(n.fm.status.clone())),
        ]).map_err(engine_err)?;
    }

    // Insert edges after all nodes exist. Skip edges whose `to` doesn't
    // resolve to a known node id (they would be no-ops anyway) and count
    // them as dangling instead, so the reported edge count is truthful.
    let ids: HashSet<&str> = nodes.iter().map(|n| n.fm.id.as_str()).collect();

    let mut edge_stmt = conn.prepare(
        "MATCH (a:Item {id: $from}), (b:Item {id: $to}) \
         CREATE (a)-[:LINK {rel: $rel, status: $status, confidence: $confidence}]->(b)",
    ).map_err(engine_err)?;
    let mut edge_count = 0usize;
    let mut dangling_count = 0usize;
    for n in &nodes {
        for e in &n.fm.edges {
            if !ids.contains(e.to.as_str()) {
                dangling_count += 1;
                continue;
            }
            conn.execute(&mut edge_stmt, vec![
                ("from", Value::String(n.fm.id.clone())),
                ("to", Value::String(e.to.clone())),
                ("rel", Value::String(e.rel.clone())),
                ("status", Value::String(e.status.clone())),
                ("confidence", Value::Double(e.confidence)),
            ]).map_err(engine_err)?;
            edge_count += 1;
        }
    }

    Ok(BuildStats { nodes: nodes.len(), edges: edge_count, dangling: dangling_count })
}
