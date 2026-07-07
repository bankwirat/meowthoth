use crate::error::Result;
use crate::load::load_nodes;
use crate::project::Project;
use std::collections::HashSet;

pub struct Dangling {
    pub from: String,
    pub rel: String,
    pub to: String,
}

pub struct CheckReport {
    pub dangling_edges: Vec<Dangling>,
    pub uncovered_frs: Vec<String>,
    pub orphans: Vec<String>,
}

impl CheckReport {
    pub fn is_ok(&self) -> bool {
        self.dangling_edges.is_empty() && self.uncovered_frs.is_empty() && self.orphans.is_empty()
    }
}

fn is_fr(ty: &str) -> bool {
    ty == "FR" || ty == "functional-requirement"
}
fn is_source(ty: &str) -> bool {
    ty == "SOURCE" || ty == "source"
}

pub fn check(project: &Project) -> Result<CheckReport> {
    let nodes = load_nodes(project)?;
    let ids: HashSet<&str> = nodes.iter().map(|n| n.fm.id.as_str()).collect();

    // Which ids appear as the target of some edge (have an incoming edge).
    let mut has_incoming: HashSet<&str> = HashSet::new();
    for n in &nodes {
        for e in &n.fm.edges {
            has_incoming.insert(e.to.as_str());
        }
    }

    let mut dangling_edges = Vec::new();
    let mut uncovered_frs = Vec::new();
    let mut orphans = Vec::new();

    for n in &nodes {
        for e in &n.fm.edges {
            if !ids.contains(e.to.as_str()) {
                dangling_edges.push(Dangling {
                    from: n.fm.id.clone(), rel: e.rel.clone(), to: e.to.clone(),
                });
            }
        }
        if is_fr(&n.fm.r#type) && !n.fm.edges.iter().any(|e| e.rel == "COVERS") {
            uncovered_frs.push(n.fm.id.clone());
        }
        let has_outgoing = !n.fm.edges.is_empty();
        let incoming = has_incoming.contains(n.fm.id.as_str());
        if !is_source(&n.fm.r#type) && !has_outgoing && !incoming {
            orphans.push(n.fm.id.clone());
        }
    }

    Ok(CheckReport { dangling_edges, uncovered_frs, orphans })
}
