import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.workflow.automation_designer import AutomationDesignerAgent

@pytest.mark.asyncio
async def test_automation_designer_metadata_contract():
    agent = AutomationDesignerAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "workflow.automation_designer"
    assert info["domain"] == "workflow"
    assert set(info["supported_intents"]) == set(['design', 'validate', 'plan'])
    assert info["read_sources"] == ['workflow.read']

@pytest.mark.asyncio
async def test_automation_designer_rejects_unknown_intent():
    agent = AutomationDesignerAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_automation_designer_rejects_write_mode():
    agent = AutomationDesignerAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="design",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
