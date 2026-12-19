import streamlit as st
from src.agent import RecallIQAgent
from src.config import settings

st.set_page_config(page_title="RecallIQ | Support Intelligence", page_icon="🧠", layout="wide")

st.markdown("""
<style>
.block-container {padding-top: 1.4rem; max-width: 1320px;}
[data-testid="stSidebar"] {background: #101827;}
.hero {padding: 1.4rem 1.6rem; border-radius: 16px; background: linear-gradient(120deg,#101d35,#173c5d); color: white; margin-bottom: 1rem;}
.hero h1 {font-size: 2.2rem; margin: 0;}
.hero p {color:#c8d7e8; margin:.35rem 0 0 0;}
.metric {padding: 1rem; border:1px solid #26364a; border-radius:12px; background:#111c2c;}
.small {color:#8fa4bd;font-size:.85rem;}
</style>
""", unsafe_allow_html=True)

if "agent" not in st.session_state:
    st.session_state.agent = RecallIQAgent()
if "messages" not in st.session_state:
    st.session_state.messages = []
if "customer_id" not in st.session_state:
    st.session_state.customer_id = "CUST-1042"

agent = st.session_state.agent

with st.sidebar:
    st.markdown("## 🧠 RecallIQ")
    st.caption("Persistent customer support intelligence")
    customer_id = st.text_input("Customer ID", st.session_state.customer_id)
    st.session_state.customer_id = customer_id.strip() or "CUST-1042"
    st.divider()
    st.markdown("### Demo controls")
    if st.button("Load sample customer history", use_container_width=True):
        result = agent.seed_demo(st.session_state.customer_id)
        st.success(result)
    if st.button("Clear visible chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    st.divider()
    st.markdown("### System status")
    st.write("Hindsight:", "🟢 Connected" if agent.hindsight_available else "🟠 Local fallback")
    st.write("LLM:", "🟢 Groq configured" if settings.groq_api_key else "🟠 Demo responses")
    st.caption("Local fallback is for evaluation without credentials. Configure .env to demonstrate live Hindsight.")

st.markdown("""
<div class="hero">
  <h1>RecallIQ</h1>
  <p>Every conversation remembered. Every solution smarter.</p>
  <p class="small">AI customer support that remembers context, learns from outcomes and reduces repeated explanations.</p>
</div>
""", unsafe_allow_html=True)

c1,c2,c3 = st.columns(3)
with c1:
    st.metric("Customer workspace", st.session_state.customer_id)
with c2:
    st.metric("Conversation turns", len(st.session_state.messages))
with c3:
    st.metric("Memory engine", "Hindsight" if agent.hindsight_available else "Local demo")

tab_chat, tab_memory, tab_about = st.tabs(["💬 Support workspace", "🧠 Customer memory", "ℹ️ How it works"])

with tab_chat:
    st.markdown("### Customer conversation")
    st.caption("Try: “My refund is still pending” or return after loading the sample history.")
    for item in st.session_state.messages:
        with st.chat_message(item["role"]):
            st.markdown(item["content"])
            if item.get("meta"):
                st.caption(item["meta"])

    prompt = st.chat_input("Describe the customer's issue…")
    if prompt:
        st.session_state.messages.append({"role":"user","content":prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        with st.chat_message("assistant"):
            with st.spinner("Recalling customer history and preparing a response…"):
                result = agent.respond(st.session_state.customer_id, prompt)
            st.markdown(result["answer"])
            st.caption(result["meta"])
        st.session_state.messages.append({"role":"assistant","content":result["answer"],"meta":result["meta"]})

    st.divider()
    left,right = st.columns(2)
    with left:
        if st.button("Mark last issue RESOLVED", disabled=not st.session_state.messages, use_container_width=True):
            last_user = next((m["content"] for m in reversed(st.session_state.messages) if m["role"]=="user"), None)
            if last_user:
                note = agent.record_outcome(st.session_state.customer_id, last_user, "Resolved by support team")
                st.success(note)
    with right:
        if st.button("Generate customer briefing", use_container_width=True):
            with st.spinner("Reflecting over customer memory…"):
                st.session_state.briefing = agent.brief(st.session_state.customer_id)
            st.rerun()
    if st.session_state.get("briefing"):
        st.markdown("#### Customer briefing")
        st.info(st.session_state.briefing)

with tab_memory:
    st.markdown("### What RecallIQ remembers")
    memories = agent.get_memories(st.session_state.customer_id)
    if not memories:
        st.info("No customer memories yet. Load the sample history or start a conversation.")
    else:
        for i, memory in enumerate(memories, 1):
            with st.container(border=True):
                st.markdown(f"**Memory {i}**")
                st.write(memory)
    st.caption("Memories are scoped to the customer ID. Live Hindsight mode stores and retrieves them through the Hindsight memory bank.")

with tab_about:
    st.markdown("""
### The memory loop
1. **Recall** – retrieve relevant customer history before answering.
2. **Respond** – generate a context-aware support response.
3. **Retain** – store the new interaction so future conversations can use it.
4. **Reflect** – generate a concise briefing from accumulated customer history.

### Why memory changes the experience
A stateless chatbot asks the customer to repeat the same details. RecallIQ retrieves previous issues, attempted fixes and outcomes, then uses that context to make the next response more relevant.

### Privacy and safety
This prototype uses synthetic demo records. Do not enter real payment credentials, passwords, OTPs or sensitive personal data. Human review is required before refunds, account changes or other consequential actions.
""")
