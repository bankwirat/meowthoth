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
