"""Tests for OpenSpec SDD Adapter."""

import pytest
from pathlib import Path
from molavi_agentic_os.adapters.openspec import OpenSpecAdapter
from molavi_agentic_os.core.agent import AgentDefinition, AgentMetadata


def test_openspec_adapter_initialization(tmp_path):
    adapter = OpenSpecAdapter(root_dir=tmp_path)
    assert adapter.platform_name == "openspec"
    assert adapter.list_changes() == []


def test_openspec_adapter_export_agent():
    meta = AgentMetadata(
        id="test-agent",
        name="Test Agent",
        purpose="SDD Verification",
        role="Architect",
        category="development",
        version="1.0.0",
    )
    agent = AgentDefinition(metadata=meta, system_instructions="Enforce SDD standards.", required_skills=["openspec"])
    adapter = OpenSpecAdapter()
    exported = adapter.export_agent(agent)
    assert "# Agent Spec: Test Agent" in exported
    assert "Enforce SDD standards." in exported
    assert "openspec" in exported


def test_openspec_adapter_on_live_repo():
    repo_root = Path(__file__).resolve().parents[1]
    adapter = OpenSpecAdapter(root_dir=repo_root)

    changes = adapter.list_changes(include_archived=True)
    assert "sdd-openspec-orchestration" in changes

    change = adapter.get_change("sdd-openspec-orchestration")
    assert change["archived"] is True
    assert change["has_proposal"] is True
    assert change["has_design"] is True
    assert change["has_tasks"] is True
    assert len(change["specs"]) >= 1
    assert change["total_tasks"] > 0

    val = adapter.validate_change("sdd-openspec-orchestration")
    assert val["valid"] is True
    assert len(val["errors"]) == 0

    gate = adapter.verify_sdd_gate("sdd-openspec-orchestration", enforce_tasks_done=False)
    assert gate["passed"] is True
