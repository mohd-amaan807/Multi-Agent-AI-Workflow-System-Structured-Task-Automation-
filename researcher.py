import os
from langchain_groq import ChatGroq
from tools.web_search import web_search_tool
from state import AgentState


def researcher_node(state: AgentState) -> AgentState:
    """Searches the web via Tavily, then has the LLM extract the facts
    relevant to the user's question, with source URLs kept attached."""
    query = state["query"]
    raw_results = web_search_tool(query)

    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        api_key=os.getenv("GROQ_API_KEY"),
        temperature=0,
    )

    prompt = f"""You are a Research Agent. Extract only the facts relevant to this question.
Question: {query}

Raw search results:
{raw_results}

Output as bullet points. Include the source URL next to each fact."""

    response = llm.invoke(prompt)

    state["research_results"] = response.content
    state["messages"].append({"agent": "Researcher", "output": response.content})
    return state