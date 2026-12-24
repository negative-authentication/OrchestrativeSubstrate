"""Regression fixtures for substrate.py (handoff task 2).

Run: python3 -m pytest tests/ -v
Subprocess cases run the real CLI with HOME redirected to a temp dir, so the
user's live ~/.config/substrate and ~/.local/state/substrate are untouched.
Ledger receipts append to the real user-owned /var/log/drme-trace/events.jsonl
(append-only, permitted); nothing is ever reset or truncated.
"""
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent
SRC = REPO / "substrate.py"
sys.path.insert(0, str(REPO))
import substrate  # noqa: E402


# ---------------------------------------------------------------------------
# Unit tests: ledger protection and append semantics
# ---------------------------------------------------------------------------

def test_protected_refuses_plain_file(tmp_path):
    """A tmp file (no append flag, wrong owner/type/mode) must be refused."""
    p = tmp_path / "plain.jsonl"
    p.write_text("")
    fd = os.open(p, os.O_RDONLY)
    try:
        with pytest.raises(ValueError):
            substrate.protected(fd, os.getuid())
    finally:
        os.close(fd)


def test_append_record_shape(tmp_path, monkeypatch):
    p = tmp_path / "ledger.jsonl"
    fd = os.open(p, os.O_RDWR | os.O_CREAT, 0o600)
    try:
        monkeypatch.setattr(substrate, "protected", lambda fd, uid: None)
        rec = substrate.append(fd, {"request_id": "abc", "action": "system", "phase": "start"})
        assert rec["request_id"] == "abc"
        assert rec["utc"].endswith("+00:00")
    finally:
        os.close(fd)
    line = json.loads(p.read_text().splitlines()[0])
    assert line["phase"] == "start"


def test_append_one_json_per_line(tmp_path, monkeypatch):
    p = tmp_path / "ledger.jsonl"
    fd = os.open(p, os.O_RDWR | os.O_CREAT, 0o600)
    try:
        monkeypatch.setattr(substrate, "protected", lambda fd, uid: None)
        substrate.append(fd, {"request_id": "r1", "action": "a", "phase": "start"})
        substrate.append(fd, {"request_id": "r2", "action": "a", "phase": "start"})
    finally:
        os.close(fd)
    lines = p.read_text().splitlines()
    assert len(lines) == 2 and all(json.loads(x) for x in lines)


# ---------------------------------------------------------------------------
# Unit tests: authority and boundaries
# ---------------------------------------------------------------------------

def test_check_grant_uses_default_when_no_config(tmp_path, monkeypatch):
    monkeypatch.setattr(substrate, "CONFIG_DIR", tmp_path / "cfg")
    assert substrate.check_grant("system") is True


def test_check_grant_denies_missing_capability(tmp_path, monkeypatch):
    cfg = tmp_path / "cfg"
    cfg.mkdir()
    (cfg / "authority.json").write_text(json.dumps({"version": "1", "grants": {"other": ["local-user"]}}))
    monkeypatch.setattr(substrate, "CONFIG_DIR", cfg)
    assert substrate.check_grant("system") is False


def test_check_grant_accepts_agent(tmp_path, monkeypatch):
    cfg = tmp_path / "cfg"
    cfg.mkdir()
    (cfg / "authority.json").write_text(json.dumps(
        {"version": "1", "grants": {"system": ["agent-x"]}}))
    monkeypatch.setattr(substrate, "CONFIG_DIR", cfg)
    assert substrate.check_grant("system", agent="agent-x") is True
    assert substrate.check_grant("system", agent="agent-y") is False


def test_check_boundary(tmp_path, monkeypatch):
    cfg = tmp_path / "cfg"
    cfg.mkdir()
    (cfg / "boundaries.json").write_text(json.dumps({"version": "1", "read": ["/proc", str(tmp_path)], "write": []}))
    monkeypatch.setattr(substrate, "CONFIG_DIR", cfg)
    assert substrate.check_boundary("/proc/cpuinfo", "read") is True
    assert substrate.check_boundary(str(tmp_path / "x"), "read") is True
    assert substrate.check_boundary("/etc/shadow", "read") is False


# ---------------------------------------------------------------------------
# Unit tests: capability registry validation
# ---------------------------------------------------------------------------

def test_validate_capability_rejects_non_dict():
    with pytest.raises(substrate.CapabilityError):
        substrate.validate_capability("not-a-dict")


def test_validate_capability_requires_identity_and_authority():
    with pytest.raises(substrate.CapabilityError):
        substrate.validate_capability({"identity": "op"})
    ok = substrate.validate_capability({"identity": "op", "authority": {"mode": "read"}})
    assert ok["identity"] == "op"


# ---------------------------------------------------------------------------
# Subprocess integration: CLI behavior
# ---------------------------------------------------------------------------

def run_cli(args, home, expect=0):
    env = dict(os.environ, HOME=str(home))
    p = subprocess.run([sys.executable, "-I", str(SRC)] + args,
                       capture_output=True, text=True, env=env, timeout=60)
    assert p.returncode == expect, f"exit={p.returncode} stderr={p.stderr}"
    return p


def test_invalid_operation_is_rejected(tmp_path):
    p = subprocess.run([sys.executable, "-I", str(SRC), "bogus-op"],
                       capture_output=True, text=True, env=dict(os.environ, HOME=str(tmp_path)))
    assert p.returncode == 2
    assert "invalid choice" in p.stderr


def test_grant_denial_is_explicit(tmp_path):
    cfg = tmp_path / ".config" / "substrate"
    cfg.mkdir(parents=True)
    (cfg / "authority.json").write_text(json.dumps({"version": "1", "grants": {"other": ["local-user"]}}))
    env = dict(os.environ, HOME=str(tmp_path))
    p = subprocess.run([sys.executable, "-I", str(SRC), "system"],
                       capture_output=True, text=True, env=env)
    assert p.returncode == 1
    out = json.loads(p.stdout)
    assert out["error"] == "grant denied" and out["capability"] == "system"
    assert "agent" in out


def test_missing_reports_compare(tmp_path):
    out = json.loads(run_cli(["compare", "latest"], tmp_path).stdout)
    assert out["result"]["error"] == "need at least 2 reports"


def test_one_report_compare(tmp_path):
    rd = tmp_path / ".local" / "state" / "substrate" / "reports"
    rd.mkdir(parents=True)
    (rd / "substrate-doctor-hist.json").write_text(json.dumps({"summary": {"io": {"some": {"avg60": 42.0}}}}))
    out = json.loads(run_cli(["compare", "latest"], tmp_path).stdout)
    assert out["result"]["error"] == "need at least 2 reports"


def test_historical_report_compatibility(tmp_path):
    """Two reports with only a legacy summary compare without touching live data."""
    rd = tmp_path / ".local" / "state" / "substrate" / "reports"
    rd.mkdir(parents=True)
    (rd / "substrate-doctor-a.json").write_text(json.dumps({"summary": {"io": {"some": {"avg60": 40.0}}}}))
    (rd / "substrate-doctor-b.json").write_text(json.dumps({"summary": {"io": {"some": {"avg60": 60.0}}}}))
    out = json.loads(run_cli(["compare", "latest"], tmp_path).stdout)["result"]
    assert out["previous_summary"]["io"]["some"]["avg60"] == 40.0
    assert out["latest_summary"]["io"]["some"]["avg60"] == 60.0


def test_identity_is_stable_per_home(tmp_path):
    a = json.loads(run_cli(["identity"], tmp_path).stdout)["result"]["identity"]
    b = json.loads(run_cli(["identity"], tmp_path).stdout)["result"]["identity"]
    assert a == b
    assert a.startswith("agent-")


def test_isolated_python_flag_in_shebang():
    first = SRC.read_text().splitlines()[0]
    assert first.startswith("#!") and "-I" in first, "shebang must run isolated python"


def test_discovery_ops_are_read_only_per_capabilities(tmp_path):
    caps = json.loads(run_cli(["capabilities"], tmp_path).stdout)["result"]["operations"]
    assert all(op.get("read_only") is True for op in caps)


def test_trace_read_returns_entries(tmp_path):
    out = json.loads(run_cli(["trace", "read"], tmp_path).stdout)["result"]["entries"]
    assert isinstance(out, list) and len(out) >= 2
    # Correlation: some completed op's start/complete share one request_id.
    # (trace read's own start legitimately has no complete inside its snapshot.)
    by_req = {}
    for e in out:
        by_req.setdefault(e.get("request_id"), []).append(e["phase"])
    assert any({"start", "complete"} <= set(phases) for phases in by_req.values())


def test_snapshot_keys(tmp_path):
    out = json.loads(run_cli(["snapshot"], tmp_path).stdout)["result"]
    assert set(out) == {"version", "system", "hardware", "resources", "pressure", "runtime"}
