from __future__ import annotations
from m365_mesh.core.contracts import (
    AgentRequest, AgentResult, ActionProposal, ActionMode, RiskLevel, TaskStatus, Evidence
)

class BaseAgent:
    agent_id = "base"
    domain = "general"
    capability = "general_assistance"
    read_sources: tuple[str, ...] = ()
    supported_intents: tuple[str, ...] = ("assess",)
    risk_level = RiskLevel.LOW
    default_mode = ActionMode.READ
    summary_template = "Completed a governed assessment for {domain}."

    def validate(self, request: AgentRequest) -> list[str]:
        errors = []
        if not request.actor_id.strip():
            errors.append("actor_id is required")
        if request.intent not in self.supported_intents:
            errors.append(f"Unsupported intent '{request.intent}'.")
        return errors

    def collect_evidence(self, request: AgentRequest) -> list[Evidence]:
        return [Evidence(source=source, summary=f"Evidence source configured: {source}",
                         confidence=0.55) for source in self.read_sources]

    def assess(self, request: AgentRequest) -> dict:
        return {
            "domain": self.domain,
            "capability": self.capability,
            "intent": request.intent,
            "parameters_received": sorted(request.parameters.keys()),
            "assessment": "simulation_or_adapter_required",
        }

    def propose(self, request: AgentRequest) -> list[ActionProposal]:
        if request.requested_mode == ActionMode.READ:
            return []
        return [ActionProposal(
            name=f"{self.agent_id}.review",
            description=f"Review proposed {self.capability} workflow.",
            mode=ActionMode.PROPOSE,
            risk=self.risk_level,
            requires_approval=True,
            parameters={"domain": self.domain, "intent": request.intent},
            rationale="The agent creates a reviewable proposal; it does not execute tenant changes."
        )]

    async def run(self, request: AgentRequest) -> AgentResult:
        errors = self.validate(request)
        if errors:
            return AgentResult(request_id=request.request_id, agent_id=self.agent_id,
                status=TaskStatus.REJECTED, summary="Request validation failed.",
                warnings=errors)
        evidence = self.collect_evidence(request)
        proposals = self.propose(request)
        return AgentResult(request_id=request.request_id, agent_id=self.agent_id,
            status=TaskStatus.COMPLETED, summary=self.summary_template.format(domain=self.domain),
            proposals=proposals, evidence=evidence, data=self.assess(request))
