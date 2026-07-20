import os
import re
from langchain_groq import ChatGroq
from tools.pdf_reader import read_pdf_tool
from tools.calculator import calculator_tool
from state import AgentState


def analyst_node(state: AgentState) -> AgentState:
    """Reads the uploaded PDF and extracts information relevant to the question.
    If the LLM flags a calculation with CALC[...], the calculator tool runs it."""
    query = state["query"]
    pdf_path = state.get("uploaded_pdf_path")

    if not pdf_path:
        msg = "No document provided — skipping document analysis."
        state["document_content"] = msg
        state["messages"].append({"agent": "Analyst", "output": msg})
        return state

    doc_text = read_pdf_tool(pdf_path)

    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        api_key=os.getenv("GROQ_API_KEY"),
        temperature=0,
    )

    prompt = f"""You are a Document Analyst Agent. Extract information from the document
relevant to the question below. If a numeric calculation is needed, write it as
CALC[expression] and nothing else for that line — do not compute it yourself.

Question: {query}

Document (may be truncated):
{doc_text[:12000]}

Output as bullet points."""

    response = llm.invoke(prompt)
    analysis = response.content

    calc_expressions = re.findall(r"CALC\[(.*?)\]", analysis)
    calc_results = [f"{expr} = {calculator_tool(expr)}" for expr in calc_expressions]

    state["document_content"] = analysis
    state["calculations"] = "\n".join(calc_results) if calc_results else None
    state["messages"].append({"agent": "Analyst", "output": analysis})
    return state