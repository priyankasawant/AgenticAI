import streamlit as st
import os
import sys
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv

# 1. Setup & Authentication
load_dotenv()
st.set_page_config(page_title="EcoSmart Squad", page_icon="🌱")
st.title("🌱 EcoSmart Sustainability Squad")

# Initialize Azure Client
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

# 2. Session State Management
if "thread_id" not in st.session_state:
    # Create a persistent thread for this user session
    thread = project_client.agents.threads.create()
    st.session_state.thread_id = thread.id

if "messages" not in st.session_state:
    st.session_state.messages = []

if "awaiting_approval" not in st.session_state:
    st.session_state.awaiting_approval = False
if "current_draft" not in st.session_state:
    st.session_state.current_draft = ""

# 3. Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 4. Chat Input & Agent Execution
# Disable input if we are waiting for a human to approve a draft
if not st.session_state.awaiting_approval:
    if prompt := st.chat_input("Ask about a product's sustainability..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        project_client.agents.messages.create(
            thread_id=st.session_state.thread_id,
            role="user",
            content=prompt
        )

        with st.chat_message("assistant"):
            with st.status("Squad is analyzing...", expanded=True) as status:
                st.write("🔍 Identifying category & calling Specialists...")
                run = project_client.agents.runs.create_and_process(
                    thread_id=st.session_state.thread_id,
                    agent_id=os.environ["MANAGER_ID"]
                )
                st.write("⚖️ Finalizing Greenwash Audit...")
                status.update(label="Draft Generated!", state="complete")

            # Fetch the latest message (The Draft)
            messages_list = list(project_client.agents.messages.list(thread_id=st.session_state.thread_id))
            st.session_state.current_draft = messages_list[0].content[0].text.value
            st.session_state.awaiting_approval = True
            st.rerun()

# 5. --- NEW: The Human-in-the-Loop Approval Interface ---
if st.session_state.awaiting_approval:
    with st.chat_message("assistant"):
        st.warning("🛡️ **Review Required: EcoSmart Draft Report**")
        
        # UI Polish: If a swap was found, highlight it!
        if "ECO-SWAP" in st.session_state.current_draft.upper():
            st.info("💡 **Proactive Alternative Detected!**")
        
        st.markdown(st.session_state.current_draft)
        
        st.write("---")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("✅ Approve & Publish", use_container_width=True, type="primary"):
    # CLEANUP: Remove the "DRAFT" header before saving
               final_version = st.session_state.current_draft.replace("### 🛡️ DRAFT REPORT (Awaiting Human Approval)", "### ✅ VERIFIED SUSTAINABILITY REPORT")
    
               st.session_state.messages.append({"role": "assistant", "content": final_version})
               st.session_state.awaiting_approval = False
               st.session_state.current_draft = ""
               st.rerun()
        with col2:
            if st.button("🗑️ Reject / Try Again", use_container_width=True):
                # Reset state without saving to history
                st.session_state.awaiting_approval = False
                st.session_state.current_draft = ""
                st.rerun()