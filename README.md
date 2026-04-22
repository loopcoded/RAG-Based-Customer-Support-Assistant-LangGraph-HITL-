# 🤖 RAG-Based Customer Support Assistant (LangGraph + HITL)

A **Retrieval-Augmented Generation (RAG)** system designed to simulate a real-world **Customer Support Assistant** using:

* 📄 PDF Knowledge Base
* 🔎 Semantic Retrieval (Embeddings + ChromaDB)
* 🧠 LLM-based Response Generation (Pluggable / Simulated)
* 🔁 Graph-based Workflow using LangGraph
* 🎯 Conditional Routing (Answer / Clarify / Escalate)
* 👨‍💼 Human-in-the-Loop (HITL) fallback

---

# 🚀 Project Overview

This system processes a knowledge base document and answers user queries by retrieving relevant context and generating grounded responses.

Unlike traditional chatbots, this system:

* Uses **retrieval-based reasoning**
* Applies **decision logic**
* Supports **human escalation**

---

# 🧠 Key Features

✔ Retrieval-Augmented Generation (RAG)
✔ PDF ingestion and processing
✔ Embedding-based semantic search
✔ Graph-based workflow orchestration (LangGraph)
✔ Confidence-based routing
✔ Human-in-the-Loop (HITL) escalation
✔ Modular and extensible architecture

---

# 🏗️ System Architecture

## 🔹 High-Level Flow

```text
PDF → Loader → Chunking → Embedding → ChromaDB
                                  ↑
User → LangGraph Workflow → Retrieval → LLM → Decision → Output
                                      ↓
                                  HITL (if needed)
```

---

# 🔄 Workflow (LangGraph)

```text
Start
 ↓
Processing Node
 ↓
Decision Node
 ├── Answer → Output
 ├── Clarification → Output
 └── HITL → Human → Output
 ↓
End
```

---

# 📁 Project Structure

```bash
langchain-rag/
│
├── data/
│   └── sample.pdf              # Input document
│
├── create_database.py          # PDF → chunks → embeddings → ChromaDB
├── graph_workflow.py           # LangGraph workflow (core logic)
├── state.py                    # Graph state definition
├── hitl.py                     # HITL escalation logic
├── app.py                      # Entry point (CLI interface)
│
├── chroma/                     # Vector database (auto-created)
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation

## 1. Clone Repository

```bash
git clone <your-repo-link>
cd langchain-rag
```

---

## 2. Create Virtual Environment

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
```

---

## 3. Install Dependencies

```bash
pip install --no-cache-dir -r requirements.txt
```

---

# 📄 Setup Data

Place your PDF inside:

```bash
data/sample.pdf
```

---

# 🧪 Usage

## Step 1: Create Vector Database

```bash
python create_database.py
```

---

## Step 2: Run Application

```bash
python app.py "What is this document about?"
```

---

# 🎯 Output Behavior

| Scenario          | Output                |
| ----------------- | --------------------- |
| High confidence   | Direct answer         |
| Medium confidence | Clarification request |
| Low confidence    | HITL escalation       |

---

# 🧠 Decision Logic

```text
Confidence > 0.7 → Answer  
0.4–0.7 → Clarify  
< 0.4 → Escalate (HITL)
```

---

# 👨‍💼 Human-in-the-Loop (HITL)

When the system cannot confidently answer:

```text
[HITL] Your query has been escalated to a human agent.
```

---

# ⚙️ Tech Stack

* Python
* LangChain
* LangGraph
* ChromaDB
* HuggingFace Embeddings
* Local / Simulated LLM

---

# 📈 Scalability Considerations

* Extend to multi-document retrieval
* Replace simulated LLM with production models
* Deploy using FastAPI / Streamlit
* Add caching and async processing

---

# 🔮 Future Enhancements

* Multi-user support
* Feedback learning loop
* Conversation memory
* Real-time HITL dashboard
* Cloud deployment

---

# 💼 Conclusion

This project demonstrates a **workflow-driven RAG architecture** with integrated **decision-making and human fallback**, making it suitable for scalable customer support automation systems.

---

# 📌 Notes

* Works with local embeddings (no API required)
* LLM is modular and can be replaced easily
* Designed for clarity, extensibility, and real-world use

---

# ⭐ Acknowledgment

This project is part of a **RAG Internship Assignment**, focusing on system design, workflow orchestration, and applied AI engineering.
