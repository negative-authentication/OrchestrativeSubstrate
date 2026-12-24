# Repository Guidelines

## Project Overview

OrchestrativeSubstrate is a cross-conversation orchestration substrate for multi-agent research: capturing, indexing, investigating, cross-reviewing, and synthesizing findings across six AI conversation threads (4 Gemini branches + 2 ChatGPT threads) and the EIDOLON research space. The orchestration node (`orchestration/`) is the canonical record; `workbench/` is a Tauri v2 desktop app for browsing it.

## Key Directories

- `orchestration/` — context map, glossary, investigations (I1–I5), harvested responses, artifacts (spec amendments, counterexamples), messages, logs
- `workbench/` — Tauri v2 desktop workbench (Rust + HTML)
- `connector/` — Rust connector utilities
- `docs/` — design notes and captured transcripts
- `graft/`, `tests/` — grafting utilities and tests

## Agent skills

### Issue tracker

Issues live in GitHub Issues for this repo (`negative-authentication/OrchestrativeSubstrate`), via the `gh` CLI. See `docs/agents/issue-tracker.md`.

### Triage labels

Default five-role vocabulary (`needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`). See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: `GLOSSARY.md` at the repo root (created lazily) plus `docs/adr/`. See `docs/agents/domain.md`.
