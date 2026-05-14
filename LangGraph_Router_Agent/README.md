# Multi-Agent Conversational Workflow using LangGraph

A multi-agent conversational AI workflow built using LangGraph and local LLMs that classifies user messages and routes them to specialized response agents.

## Features

* Message classification using structured LLM outputs
* Conditional routing with LangGraph
* Multi-agent conversational workflow
* Emotional support agent
* Logical reasoning agent
* Local LLM inference using Ollama
* Streaming AI responses

## Technologies Used

* Python
* LangGraph
* LangChain
* Ollama
* Pydantic
* TypedDict

## Workflow Architecture

```text
User Input
    ↓
Message Classifier
    ↓
Conditional Router
   ↙        ↘
Therapist   Logical Agent
   ↓             ↓
 Final Response
```

## Project Structure

```bash
langgraph-router-agent/
│
├── main.py
├── requirements.txt
├── .env
└── README.md
```

## Agents

### Therapist Agent

Handles:

* emotional conversations
* personal struggles
* supportive responses
* empathetic communication

### Logical Agent

Handles:

* factual questions
* logical analysis
* direct problem-solving
* practical responses

---

## Core LangGraph Concepts Used

* StateGraph
* Nodes
* Conditional Edges
* State Management
* Structured Outputs
* Multi-Agent Routing
* Workflow Orchestration

---

## How to Run

### 1. Install Dependencies

```bash
pip install langgraph langchain langchain-ollama pydantic python-dotenv
```

### 2. Install Ollama

Download Ollama from:

https://ollama.com

### 3. Pull the Model

```bash
ollama pull phi3
```

### 4. Run the Project

```bash
python main.py
```

---

## Example Flow

### User Message

```text
I feel anxious about my future.
```

### Routed To

```text
Therapist Agent
```

---

### User Message

```text
Explain how transformers work.
```

### Routed To

```text
Logical Agent
```

---

## Learning Outcomes

This project helped in understanding:

* AI workflow orchestration
* Multi-agent systems
* LangGraph state handling
* Conditional routing
* Structured LLM outputs
* Streaming local LLM responses

---

## Future Improvements

* Memory persistence
* RAG integration
* MCP integration
* Tool calling
* Supervisor agents
* Multi-step planning
* Async execution
* Web interface

---

## Author

Venkata Sai Rohith
