use clap::{Parser, Subcommand};
use meow_core::{build, check, query, report, Project};
use std::path::PathBuf;
use std::process::ExitCode;

#[derive(Parser)]
#[command(name = "meow", version, about = "SOT traceability backbone")]
struct Cli {
    #[command(subcommand)]
    command: Commands,
}

#[derive(Subcommand)]
enum Commands {
    /// Rebuild the graph from the SOT files
    Build { #[arg(short, long, default_value = ".")] project: PathBuf },
    /// Run a Cypher query
    Query {
        #[arg(short, long, default_value = ".")] project: PathBuf,
        cypher: String,
    },
    /// Referential-integrity + coverage gate (non-zero exit on problems)
    Check { #[arg(short, long, default_value = ".")] project: PathBuf },
    /// Emit the traceability matrix; with --viz, write a Cytoscape HTML file
    Report {
        #[arg(short, long, default_value = ".")] project: PathBuf,
        #[arg(long)] viz: Option<PathBuf>,
    },
    /// Compute and cache node embeddings
    Embed { #[arg(short, long, default_value = ".")] project: PathBuf },
    /// Find nearest neighbors for a node by embedding similarity
    Similar {
        id: String,
        #[arg(short, long, default_value = ".")] project: PathBuf,
        #[arg(long, default_value_t = 5)] k: usize,
    },
    /// Suggest new edges via LLM and write them to .meow/suggestions.json
    Suggest {
        #[arg(short, long, default_value = ".")] project: PathBuf,
        #[arg(long, default_value_t = 5)] k: usize,
    },
    /// Promote suggested edges into the SOT front-matter
    Promote {
        ids: Vec<String>,
        #[arg(short, long, default_value = ".")] project: PathBuf,
    },
}

fn run() -> meow_core::Result<ExitCode> {
    let cli = Cli::parse();
    match cli.command {
        Commands::Build { project } => {
            let p = Project::open(&project)?;
            let s = build::build(&p)?;
            println!("built {} nodes, {} edges", s.nodes, s.edges);
            if s.dangling > 0 {
                eprintln!(
                    "warning: {} edge(s) reference unknown node ids (run `meow check` for details)",
                    s.dangling
                );
            }
            Ok(ExitCode::SUCCESS)
        }
        Commands::Query { project, cypher } => {
            let p = Project::open(&project)?;
            let out = query::run(&p, &cypher)?;
            println!("{}", out.columns.join("\t"));
            for row in out.rows {
                println!("{}", row.join("\t"));
            }
            Ok(ExitCode::SUCCESS)
        }
        Commands::Check { project } => {
            let p = Project::open(&project)?;
            let r = check::check(&p)?;
            for d in &r.dangling_edges {
                eprintln!("dangling: {} -{}-> {}", d.from, d.rel, d.to);
            }
            for id in &r.uncovered_frs {
                eprintln!("uncovered FR: {id}");
            }
            for id in &r.orphans {
                eprintln!("orphan: {id}");
            }
            if r.is_ok() {
                println!("check passed");
                Ok(ExitCode::SUCCESS)
            } else {
                Ok(ExitCode::FAILURE)
            }
        }
        Commands::Report { project, viz } => {
            let p = Project::open(&project)?;
            match viz {
                Some(path) => {
                    let html = report::graph_html(&p)?;
                    std::fs::write(&path, html)
                        .map_err(|e| meow_core::Error::Io { path: path.clone(), source: e })?;
                    println!("wrote {}", path.display());
                }
                None => print!("{}", report::matrix_markdown(&p)?),
            }
            Ok(ExitCode::SUCCESS)
        }
        Commands::Embed { project } => {
            let p = Project::open(&project)?;
            let cfg = meow_core::config::ProviderConfig::load(&p)?;
            let e = meow_core::provider::build_embedder(&cfg)?;
            let s = meow_core::embed::embed_nodes(&p, e.as_ref())?;
            println!("embedded {}, reused {} (total {})", s.embedded, s.reused, s.total);
            Ok(ExitCode::SUCCESS)
        }
        Commands::Similar { id, project, k } => {
            let p = Project::open(&project)?;
            for (nid, score) in meow_core::similarity::nearest(&p, &id, k)? {
                println!("{nid}\t{score:.4}");
            }
            Ok(ExitCode::SUCCESS)
        }
        Commands::Suggest { project, k } => {
            let p = Project::open(&project)?;
            let cfg = meow_core::config::ProviderConfig::load(&p)?;
            let e = meow_core::provider::build_embedder(&cfg)?;
            let l = meow_core::provider::build_llm(&cfg)?;
            let n = meow_core::suggest::suggest(&p, e.as_ref(), l.as_ref(), k)?;
            println!("wrote {n} suggestions to .meow/suggestions.json");
            Ok(ExitCode::SUCCESS)
        }
        Commands::Promote { ids, project } => {
            let p = Project::open(&project)?;
            let n = meow_core::promote::promote(&p, &ids)?;
            println!("promoted {n}");
            Ok(ExitCode::SUCCESS)
        }
    }
}

fn main() -> ExitCode {
    match run() {
        Ok(code) => code,
        Err(e) => {
            eprintln!("error: {e}");
            ExitCode::FAILURE
        }
    }
}
