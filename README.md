# RAG-Based Customer Support Assistant

A production-style **Retrieval-Augmented Generation (RAG)** customer support system built using **LangChain**, **LangGraph**, **ChromaDB**, **Groq LLM**, and **HuggingFace Embeddings**.

The assistant retrieves relevant information from support documents and generates grounded responses instead of relying only on LLM memory.
It also includes a simple **Human-in-the-Loop (HITL)** escalation workflow for sensitive or unsupported queries.

---

# Features

- PDF-based knowledge ingestion
- Semantic search using vector embeddings
- ChromaDB vector storage
- Context-aware AI responses
- LangGraph workflow orchestration
- Human escalation flow
- Groq-powered fast inference
- Fully local vector database
- Hallucination reduction using retrieval grounding

---

# System Architecture

```mermaid
graph TB

    subgraph "Document Ingestion Pipeline"
        A[PDF Documents]
        B[PDF Loader]
        C[Text Chunking]
        D[Embedding Model]
        E[(ChromaDB)]

        A --> B
        B --> C
        C --> D
        D --> E
    end

    subgraph "Query Processing Pipeline"
        F[User Query]
        G[Retriever]
        H[LangGraph Workflow]
        I[Groq LLM]
        J{Escalation Check}
        K[AI Response]
        L[Human Agent]

        F --> G
        G --> E
        G --> H
        H --> I
        I --> J

        J -->|Normal Query| K
        J -->|Sensitive Query| L
    end
```

---

# LangGraph Workflow

```mermaid
stateDiagram-v2

    [*] --> retrieve
    retrieve --> generate

    generate --> escalate : escalation needed
    generate --> answer : safe response

    escalate --> [*]
    answer --> [*]
```

---

# Tech Stack

| Component       | Technology         |
| --------------- | ------------------ |
| LLM             | Groq               |
| Orchestration   | LangGraph          |
| Framework       | LangChain          |
| Vector Database | ChromaDB           |
| Embeddings      | HuggingFace MiniLM |
| PDF Processing  | PyPDF              |
| Language        | Python             |

---

# Project Structure

```text
rag_support_bot/
│
├── app/
│   ├── services/
│   │   ├── pdf_loader.py
│   │   ├── chunker.py
│   │   ├── embeddings.py
│   │   ├── vector_store.py
│   │   ├── retriever.py
│   │   ├── llm.py
│   │   └── escalation.py
│   │
│   ├── prompts/
│   │   └── support_prompt.py
│   │
│   ├── graph.py
│   └── ingest.py
│
├── data/
│   └── docs/
│
├── main.py
├── requirements.txt
└── .env
```

---

# How the System Works

## 1. PDF Ingestion

The system loads PDF support documents and extracts text.

```text
PDF → Extract Text
```

---

## 2. Chunking

Large text is split into smaller overlapping chunks.

```text
Chunk Size: 1000
Overlap: 200
```

This improves retrieval quality.

---

## 3. Embedding Generation

Each chunk is converted into vector embeddings using:

```text
sentence-transformers/all-MiniLM-L6-v2
```

---

## 4. Vector Storage

Embeddings are stored inside ChromaDB for semantic search.

---

## 5. Query Processing

When the user asks a question:

```text
Question
→ Embedding
→ Similarity Search
→ Relevant Chunks Retrieved
```

---

## 6. Response Generation

Retrieved chunks are passed to Groq LLM with a grounded prompt.

The model is instructed to:

- answer ONLY from context
- avoid hallucination
- escalate if context is insufficient

---

## 7. Human-in-the-Loop Escalation

Sensitive queries trigger escalation.

Examples:

- refund requests
- legal complaints
- fraud reports
- human agent requests

When triggered:

```text
HUMAN AGENT REQUIRED
```

The system waits for a manual support response.

---

# Installation

## Clone the Repository

```bash
git clone <your-repo-url>
cd rag_support_bot
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

# Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

Get API key from:

[https://console.groq.com](https://console.groq.com)

---

# Add PDF Documents

Place your support PDF inside:

```text
data/docs/
```

Example:

```text
support.pdf
```

---

# Run the Project

```bash
python main.py
```

---

# Example Queries

## Normal Query

```text
How do I reset my password?
```

## Shipping Query

```text
How long does shipping take?
```

## Escalation Query

```text
I want to speak to a human agent
```

---

# Example Escalation Flow

```text
HUMAN AGENT REQUIRED

Enter response:
```

Agent types:

```text
Our support team will contact you shortly.
```

The response is then returned to the customer.

---

# Key Concepts Demonstrated

- Retrieval-Augmented Generation (RAG)
- Vector Databases
- Embeddings
- Semantic Search
- LangGraph Workflows
- Conditional Routing
- Human-in-the-Loop Systems
- Prompt Engineering
- Context Grounding
- AI Workflow Orchestration

---

# Future Enhancements

- FastAPI backend
- Streamlit frontend
- Multi-PDF support
- Conversation memory
- SQLite escalation storage
- Confidence scoring
- Source citations
- Authentication
- Admin dashboard
- LangSmith tracing

---

# Learning Outcomes

This project demonstrates practical understanding of:

- Production-style RAG systems
- LLM orchestration
- AI workflow design
- Retrieval pipelines
- Hallucination reduction techniques
- Human escalation mechanisms

---

# Author

Prayaksh Upadhayay

Intern ID - IN226048002

Agentic AI Intern

Innomatics Research Labs
