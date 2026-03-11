import os
import sys
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv

# NEW NAMESPACE for 2026 Agentic Tools
# search tool classes live under the agents package, not projects
from azure.ai.agents.models import (
    AzureAISearchTool, 
    AzureAISearchQueryType
)

import orchestrator as prompts

load_dotenv()

# The newer SDK no longer offers a from_connection_string helper for AIProjectClient.
# Construct it with the service endpoint and a credential instead.  Accept
# either a PROJECT_ENDPOINT variable or fall back to parsing a connection
# string for backward compatibility.
endpoint = os.environ.get("PROJECT_ENDPOINT")
if not endpoint:
    conn_str = os.environ.get("PROJECT_CONNECTION_STRING")
    if conn_str:
        # connection string is of form "endpoint=https://...;key=..." etc.
        parts = dict(p.split("=", 1) for p in conn_str.split(";") if "=" in p)
        endpoint = parts.get("endpoint") or parts.get("Endpoint")
print(f"DEBUG: resolved endpoint = {endpoint!r}", file=sys.stderr)

if not endpoint:
    raise ValueError("Please set PROJECT_ENDPOINT or provide "
                     "PROJECT_CONNECTION_STRING with an endpoint")
if not endpoint.lower().startswith("https://"):
    raise ValueError(f"Endpoint must start with https://, got {endpoint!r}")

project_client = AIProjectClient(
    endpoint=endpoint,
    credential=DefaultAzureCredential()
)

# Initialize Search Tool
search_connection = project_client.connections.get(name=os.environ["AI_SEARCH_CONN_NAME"])
search_tool = AzureAISearchTool(
    index_connection_id=search_connection.id,
    index_name="eco-squad-index",
    query_type=AzureAISearchQueryType.VECTOR_SIMPLE_HYBRID
)

def delete_existing_agents(names_to_delete):
    """Deletes agents if their names match our squad list."""
    print("🧹 Cleaning up old agents...")
    existing_agents = project_client.agents.list_agents()
    for agent in existing_agents:
        if agent.name in names_to_delete:
            print(f"   Deleting old agent: {agent.name} ({agent.id})")
            project_client.agents.delete_agent(agent.id)

def register_squad():
    model = os.environ.get("MODEL_DEPLOYMENT_NAME", "gpt-4.1")

    # 1. Cleanup first
    target_names = ["Tech-Scout", "Pantry-Pro","Style-Guide", "Home-Hero", "Play-Architect", "Eco-Reviewer", "EcoSmart-Orchestrator"]
    delete_existing_agents(target_names)

    print("🛸 Registering specialists...")

    # Define common toolset
    agent_tools = {"tools": search_tool.definitions, "tool_resources": search_tool.resources}

    # Create Specialists
    tech = project_client.agents.create_agent(model=model, name="Tech-Scout", instructions=prompts.TECH_SCOUT_PROMPT, **agent_tools)
    pantry = project_client.agents.create_agent(model=model, name="Pantry-Pro", instructions=prompts.PANTRY_PRO_PROMPT, **agent_tools)
    style = project_client.agents.create_agent(model=model, name="Style-Guide", instructions=prompts.STYLE_GUIDE_PROMPT, **agent_tools)
    home = project_client.agents.create_agent(model=model, name="Home-Hero", instructions=prompts.HOME_HERO_PROMPT, **agent_tools)
    play = project_client.agents.create_agent(model=model, name="Play-Architect", instructions=prompts.PLAY_ARCHITECT_PROMPT, **agent_tools)
    reviewer = project_client.agents.create_agent(model=model, name="Eco-Reviewer", instructions=prompts.ECO_REVIEWER_PROMPT, **agent_tools)

    # Register Orchestrator with dynamic IDs
    manager_instructions = prompts.MASTER_ORCHESTRATOR_PROMPT.format(
        tech_id=tech.id,
        pantry_id=pantry.id,
        style_id=style.id,
        home_id=home.id,
        play_id=play.id,
        reviewer_id=reviewer.id
    )

    orchestrator = project_client.agents.create_agent(
        model=model,
        name="EcoSmart-Orchestrator",
        instructions=manager_instructions
    )

    print(f"✅ Master Orchestrator Registered!")
    print(f"MANAGER_ID='{orchestrator.id}'")

if __name__ == "__main__":
    register_squad()