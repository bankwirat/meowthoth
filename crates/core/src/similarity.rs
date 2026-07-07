use crate::embed::load_store;
use crate::error::{Error, Result};
use crate::project::Project;

pub fn cosine(a: &[f32], b: &[f32]) -> f32 {
    let dot: f32 = a.iter().zip(b).map(|(x, y)| x * y).sum();
    let na: f32 = a.iter().map(|x| x * x).sum::<f32>().sqrt();
    let nb: f32 = b.iter().map(|x| x * x).sum::<f32>().sqrt();
    if na == 0.0 || nb == 0.0 { 0.0 } else { dot / (na * nb) }
}

pub fn nearest(project: &Project, id: &str, k: usize) -> Result<Vec<(String, f32)>> {
    let store = load_store(project)?;
    let target = store.entries.get(id)
        .ok_or_else(|| Error::Provider(format!("no embedding for {id} (run `backbone embed`)")))?;
    let mut scored: Vec<(String, f32)> = store.entries.iter()
        .filter(|(other, _)| other.as_str() != id)
        .map(|(other, e)| (other.clone(), cosine(&target.vector, &e.vector)))
        .collect();
    scored.sort_by(|a, b| b.1.partial_cmp(&a.1).unwrap_or(std::cmp::Ordering::Equal));
    scored.truncate(k);
    Ok(scored)
}
