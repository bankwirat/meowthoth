use crate::build::open_database;
use crate::error::{Error, Result};
use crate::project::Project;
use lbug::{Connection, Value};

pub struct QueryOutput {
    pub columns: Vec<String>,
    pub rows: Vec<Vec<String>>,
}

fn engine_err<E: std::fmt::Display>(e: E) -> Error {
    Error::Engine(e.to_string())
}

/// Render a cell value as a plain string for display/JSON.
fn value_to_string(v: &Value) -> String {
    match v {
        Value::String(s) => s.clone(),
        other => format!("{other}"), // Value implements Display; covers Int64/Double/Bool/Null/etc.
    }
}

pub fn run(project: &Project, cypher: &str) -> Result<QueryOutput> {
    if !project.graph_path().exists() {
        return Err(Error::Engine("graph not built — run `backbone build` first".to_string()));
    }
    let db = open_database(project)?;
    let conn = Connection::new(&db).map_err(engine_err)?;
    let result = conn.query(cypher).map_err(engine_err)?;
    let columns = result.get_column_names();
    let mut rows = Vec::new();
    for row in result {
        rows.push(row.iter().map(value_to_string).collect());
    }
    Ok(QueryOutput { columns, rows })
}
