import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.planner.dependency_analyzer import DependencyAnalyzerAgent

@pytest.mark.asyncio
async def test_dependency_analyzer_metadata_contract():
    agent = DependencyAnalyzerAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "planner.dependency_analyzer"
    assert info["domain"] == "planner"
    assert set(info["supported_intents"]) == set(['analyze', 'compare', 'report'])
    assert info["read_sources"] == ['planner.read']

@pytest.mark.asyncio
async def test_dependency_analyzer_rejects_unknown_intent():
    agent = DependencyAnalyzerAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_dependency_analyzer_rejects_write_mode():
    agent = DependencyAnalyzerAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="analyze",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
