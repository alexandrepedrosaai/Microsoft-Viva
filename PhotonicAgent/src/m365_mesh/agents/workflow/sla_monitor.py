from m365_mesh.agents.base import BaseAgent
from m365_mesh.core.contracts import RiskLevel, ActionMode

class SlaMonitorAgent(BaseAgent):
    agent_id = "workflow.sla_monitor"
    domain = "workflow"
    capability = "sla_monitor"
    read_sources = ('workflow.read',)
    supported_intents = ('monitor', 'report', 'recommend')
    risk_level = RiskLevel.MEDIUM
    default_mode = ActionMode.READ
    summary_template = "Track service-level signals and highlight approaching deadlines."

    def assess(self, request):
        base = super().assess(request)
        base.update({
            "description": "Track service-level signals and highlight approaching deadlines.",
            "source_requirements": list(self.read_sources),
            "human_review_required": self.risk_level in {
                RiskLevel.HIGH, RiskLevel.CRITICAL
            },
            "safe_default": "read_only",
        })
        return base

    def validate(self, request):
        errors = super().validate(request)
        for key in ("scope", "time_range"):
            value = request.parameters.get(key)
            if value is not None and not isinstance(value, (str, int, float, dict, list)):
                errors.append(f"Invalid parameter type for {key}.")
        if request.requested_mode == ActionMode.WRITE:
            errors.append("This agent does not execute write operations; submit a proposal for review.")
        return errors

    def propose(self, request):
        proposals = super().propose(request)
        for proposal in proposals:
            proposal.risk = self.risk_level
            proposal.rationale = (
                "Track service-level signals and highlight approaching deadlines. "
                "The proposal is advisory and requires an authorized owner to validate "
                "the evidence, scope, impact and rollback plan."
            )
            proposal.parameters.update({
                "required_scopes": list(self.read_sources),
                "approval_owner_required": True,
                "rollback_plan_required": self.risk_level in {
                    RiskLevel.HIGH, RiskLevel.CRITICAL
                },
            })
        return proposals

    def explain_capability(self):
        return {
            "agent_id": self.agent_id,
            "domain": self.domain,
            "capability": self.capability,
            "description": "Track service-level signals and highlight approaching deadlines.",
            "supported_intents": list(self.supported_intents),
            "read_sources": list(self.read_sources),
            "risk": self.risk_level.value,
        }
