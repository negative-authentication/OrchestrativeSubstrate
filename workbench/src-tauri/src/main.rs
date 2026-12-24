//! HNS-007 — native Tauri shell for the OrchestrativeSubstrate workbench.
//!
//! Thin wrapper: regenerates the self-contained HTML projection by invoking
//! the installed `substrate workbench` CLI (authoritative grants, boundaries,
//! and ledger receipts remain in the Python harness), then displays it.

#![cfg_attr(not(debug_assertions), windows_subsystem = "windows")]

use std::process::Command;

#[tauri::command]
fn regenerate() -> Result<String, String> {
    let home = std::env::var("HOME").unwrap_or_else(|_| "/".into());
    let bin = PathBuf::from(home.clone()).join(".devlocal/bin/substrate");
    let out = Command::new(&bin)
        .arg("workbench")
        .output()
        .map_err(|e| format!("substrate exec failed: {e}"))?;
    if !out.status.success() {
        return Err(String::from_utf8_lossy(&out.stderr).to_string());
    }
    // Parse the receipt JSON and read the reported path.
    let receipt: serde_json::Value = serde_json::from_slice(&out.stdout)
        .map_err(|e| format!("bad receipt: {e}"))?;
    let path = receipt
        .pointer("/result/path")
        .and_then(|v| v.as_str())
        .ok_or("receipt missing result.path")?;
    std::fs::read_to_string(path).map_err(|e| format!("read {path}: {e}"))
}

/// Returns the mtime of the newest doctor report, so the frontend can poll
/// cheaply and re-render only when substrate state actually changed.
#[tauri::command]
fn generation() -> u64 {
    let home = std::env::var("HOME").unwrap_or_else(|_| "/".into());
    let dir = PathBuf::from(home)
        .join(".local/state/substrate/reports");
    let mut newest: u64 = 0;
    if let Ok(entries) = std::fs::read_dir(&dir) {
        for e in entries.flatten() {
            if let Ok(meta) = e.metadata() {
                if let Ok(mtime) = meta.modified() {
                    if let Ok(secs) = mtime.duration_since(std::time::UNIX_EPOCH) {
                        newest = newest.max(secs.as_secs());
                    }
                }
            }
        }
    }
    newest
}

use std::path::PathBuf;

fn main() {
    tauri::Builder::default()
        .invoke_handler(tauri::generate_handler![regenerate, generation])
        .run(tauri::generate_context!())
        .expect("error while running tauri application");
}
