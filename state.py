from typing import TypedDict, List

class GraphState(TypedDict):
    query: str
    context: List[str]
    response: str
    confidence: float
    decision: str