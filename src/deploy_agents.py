import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
from orchestrator import get_orchestrator_instructions

# 1. Initialize the Client
# Either use an endpoint URL (preferred) or a connection string if one
# is available.  The current SDK does not provide ``from_connection_string``
# so we construct the client directly.
endpoint = os.environ.get("AI_FOUNDRY_ENDPOINT")
credential = DefaultAzureCredential()
if endpoint:
    client = AIProjectClient(endpoint=endpoint, credential=credential)
else:
    conn_str = os.environ.get("PROJECT_CONNECTION_STRING")
    if not conn_str:
        raise ValueError("Must set AI_FOUNDRY_ENDPOINT or PROJECT_CONNECTION_STRING")
    # note: there isn't a helper constructor for connection strings in the
    # current SDK, we fall back to manual parsing or raise an error.
    raise NotImplementedError("Connection string support not implemented; set AI_FOUNDRY_ENDPOINT instead")

# 2. Create the Orchestrator Agent in the Cloud
# This registers the agent in the Foundry Portal
agent = client.agents.create_agent(
    model="gpt-4o-mini",  # Deployment name in your Foundry portal
    name="EcoSmartSquad-Orchestrator",
    instructions=get_orchestrator_instructions()
)

print(f"✅ Created Agent: {agent.name}")
print(f"🆔 Agent ID: {agent.id}")

# 3. Save this ID to your .env file
# You will need it to start 'Threads' (conversations) later