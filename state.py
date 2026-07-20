from typing import TypedDict, List, Optional, Literal


class AgentState(TypedDict):
    """
    Shared state passed between all agent nodes in the graph.
    Every node reads from this and writes back into it.
    """
    query: str                                      # user's research question
    task_type: Literal["web_research", "document_analysis", "hybrid"]
    research_results: Optional[str]                 # output of Researcher agent
    document_content: Optional[str]                 # output of Analyst agent
    calculations: Optional[str]                      # output of calculator tool
    final_summary: Optional[str]                     # output of Writer agent
    messages: List[dict]                             # trace log: [{"agent": ..., "output": ...}]
    approved: bool                                    # human-in-the-loop approval flag
    uploaded_pdf_path: Optional[str]                  # path to user-uploaded PDF, if any