import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.teams.meeting_briefing import MeetingBriefingAgent

@pytest.mark.asyncio
async def test_meeting_briefing_metadata_contract():
    agent = MeetingBriefingAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "teams.meeting_briefing"
    assert info["domain"] == "teams"
    assert set(info["supported_intents"]) == set(['prepare', 'summarize', 'extract_actions'])
    assert info["read_sources"] == ['calendar.read', 'teams.read', 'sharepoint.read']

@pytest.mark.asyncio
async def test_meeting_briefing_rejects_unknown_intent():
    agent = MeetingBriefingAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_meeting_briefing_rejects_write_mode():
    agent = MeetingBriefingAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="prepare",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
