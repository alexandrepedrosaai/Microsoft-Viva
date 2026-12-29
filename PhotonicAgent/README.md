[README.md](https://github.com/user-attachments/files/36952387/README.md)
# M365 Enterprise Agent Mesh

A modular, English-language reference implementation for Microsoft 365 enterprise agents.
It combines Microsoft Graph integration, Intune endpoint-management workflows, Microsoft Viva
employee-experience workflows, and a governed multi-agent orchestration layer.

> **Positioning and naming:** "GPT for Intune" is treated here as the requested project label
> for a custom agent pack. It is not represented as an official Microsoft product name.
> Microsoft's documented capability is **Copilot in Intune / Security Copilot in Intune**.
> This repository provides integration patterns and custom agent examples; it does not
> reproduce Microsoft's proprietary Copilot implementation.

## Included domains

- Microsoft 365 core: identity-aware Graph access, Teams, SharePoint, Outlook, Planner and search.
- Intune: device inventory, compliance review, policy analysis, troubleshooting, vulnerability
  triage and change proposals. Destructive or tenant-changing actions are gated.
- Viva: Connections content, Engage communities, Learning discovery, Insights governance,
  employee communications and experience analytics.
- Agent Mesh: registry, routing, policy evaluation, audit events, approval gates, tool contracts,
  telemetry and multi-agent task plans.

## Important implementation boundaries

1. Microsoft Graph calls are made only through configured, permission-scoped adapters.
2. Intune write operations are disabled by default. The default workflow creates a proposal.
3. Viva Insights can involve sensitive employee and organizational data. The included code
   enforces aggregation-oriented defaults and explicit authorization boundaries.
4. Viva Engage Graph APIs have documented native-mode constraints. Confirm current API support
   and permissions before enabling a connector.
5. Viva product APIs are not uniform. Some capabilities use Graph; others require product-specific
   APIs, exports, connectors or tenant configuration. Unsupported operations return explicit
   `NotImplemented`/capability errors rather than pretending to be live endpoints.
6. No tenant credentials, tokens, private employee data or Microsoft internal source code are
   included. This is an independently authored scaffold.

## Quick start

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
pytest
uvicorn m365_mesh.api.main:app --reload
```

The API starts in **simulation mode** unless `MESH_MODE=live` is explicitly configured.
Live mode requires a Microsoft Entra application, admin-consented least-privilege permissions,
and an approved deployment environment.

## Project layout

- `src/m365_mesh/core/` shared contracts, policy, orchestration and audit.
- `src/m365_mesh/integrations/` Microsoft Graph, Intune and Viva adapters.
- `src/m365_mesh/agents/` domain agents, each with its own policy and task planner.
- `src/m365_mesh/api/` FastAPI endpoints.
- `tests/` unit and contract tests.
- `infra/` deployment examples and identity/permission guidance.
- `docs/` architecture, security, operations and product/API boundaries.

## Research references

- Microsoft 365 Agents SDK: https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/m365-agents-sdk
- Custom engine agents: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/overview-custom-engine-agent
- Bring agents into Microsoft 365 Copilot: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/bring-agents-to-copilot
- Microsoft Graph overview: https://learn.microsoft.com/en-us/graph/overview
- Copilot in Intune: https://learn.microsoft.com/en-us/intune/copilot
- Intune Copilot overview: https://learn.microsoft.com/en-us/mem/intune/copilot/copilot-intune-overview
- Viva service description: https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-viva-service-description
- Viva Engage Graph API overview: https://learn.microsoft.com/en-us/graph/api/resources/engagement-api-overview
- Viva security: https://learn.microsoft.com/en-us/viva/viva-security

## Code volume

The ZIP includes a generated source inventory and a line-count report. The count distinguishes
Python source lines from documentation and configuration. Generated agent modules contain
domain-specific rules, typed plans, validation and tests; they are not placeholder line padding.
