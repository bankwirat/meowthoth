use crate::error::{Error, Result};
use crate::model::{EdgeSpec, Node};
use crate::project::Project;
use crate::suggest::{load_suggestions, SuggestionFile};
use std::fs;

fn write_node(node: &Node) -> Result<()> {
    let yaml = serde_norway::to_string(&node.fm)
        .map_err(|e| Error::Provider(format!("yaml serialize: {e}")))?;
    let contents = format!("---\n{yaml}---\n{}", node.body);
    fs::write(&node.path, contents)
        .map_err(|e| Error::Io { path: node.path.clone(), source: e })
}

pub fn promote(project: &Project, from_ids: &[String]) -> Result<usize> {
    let file = load_suggestions(project)?;
    let want = |from: &str| from_ids.is_empty() || from_ids.iter().any(|x| x == from);

    let (promote_now, keep): (Vec<_>, Vec<_>) =
        file.suggestions.into_iter().partition(|s| want(&s.from));

    let mut promoted = 0usize;
    // Group promotions by source node file, edit each once.
    use std::collections::HashMap;
    let mut by_from: HashMap<String, Vec<_>> = HashMap::new();
    for s in promote_now { by_from.entry(s.from.clone()).or_default().push(s); }

    for (from_id, sugs) in by_from {
        let path = project.nodes_dir().join(format!("{from_id}.md"));
        let text = fs::read_to_string(&path)
            .map_err(|e| Error::Io { path: path.clone(), source: e })?;
        let mut node = Node::parse(&path, &text)?;
        for s in sugs {
            let dup = node.fm.edges.iter().any(|e| e.to == s.to && e.rel == s.rel);
            if dup { continue; }
            node.fm.edges.push(EdgeSpec {
                rel: s.rel, to: s.to, status: "confirmed".into(), confidence: s.confidence,
            });
            promoted += 1;
        }
        write_node(&node)?;
    }

    // Persist the remaining (unpromoted) suggestions.
    let remaining = SuggestionFile { suggestions: keep };
    let sp = project.root.join(".meow/suggestions.json");
    fs::write(&sp, serde_json::to_string_pretty(&remaining).unwrap())
        .map_err(|e| Error::Io { path: sp.clone(), source: e })?;
    Ok(promoted)
}
