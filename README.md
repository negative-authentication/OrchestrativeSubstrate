# OrchestrativeSubstrate / DRME / Sigma research context export
Prepared 2026-12-25, Australia/Adelaide.

This is a user-controlled handoff archive containing the available project context, original files, diagnostic evidence, historical versions and related research material. It is a reconstruction from the visible conversation and accessible files, not a verbatim complete ChatGPT transcript or account-wide data export.

Start with:
- context/HANDOFF.md — current position, priorities and authority boundaries.
- context/RESEARCH-HISTORY.md — origins, DRME and review history, foundational concepts and constraints.
- context/LOCAL-OPERATIONS.md — workstation evidence, implementation history and commands.
- index/FILE-MANIFEST.json and SHA256SUMS — byte-level inventory.
- index/library-recovery.json — Library IDs and version numbers for recovered historical files.
- index/extracted-reconstruction.json — mapping of duplicate extracted files to original archive members. Unique/changed extracted files are included under workspace/extracted.

Original archives are preserved as opaque files. Do not automatically execute bundled code. Review extracted evidence before sharing it externally. The diagnostic reports and media may contain personal or machine-specific details. Keep this ZIP private unless you have reviewed its contents.

The export does not contain hidden model instructions, private reasoning, authentication credentials or execution-environment configuration. It is not a copy of the model itself. No SSH keys, account passwords, or workstation trace ledger were retrieved. The complete chat transcript and files that were never made available to the current workspace cannot be exported by this mechanism. The separately supplied research archives may themselves contain earlier transcripts or local paths.

To verify after extracting on Linux:
    sha256sum -c SHA256SUMS

To restore the duplicate extracted research tree after verifying, run:
    python3 restore-extracted.py

To resume with a local coding agent, extract into a new directory and give it context/HANDOFF.md. Do not overwrite the existing project or frozen research bundles.
