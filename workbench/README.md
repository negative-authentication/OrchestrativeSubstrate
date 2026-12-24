# OrchestrativeSubstrate Workbench

Tauri v2 desktop application for browsing and editing the orchestration substrate: captured conversations, investigations, context maps, and review cycles.

## Layout

- `src-tauri/` — Rust backend (Tauri v2). Entry: `src/main.rs`. Config: `tauri.conf.json`.
- `dist/` — static frontend shell (`index.html`).

## Development

Prerequisites: [Rust](https://rustup.rs), the Tauri v2 CLI, and the [platform prerequisites](https://v2.tauri.app/start/prerequisites/) (webkit2gtk on Linux).

```bash
# inside workbench/src-tauri
cargo install tauri-cli --version '^2'   # once
cargo tauri dev                          # dev window with hot reload
cargo tauri build                        # production bundle
```

Plain cargo also works for a headless check:

```bash
cargo check
```

## Data

The workbench reads the repo's `orchestration/` tree in place: `context/`, `investigations/`, `inbox/`, `artifacts/`, `messages/`, `responses/`. No database; the filesystem is the store.
