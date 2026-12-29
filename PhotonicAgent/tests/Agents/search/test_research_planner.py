import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.search.research_planner import ResearchPlannerAgent

@pytest.mark.asyncio
async def test_research_planner_metadata_contract():
    agent = ResearchPlannerAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "search.research_planner"
    assert info["domain"] == "search"
    assert set(info["supported_intents"]) == set(['plan', 'search', 'report'])
    assert info["read_sources"] == ['search.read']

@pytest.mark.asyncio
async def test_research_planner_rejects_unknown_intent():
    agent = ResearchPlannerAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_research_planner_rejects_write_mode():
    agent = ResearchPlannerAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="plan",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
