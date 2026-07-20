import os
import tempfile

import streamlit as st
from dotenv import load_dotenv

from graph import build_graph
from state import AgentState

load_dotenv()

st.set_page_config(page_title="Multi-Agent Research Assistant", layout="wide")
st.title("Multi-Agent AI Research Assistant")
st.caption("Researcher -> Analyst -> Writer, orchestrated with LangGraph")

# ---------- Sidebar: keys + inputs ----------
with st.sidebar:
    st.header("Setup")
    groq_key = st.text_input("GROQ_API_KEY", type="password", value=os.getenv("GROQ_API_KEY", ""))
    tavily_key = st.text_input("TAVILY_API_KEY", type="password", value=os.getenv("TAVILY_API_KEY", ""))
    if groq_key:
        os.environ["GROQ_API_KEY"] = groq_key
    if tavily_key:
        os.environ["TAVILY_API_KEY"] = tavily_key

    st.divider()
    task_type = st.selectbox(
        "Task type",
        ["web_research", "document_analysis", "hybrid"],
        help="web_research = search only | document_analysis = PDF only | hybrid = both",
    )

    uploaded_file = st.file_uploader("Upload PDF (optional)", type=["pdf"])
    pdf_path = None
    if uploaded_file is not None:
        tmp_dir = tempfile.mkdtemp()
        pdf_path = os.path.join(tmp_dir, uploaded_file.name)
        with open(pdf_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
        st.success(f"Loaded: {uploaded_file.name}")

query = st.text_area(
    "Research question",
    placeholder="e.g. What are the latest trends in agentic AI, and how do they compare to my uploaded PDF?",
)

# ---------- Session state ----------
if "graph" not in st.session_state:
    st.session_state.graph = build_graph()
if "thread_id" not in st.session_state:
    st.session_state.thread_id = "session-1"
if "awaiting_approval" not in st.session_state:
    st.session_state.awaiting_approval = False

config = {"configurable": {"thread_id": st.session_state.thread_id}}

col1, col2 = st.columns([1, 1])
run_clicked = col1.button("Run Agents", type="primary")
approve_clicked = col2.button("Approve web search", disabled=not st.session_state.awaiting_approval)

# ---------- Run: kicks off the graph, may pause at the researcher node ----------
if run_clicked:
    if not query.strip():
        st.error("Enter a question first.")
    elif not os.getenv("GROQ_API_KEY"):
        st.error("GROQ_API_KEY missing.")
    elif task_type in ("web_research", "hybrid") and not os.getenv("TAVILY_API_KEY"):
        st.error("TAVILY_API_KEY missing (needed for web search).")
    else:
        initial_state: AgentState = {
            "query": query,
            "task_type": task_type,
            "research_results": None,
            "document_content": None,
            "calculations": None,
            "final_summary": None,
            "messages": [],
            "approved": False,
            "uploaded_pdf_path": pdf_path,
        }
        graph = st.session_state.graph
        graph.invoke(initial_state, config=config)

        snapshot = graph.get_state(config)
        if snapshot.next:  # non-empty means the graph is paused, waiting to resume
            st.session_state.awaiting_approval = True
            st.warning("Paused before web search (human-in-the-loop gate). Click 'Approve web search' to continue.")
            st.rerun()
        else:
            # document_analysis path never hits the interrupt, so it finishes in one shot
            result = graph.get_state(config).values
            st.session_state.awaiting_approval = False
            st.subheader("Agent Trace")
            for msg in result.get("messages", []):
                with st.expander(f"{msg['agent']} output"):
                    st.write(msg["output"])
            st.subheader("Final Answer")
            st.write(result.get("final_summary", "No summary generated."))

# ---------- Approve: resumes the paused graph ----------
if approve_clicked:
    graph = st.session_state.graph
    result = graph.invoke(None, config=config)
    st.session_state.awaiting_approval = False

    st.subheader("Agent Trace")
    for msg in result.get("messages", []):
        with st.expander(f"{msg['agent']} output"):
            st.write(msg["output"])

    st.subheader("Final Answer")
    st.write(result.get("final_summary", "No summary generated."))