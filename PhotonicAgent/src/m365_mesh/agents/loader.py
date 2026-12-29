import importlib
from m365_mesh.core.registry import AgentRegistry
from .catalog import AGENT_CATALOG

def build_registry() -> AgentRegistry:
    registry = AgentRegistry()
    for item in AGENT_CATALOG:
        module = importlib.import_module(f"m365_mesh.agents.{item['module']}")
        agent_class = getattr(module, item["class_name"])
        registry.register(agent_class())
    return registry

def describe_agents() -> list[dict]:
    return [dict(item) for item in AGENT_CATALOG]
