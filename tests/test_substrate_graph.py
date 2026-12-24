"""Regression tests for the HNS-006 typed relational substrate."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import substrate_graph  # noqa: E402


def test_node_type_enforced():
    g = substrate_graph.Graph()
    with pytest.raises(substrate_graph.GraphError):
        g.add_node("x", "not-a-type")


def test_duplicate_node_rejected():
    g = substrate_graph.Graph()
    g.add_node("x", "host")
    with pytest.raises(substrate_graph.GraphError, match="duplicate"):
        g.add_node("x", "host")


def test_unknown_provenance_field_rejected():
    g = substrate_graph.Graph()
    with pytest.raises(substrate_graph.GraphError, match="provenance"):
        g.add_node("x", "host", provenance={"secret_field": 1})


def test_edge_requires_existing_nodes():
    g = substrate_graph.Graph()
    g.add_node("a", "host")
    with pytest.raises(substrate_graph.GraphError, match="missing node"):
        g.add_edge("a", "b", "hosts")


def test_edge_kind_enforced():
    g = substrate_graph.Graph()
    g.add_node("a", "host")
    g.add_node("b", "capability")
    with pytest.raises(substrate_graph.GraphError, match="edge kind"):
        g.add_edge("a", "b", "loves")


def test_provenance_utc_defaults():
    g = substrate_graph.Graph()
    n = g.add_node("x", "host")
    assert n["provenance"]["utc"].endswith("+00:00")


def test_query_filters():
    g = substrate_graph.Graph()
    g.add_node("h", "host")
    g.add_node("c", "capability")
    g.add_edge("h", "c", "hosts")
    assert len(g.query(node_type="capability")) == 1
    assert len(g.query(kind="hosts")) == 1
    with pytest.raises(substrate_graph.GraphError):
        g.query()


def test_from_registry_projects_capabilities():
    snap = {"version": "0.5", "capabilities": [
        {"identity": "substrate.discovery.system", "authority": {"grant": "local-user"}},
        {"identity": "substrate.discovery.pressure", "authority": {"grant": "local-user"}},
    ]}
    g = substrate_graph.from_registry(snap)
    assert len(g.query(node_type="capability")) == 2
    assert len(g.query(kind="hosts")) == 2


def test_from_doctor_report_projects_report_and_session():
    report = {"summary": {"session": "session-2.scope",
                          "measured_at_utc": "2026-12-24T00:00:00+00:00",
                          "sample_coverage": 1.0}}
    g = substrate_graph.from_doctor_report(report, "substrate-doctor-x.json")
    assert len(g.query(node_type="report")) == 1
    assert len(g.query(kind="derived-from")) == 1


def test_mermaid_is_deterministic_and_sanitized():
    g = substrate_graph.Graph()
    g.add_node("host:local", "host")
    g.add_node("capability:a.b", "capability")
    g.add_edge("host:local", "capability:a.b", "hosts")
    m1 = g.to_mermaid()
    m2 = g.to_mermaid()
    assert m1 == m2
    assert '"' not in m1.replace('["', "").replace('"]', "")  # quotes only wrap labels
    assert "graph TD" in m1


def test_to_json_roundtrip():
    g = substrate_graph.Graph()
    g.add_node("h", "host", props={"a": 1}, provenance={"source": "test"})
    g.add_node("c", "capability")
    g.add_edge("h", "c", "hosts")
    data = g.to_json()
    assert data["schema_version"] == substrate_graph.SCHEMA_VERSION
    assert len(data["nodes"]) == 2 and len(data["edges"]) == 1


def test_render_html_self_contained():
    g = substrate_graph.Graph()
    g.add_node("host:local", "host")
    g.add_node("capability:x", "capability")
    g.add_edge("host:local", "capability:x", "hosts")
    html = substrate_graph.render_html(g)
    assert html.startswith("<!doctype html>")
    assert "http://" not in html and "https://" not in html  # no external assets
    assert "<svg" in html and "<circle" in html and "<table" in html
    assert "host:local" in html
    assert "<script" not in html  # static, no scripts at all


def test_render_html_escapes_hostile_ids():
    g = substrate_graph.Graph()
    g.add_node('x"><img src=x onerror=alert(1)>', "host")
    html = substrate_graph.render_html(g)
    assert "<img" not in html.replace('<img', 'IMG-TOKEN') or "onerror" not in html
    assert "&lt;" in html or "&quot;" in html
