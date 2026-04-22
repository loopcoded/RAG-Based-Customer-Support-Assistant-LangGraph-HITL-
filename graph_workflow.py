from urllib import response
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langgraph.graph import StateGraph, END
from state import GraphState
from hitl import escalate_to_human

CHROMA_PATH = "chroma"

# Initialize components
embedding_function = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
db = Chroma(persist_directory=CHROMA_PATH, embedding_function=embedding_function)
import requests

def call_ollama(prompt):
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "phi",
            "prompt": prompt,
            "stream": False
        }
    )
    return response.json()["response"]


# 🔹 Node 1: Retrieve + Generate
def process_node(state: GraphState):
    query = state["query"]

    results = db.similarity_search_with_relevance_scores(query, k=3)

    if len(results) == 0:
        return {"context": [], "confidence": 0.0}

    context = [doc.page_content for doc, _ in results]
    confidence = results[0][1]
    prompt = f"""
    Answer based only on this context:

    {context}

    Question: {query}
    """

    response_text = call_ollama(prompt)

    return {
        "context": context,
        "response": response_text,
        "confidence": confidence,
    }


# 🔹 Node 2: Decision
def decision_node(state: GraphState):
    confidence = state["confidence"]

    if confidence > 0.7:
        decision = "answer"
    elif confidence > 0.4:
        decision = "clarify"
    else:
        decision = "escalate"
    print(f"Confidence: {confidence:.2f} -> Decision: {decision}")
    return {"decision": decision}


# 🔹 Node 3: Output
def output_node(state: GraphState):
    decision = state["decision"]

    if decision == "answer":
        return {"response": state["response"]}

    elif decision == "clarify":
        return {"response": "Can you please clarify your question?"}

    else:
        return {"response": escalate_to_human(state["query"])}


# 🔹 Build Graph
def build_graph():
    graph = StateGraph(GraphState)

    graph.add_node("process", process_node)
    graph.add_node("decision_node", decision_node)   
    graph.add_node("output", output_node)

    graph.set_entry_point("process")

    graph.add_edge("process", "decision_node")
    graph.add_edge("decision_node", "output")
    graph.add_edge("output", END)

    return graph.compile()