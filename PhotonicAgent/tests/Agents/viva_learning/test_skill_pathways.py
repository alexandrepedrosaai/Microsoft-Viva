import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.viva_learning.skill_pathways import SkillPathwaysAgent

@pytest.mark.asyncio
async def test_skill_pathways_metadata_contract():
    agent = SkillPathwaysAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "viva_learning.skill_pathways"
    assert info["domain"] == "viva_learning"
    assert set(info["supported_intents"]) == set(['recommend', 'plan', 'assess'])
    assert info["read_sources"] == ['learning.catalog.read', 'skills.read']

@pytest.mark.asyncio
async def test_skill_pathways_rejects_unknown_intent():
    agent = SkillPathwaysAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_skill_pathways_rejects_write_mode():
    agent = SkillPathwaysAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="recommend",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
