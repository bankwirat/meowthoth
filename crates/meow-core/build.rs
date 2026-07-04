// lbug's bundled extension-installer references libssl/libcrypto; link them or the
// final link fails with "symbol(s) not found for architecture arm64".
fn main() {
    // Honor an explicit override first (CI/Linux), else locate Homebrew's keg-only openssl.
    if let Ok(dir) = std::env::var("OPENSSL_LIB_DIR") {
        println!("cargo:rustc-link-search=native={dir}");
    } else if let Ok(out) = std::process::Command::new("brew")
        .args(["--prefix", "openssl@3"])
        .output()
    {
        if out.status.success() {
            let prefix = String::from_utf8_lossy(&out.stdout).trim().to_string();
            println!("cargo:rustc-link-search=native={prefix}/lib");
        }
    }
    println!("cargo:rustc-link-lib=ssl");
    println!("cargo:rustc-link-lib=crypto");
}
