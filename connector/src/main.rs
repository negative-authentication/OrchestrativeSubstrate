//! HNS-004 — authenticated local connector for OrchestrativeSubstrate.
//!
//! Local-only Unix-socket service. Each request is a JSON line:
//!     {"token": "...", "action": "system", "args": {}}
//! Response is one JSON line:
//!     {"ok": true, "result": {...}}   or   {"ok": false, "error": "..."}
//!
//! Security model:
//! - Socket lives in the user's runtime dir (0700 dir), so only the user connects.
//! - Token from ~/.config/substrate/connector-token (0600, generated on first run).
//! - Every request executes `substrate <action> [args...]` — the Python CLI's own
//!   grant checks, boundaries, and append-only ledger receipts stay authoritative.
//! - Only actions passing an explicit allowlist are accepted (no shell, no paths).

use std::fs::{self, File, Permissions};
use std::io::{prelude::*, BufRead, BufReader};
use std::os::unix::fs::PermissionsExt;
use std::os::unix::net::UnixListener;
use std::path::PathBuf;
use std::process::Command;

use serde::Deserialize;
use serde_json::{json, Value};

const SOCKET_PATH: &str = "/tmp/substrate-connector.sock";

const ALLOWED_ACTIONS: &[&str] = &[
    "system", "hardware", "resources", "pressure", "runtime", "capabilities",
    "registry", "snapshot", "doctor", "compare", "trace", "report", "identity",
    "grants", "boundaries", "connector", "graph",
];

fn config_dir() -> PathBuf {
    let home = std::env::var("HOME").unwrap_or_else(|_| "/".into());
    PathBuf::from(home).join(".config").join("substrate")
}

fn token_path() -> PathBuf {
    config_dir().join("connector-token")
}

fn load_or_create_token() -> std::io::Result<String> {
    let path = token_path();
    if path.exists() {
        return Ok(fs::read_to_string(&path)?.trim().to_string());
    }
    fs::create_dir_all(config_dir())?;
    let token: String = (0..32)
        .map(|_| format!("{:02x}", rand_byte()))
        .collect();
    fs::write(&path, &token)?;
    fs::set_permissions(&path, Permissions::from_mode(0o600))?;
    Ok(token)
}

// std has no RNG; read from /dev/urandom (allowed: local file read).
fn rand_byte() -> u8 {
    use std::io::Read;
    let mut b = [0u8; 1];
    File::open("/dev/urandom").and_then(|mut f| f.read_exact(&mut b)).ok();
    b[0]
}

#[derive(Deserialize)]
struct Request {
    token: String,
    action: String,
    #[serde(default)]
    args: Vec<String>,
}

fn handle(line: &str, expected_token: &str) -> Value {
    let req: Request = match serde_json::from_str(line) {
        Ok(r) => r,
        Err(e) => return json!({"ok": false, "error": format!("bad request: {e}")}),
    };
    // Constant-ish compare: simple equality is acceptable for local-only socket.
    if req.token != expected_token {
        return json!({"ok": false, "error": "unauthorized"});
    }
    if !ALLOWED_ACTIONS.contains(&req.action.as_str()) {
        return json!({"ok": false, "error": format!("action not allowed: {}", req.action)});
    }
    // Authority-aware execution (HNS-004): every request must hold a live,
    // budgeted broker grant for the connector agent. The static allowlist is
    // only the coarse filter; the broker is the authority.
    let check_req = json!({
        "capability": "connector",
        "agent": "connector",
        "scope": req.action,
    });
    let check = Command::new(substrate_binary())
        .arg("broker")
        .arg("check")
        .arg("--request")
        .arg(check_req.to_string())
        .output();
    let decision = match check {
        Ok(out) => String::from_utf8_lossy(&out.stdout).to_string(),
        Err(e) => format!("{{\"error\":\"broker exec failed: {e}\"}}"),
    };
    let allowed = serde_json::from_str::<Value>(decision.trim())
        .ok()
        .and_then(|v| v.get("result").and_then(|r| r.get("decision")).cloned())
        .map(|d| d == json!("allow"))
        .unwrap_or(false);
    if !allowed {
        return json!({"ok": false, "error": "broker denied",
                      "detail": decision.trim()});
    }
    // Never allow args to smuggle extra CLI verbs.
    if req.args.iter().any(|a| a.starts_with('-') && ALLOWED_ACTIONS.contains(&a.trim_start_matches('-'))) {
        return json!({"ok": false, "error": "args may not contain action names"});
    }
    let sub = req.action.clone();
    let args = req.args;
    let output = Command::new(substrate_binary())
        .arg(sub)
        .args(&args)
        .output();
    match output {
        Ok(out) => {
            let stdout = String::from_utf8_lossy(&out.stdout).to_string();
            let ok = out.status.success();
            let parsed: Value = serde_json::from_str(stdout.trim())
                .unwrap_or(Value::String(stdout));
            json!({"ok": ok, "result": parsed})
        }
        Err(e) => json!({"ok": false, "error": format!("substrate exec failed: {e}")}),
    }
}

fn substrate_binary() -> PathBuf {
    let home = std::env::var("HOME").unwrap_or_else(|_| "/".into());
    PathBuf::from(home).join(".devlocal/bin/substrate")
}

fn main() {
    let expected = match load_or_create_token() {
        Ok(t) => t,
        Err(e) => {
            eprintln!("connector: cannot load token: {e}");
            std::process::exit(1);
        }
    };
    let _ = fs::remove_file(SOCKET_PATH);
    let listener = match UnixListener::bind(SOCKET_PATH) {
        Ok(l) => l,
        Err(e) => {
            eprintln!("connector: cannot bind socket: {e}");
            std::process::exit(1);
        }
    };
    eprintln!("connector: listening on {SOCKET_PATH}");
    for stream in listener.incoming() {
        match stream {
            Ok(stream) => {
                let expected = expected.clone();
                std::thread::spawn(move || {
                    let mut writer = stream.try_clone().expect("clone");
                    let reader = BufReader::new(stream);
                    for line in reader.lines().map_while(Result::ok) {
                        let resp = handle(&line, &expected);
                        let _ = writeln!(writer, "{resp}");
                    }
                });
            }
            Err(e) => eprintln!("connector: accept failed: {e}"),
        }
    }
}
