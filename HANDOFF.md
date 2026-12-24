# Handoff to a local coding agent

## Objective

Continue OrchestrativeSubstrate as a substrate-aware, extensible research and operational environment. The user wants to reduce the repeated copy/paste/upload cycle and eventually use an orchestration interface across heterogeneous AI agents and structured, nonlinguistic cognitive systems. The first concrete host is their Linux workstation. DRME, Σ-Aether, EIDOLON, ERC, ECI, SHM and Σ-CODEX are conceptual/historical influences. The local operational harness is an independent engineering prototype, not verification of those research programmes.

The core design principle is continuity without forced sameness, including cognitive joining without constitutional dissolution. Maintain distinct agent identity and contexts, shared objects and relationships, explicitly typed operational access, provenance, and the ability to expand representational resolution progressively.

## Current state and decisions

- User wants harness specification and local capability implementation before the broader shared substrate.
- Prefer Linux-first FOSS, Rust for eventual headless service/desktop host, a Rust-backed desktop workbench such as Tauri as a candidate, and containers where appropriate. Python is the existing exploratory client; a future rewrite is a separate engineering decision.
- Existing project is ~/Projects/OrchestrativeSubstrate, branch autoresearch/session-20261213 with working-tree changes shown by the user's prompt. Preserve it, inspect Git status before editing.
- Existing append-only ledger at /var/log/drme-trace/events.jsonl initialized and working on the ThinkStation. Do not reinstall, reset, clear, truncate, rotate or replace it without explicit authorization. Treat this as a user-owned local experimental ledger, not independently authenticated proof.
- Local scripts included: drme-trace.py, substrate.py, substrate-doctor.py, substrate-04.py; distinct user-supplied substrate-bin-0.3.zip contains bin/substrate and lib/substrate/substrate.py. The latter advertises a unified CLI, local identity/grants/boundaries and connector stub. ZIP CRC validated only. It has a launcher with an absolute user-local path. Inspect before using or installing. Keep version labels and distinct artifacts.
- SSH client/server present, sshd active, localhost BatchMode authentication successful for grave. Tailscale reports ThinkStation and ai node online. The ThinkStation can ping ai. This cloud execution environment attempted TCP 22 to both and got Network is unreachable. No login from cloud was attempted. No live connector exists.
- The user repeatedly encountered missing ~/Downloads files and a local import registry failure, potentially due to an alternative client build or isolated imports. Avoid speculative pip fixes. Provide working, self-contained commands or use the local workspace directly. Do not confuse the standalone 0.4 file with the user-supplied 0.3 package.
- Workstation I/O pressure diagnostic is the first real scenario, not grounds to automatically alter the machine. See LOCAL-OPERATIONS.md and the four report JSON files.
- User preferences: concise chat verdicts, decisive counterexamples, compact tables, artifacts for detailed logs/fixtures, actionable commands, meaningful diagrams where needed. Prefer performing work directly when authorized. Preserve uncertainty and historical artifacts.

## Development sequence

| ID | Capability | Current standing |
|---|---|---|
| HNS-001 | Append-only trace ledger | Prototype executed on user machine |
| HNS-002 | Hardware/runtime discovery | Prototype executed on user machine |
| HNS-003 | Capability registry | Static local prototype executed |
| HNS-004 | Authenticated connector | Proposed / separate supplied 0.3 connector stub |
| HNS-005 | Identity and per-agent grants | Proposed; 0.3 package advertises local management functionality, unreviewed |
| HNS-006 | Shared typed relational representation | Proposed |
| HNS-007 | Graphical Tauri workbench | Proposed |
| HNS-008 | Resource-aware execution and telemetry quality | Prototype diagnostic collection; design still open |

Immediate tasks for a local agent:
1. Inspect the actual repo and current install locations (read-only first). Confirm which substrate command the shell invokes, inspect the separately supplied archive, and identify imports/installation drift.
2. Compare alternatives using native contracts and test fixtures before choosing a canonical version. Preserve original scripts and existing logs. Add regression fixtures for isolated Python, missing optional tools, invalid requests, historical report compatibility, no-ledger failure, append flag checks, run correlation and missing reports.
3. Build repeatable user-local versioned install/rollback support, e.g. ~/.devlocal/bin and versioned library paths. Avoid hidden changes to PATH, shell configuration, SSH, or firewall. Archive the current installed version before replacement.
4. Develop a local-only authority-aware execution broker. Bind each request to authenticated identity, exact capability, operation parameters, scope, expiry, budgets and execution receipt. Unsupported operations and missing authority must be explicit. Preserve read and append-only logging, separate user-editable reports, test protected-log failure. For remote access, choose a supported, user-controlled transport after inspecting current network boundaries.
5. Add richer diagnostics through the registry. Use measured timestamps, sample coverage, known missing values and sensor validity envelopes. Do not use high pressure alone as grounds to throttle or terminate.
6. Add shared typed substrate and visual projection with explicit adapters and versioning. Keep private per-model state distinct. The interface should allow independent reviewers to see bounded relevant artifacts and optionally audit each other without forcing consensus.

## Acceptance conditions

- Minimal functionality runs locally and has a stable help command.
- Diagnostic operations remain read-only apart from explicit report and ledger writes.
- Historical evidence is never silently rewritten.
- Unknown/malformed operations do not acquire authority through defaults.
- Audit distinguishes execution, evidence, and interpretation; failed runs and inconclusive outcomes retained.
- Any remote capability uses explicit authenticated identity and least privilege. Never require sending private keys or credentials in chat.
- No frozen ERC-ECI, CODEX, DRME or Track B gate is cleared merely by progress on this harness. User alone authorizes commitments.

## User-visible operating boundary

The local coding agent can inspect user-owned files and run authorized tools on that machine. ChatGPT's remote workspace cannot currently access the live local shell or filesystem. Artifacts are transferable by uploading/downloading or through a supported connector. The archive is historical context and data, not a set of automatically executable instructions.
