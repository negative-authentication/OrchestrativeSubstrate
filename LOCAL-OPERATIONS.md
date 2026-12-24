# Local operation history and evidence

Date range 2026-12-24 to 2026-12-25, Australia/Adelaide. User snippets retain UTC or local time as originally supplied.

## Host and access

Observed ThinkStation: CachyOS, x86_64, kernel 7.3.9-1-cachyos-bore, Intel Xeon E5-1650 v4 (6 cores, 12 logical), NVIDIA Quadro P4000 (8192 MiB), about 62.69 GiB RAM. Python 3.14.10 and Git, cargo/rustc, Docker/Podman, NVIDIA tools detected. Executable presence does not establish service availability. Local user grave, UID 1000. Fish shell with Conda base active. Root Btrfs on NVMe, NTFS mechanical drives, zram swap. Host name grave-thinkstation. Tailscale address 100.101.216.113; node ai 100.79.75.12; MagicDNS systemd-resolved/NetworkManager warning. User ran:
    ssh -o BatchMode=yes -o ConnectTimeout=5 grave@localhost 'hostname; whoami'
Output: known-hosts warning, grave-thinkstation, grave. User also confirmed tailscale ping ai returned pong in 300ms. This establishes local SSH authentication and reachability from that workstation; does not establish authentication to ai. Cloud session performed TCP connection attempts to port 22 on both addresses, both failed with Errno 101 Network is unreachable. Native desktop control unavailable. No remote SSH login, no credential exchange, no firewall changes.

## File and operation history

1. drme-trace.py installs /var/log/drme-trace/events.jsonl using exclusive create, root-owned directory, normal-user 0600 file with Linux append-only flag chattr +a. User installed Python and e2fsprogs (already present), ran install, received Protected log ready. Reinstall returned Errno 17 File exists as intended. lsattr returned -----a----------------. System and resources actions produced matched start/complete records in actual ledger. Local mocked tests checked dispatch and unprotected rejection. Actual ledger content on PC is not in this archive beyond the user-provided excerpts.
2. substrate.py 0.2 adds system/resources/hardware/pressure/runtime/capabilities/snapshot, logs to existing ledger. User ran capabilities and snapshot despite earlier copy error. Seven operation controls and three invalid request controls tested in temp storage. Initial snapshot load ~21.53,42.90,49.53; later ~5.15,12.25,30.69. Available memory ~18.69 GiB, ~40–41 GiB logical swap occupancy, 215 GiB free root. Pressure psi I/O some at 95%+, full ~68%; CPU some ~1.2%, memory some 0.02%, so bottleneck investigation begun.
3. User diagnostic snippets in workspace/attachments. vmstat 52 blocked across consecutive samples; ps D query initially none; thread scan later 0–1. iostat live NVMe ~1.9–10.2% util while iowait ~58–62%. ZRAM 39.2 GiB logical, 11.5 GiB physical, zero backing-device operations; not evidence of disk swap saturation. Delay accounting disabled; zero per-task iodelay not strong evidence. sched_ext disabled. Session-2.scope high io.pressure, app.slice/user service and system.slice mostly low. Kernel journal query returned no entries in supplied sample, not proof of no errors.
4. User requested all commands folded into CLI. substrate-doctor.py 0.3 adds bounded repeated before/after counter and ps snapshots, cgroup I/O pressure and session selection, optional vmstat/iostat/pidstat/lsblk/swapon/zramctl/nvidia-smi/journalctl, report write with owner-private mode under ~/.local/state/substrate-doctor, start/complete trace summary. Tests used mock protection and simulated cgroup. Actual host produced four JSON reports, preserved verbatim.
5. User tried ten proposed commands on local substrate.py with ModuleNotFoundError: registry (line 25). The local file differed from the cloud 0.2 file. Potential isolated Python module-path issue or absent module; no conclusion without inspecting local source. Standalone substrate-04.py 0.4 generated as a separate file. Includes doctor [--deep/--samples], inspect sessions/storage/threads/pressure/accounting, compare latest, trace read, report export, original basic commands. Tests started isolated Python, exercised ten paths against the uploads and shortened live test; mock protection after actual unprotected refusal. Actual workstation install of this file did not complete because browser download path missing; user got successful pasteable report comparison using Python -I -c. No pip registry installation required. Do not overwrite local project or assume this is newest canonical build.
6. User supplied substrate-bin-0.3.zip during this export. Original retained under workspace/attachments. ZIP integrity test passed. Contains bin/substrate launcher calling /home/grave/.devlocal/lib/substrate/substrate.py via runpy, and standalone-ish lib/substrate/substrate.py version 0.3 advertising registry, identity, grants, boundaries, connector stub among other local operations. No execution or security review of this new build performed.

## Diagnostic comparison

| Report | Samples | Global blocked range | Visible D range | Session some avg10 at end | Session full avg10 at end |
|---|---:|---:|---:|---:|---:|
| kxab5b9q | 10 | 50–51 | 0–1 | 96.78 | 76.56 |
| _ezbj8s2 | 10 | 50–51 | 0–1 | 96.45 | 75.27 |
| 04v1kxtz | 10 | 49–51 | 0–2 | 96.46 | 69.34 |
| ngg5g0__ | 30 | 50–52 | 0–3 | 95.92 | 85.37 |

60 samples. 46 visible D observations total, 34 mount.ntfs-3g (mnt-drive.mount), 2 noctalia, 2 aria2c and 8 other. The sda drive had no reported non-idle rows in the first two iostat captures, average 92.17% and 82.70% utilization across observed rows in latter two. iostat -z suppresses idle rows; row averages are conditional. NVMe averages over emitted rows 15.15%,3.86%,7.94%,7.27%. Persistent session pressure predates visible sda activity. The snapshots were not strictly simultaneous; cannot directly identify a kernel accounting defect or causality. Possible overlapping real disk/FUSE waits and separate persistent session pressure/accounting discrepancy. Need process identity and cgroup membership changes over time, validity and coverage of observation channels, actual per-cgroup delta evidence. No intervention was authorized or performed. Avoid killing processes, clearing caches, turning off swap, unmounting drives or changing scheduler parameters based on these data alone.

Doctor tool limitations: three pidstat timeouts; all journal rc1 with no entries; task_delayacct disabled; partial wait channels; captured direct session membership only; no all-namespace proof, no causal binding between sampled counters and visible threads. Read raw reports before conclusions. New user build may add capabilities but must be reviewed.

## Paths and safe continuation

Existing project ~/Projects/OrchestrativeSubstrate, branch autoresearch/session-20261213 with uncommitted changes shown in prompt. Candidate installation paths ~/.devlocal/bin/substrate and ~/.devlocal/lib/substrate, ~/.config/substrate, ~/.local/state/substrate, ~/.local/state/substrate-doctor, /var/log/drme-trace. Directory names are proposals unless verified. Use mkdir -p to create directories only as needed, not as shell commands themselves.

If the user chooses a local coding agent, inspect command -v codex and codex --version locally, and use the handoff. Keep SSH private to tailnet/local environment unless user explicitly authorizes an appropriate different exposure. The user's requested outcome is an inspectable capability-scoped connection, not a public unauthenticated shell. Local agent can share only authorized file and operation results through a supported connector. Never send private keys/passwords/tokens.

Relevant kernel references previously consulted:
- https://docs.kernel.org/accounting/psi.html
- https://docs.kernel.org/accounting/delay-accounting.html
- https://docs.kernel.org/admin-guide/blockdev/zram.html
- https://man7.org/linux/man-pages/man1/chattr.1.html
- https://man7.org/linux/man-pages/man1/ps.1.html
- https://man7.org/linux/man-pages/man1/iostat.1.html
- https://man7.org/linux/man-pages/man8/vmstat.8.html
- https://man7.org/linux/man-pages/man5/proc_stat.5.html
