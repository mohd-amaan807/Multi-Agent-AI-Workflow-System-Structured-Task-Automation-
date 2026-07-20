import os
from langchain_groq import ChatGroq
from state import AgentState


def writer_node(state: AgentState) -> AgentState:
    """Synthesizes research + document + calculation outputs into one final answer."""
    query = state["query"]
    research = state.get("research_results") or "(none)"
    document = state.get("document_content") or "(none)"
    calculations = state.get("calculations") or "(none)"

    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        api_key=os.getenv("GROQ_API_KEY"),
        temperature=0.3,
    )

    prompt = f"""You are the Writer Agent. Combine all inputs below into one clear,
well-structured final answer to the question. Cite sources where available.
Do not invent facts that are not in the inputs.

Question: {query}

Web Research Findings:
{research}

Document Analysis:
{document}

Calculations:
{calculations}

Write the final summary now."""

    response = llm.invoke(prompt)

    state["final_summary"] = response.content
    state["messages"].append({"agent": "Writer", "output": response.content})
    return state