# Agentic AI Workshop

Welcome to the **Agentic AI Workshop** repository! This project serves as a comprehensive guide and hands-on tutorial for building advanced AI agents, progressing from basic LLM interactions to complex, stateful, and autonomous systems.

##  Project Overview

This repository is structured into sequential modules, each covering key concepts in the development of Agentic AI.

### Modules

- **[01-beginning](./01-beginning/)**: **Introduction to LLMs**
  - Basics of connecting to OpenAI and Gemini APIs.
  - Understanding tokens and simple completions.

- **[02-prompts](./02-prompts/)**: **Prompt Engineering**
  - Techniques like Chain of Thought (CoT), Few-Shot, and Zero-Shot prompting.
  - Structured outputs and persona-based prompting.

- **[03-LocalLLM](./03-LocalLLM/)**: **Local Models**
  - Running LLMs locally using Ollama.
  - Exposing local models via FastAPI.

- **[04-HuggingFace](./04-HuggingFace/)**: **Open Source Ecosystem**
  - Utilizing the Hugging Face `transformers` library for various NLP tasks.

- **[05-FirstAgent](./05-FirstAgent/)**: **Building Your First Agent**
  - Creating a basic autonomous agent capable of tool use and decision making.

- **[06-RAG](./06-RAG/)**: **Retrieval Augmented Generation (RAG)**
  - Enhancing agents with external knowledge.
  - Ingesting PDFs and using Vector Databases.

- **[07-RAGQueue](./07-RAGQueue/)**: **Scalable RAG**
  - Implementing RAG with message queues (RabbitMQ/Redis) for distributed processing.

- **[08-LangGraph](./08-LangGraph/)**: **Stateful Agents**
  - Building complex, multi-step workflows using LangGraph.
  - Managing state and checkpoints.

- **[09-Memory](./09-Memory/)**: **Long-Term Memory**
  - Implementing persistent memory using **Mem0**.
  - Utilizing **Qdrant** for vector storage and **Neo4j** for graph-based memory.

- **[10-VoiceAgents](./10-VoiceAgents/)**: **Voice Interaction**
  - Building Voice-to-Voice agents.
  - Real-time Speech-to-Text (STT) and Text-to-Speech (TTS) integration.

##  Prerequisites

- **Python**: Version 3.11 or higher.
- **Docker**: Required for running local databases (Qdrant, Neo4j, Redis, etc.) via `docker-compose`.
- **API Keys**:
  - `OPENAI_API_KEY`
  - `GOOGLE_API_KEY` (Gemini)
  - `MEMO_API_KEY` (Mem0)
  - Other specific keys as needed per module.

##  Installation & Setup

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/kemalozyon/AgenticAI.git
    cd AgenticAI
    ```

2.  **Create a Virtual Environment**
    ```bash
    python -m venv .venv
    source .venv/bin/activate  # On Windows: .venv\Scripts\activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Environment Variables**
    - Copy the `.env.example` (if available) or create a `.env` file in the root directory.
    - Add your API keys:
      ```env
      OPENAI_API_KEY=sk-...
      GOOGLE_API_KEY=...
      NEO4J_URI=bolt://localhost:7687
      NEO4J_USERNAME=neo4j
      NEO4J_PASSWORD=password
      ```

##  Usage

Navigate to a specific module folder and run the python scripts or follow the specific instructions within that directory.

**Example:**
```bash
cd 01-beginning
python firstOpenAI.py
```

##  Docker Services

Many advanced modules (RAG, Memory) require local services. Use the provided `docker-compose.yml` files in the respective directories to spin them up.

```bash
cd 09-Memory
docker-compose up -d
```

---
*Happy Coding!*
