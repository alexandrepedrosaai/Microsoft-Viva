import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.search.answer_grounding import AnswerGroundingAgent

@pytest.mark.asyncio
async def test_answer_grounding_metadata_contract():
    agent = AnswerGroundingAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "search.answer_grounding"
    assert info["domain"] == "search"
    assert set(info["supported_intents"]) == set(['answer', 'verify', 'summarize'])
    assert info["read_sources"] == ['search.read', 'sites.read']

@pytest.mark.asyncio
async def test_answer_grounding_rejects_unknown_intent():
    agent = AnswerGroundingAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_answer_grounding_rejects_write_mode():
    agent = AnswerGroundingAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="answer",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
