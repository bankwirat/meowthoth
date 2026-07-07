use crate::error::{Error, Result};
use std::path::{Path, PathBuf};

pub struct Project {
    pub root: PathBuf,
}

impl Project {
    pub fn open(dir: &Path) -> Result<Project> {
        let nodes = dir.join("sot/nodes");
        if !nodes.is_dir() {
            return Err(Error::MissingNodesDir(nodes));
        }
        Ok(Project { root: dir.to_path_buf() })
    }

    pub fn nodes_dir(&self) -> PathBuf {
        self.root.join("sot/nodes")
    }

    pub fn graph_path(&self) -> PathBuf {
        self.root.join(".backbone/graph.lbug")
    }
}
