# Multi-Agent AI Workflow System

A production-oriented **Multi-Agent AI Workflow System** built with **LangGraph**, **FastAPI**, **Model Context Protocol (MCP)**, and **OpenAI APIs** to automate complex research and document-processing workflows through coordinated AI agents.

## Overview

This project demonstrates how multiple specialized AI agents can collaborate to solve complex tasks by sharing context, using external tools, maintaining workflow state, and incorporating human approval when required.

Instead of relying on a single LLM, the system orchestrates multiple agents, each responsible for a specific stage of the workflow.

## Features

- Multi-agent orchestration with LangGraph
- Stateful workflow execution
- Human-in-the-loop approval checkpoints
- Model Context Protocol (MCP) integration
- Tool calling across multiple agents
- Research automation
- Web search integration
- Document ingestion and summarization
- Multi-document synthesis
- Task planning and execution
- FastAPI REST API
- Docker containerization
- Structured logging
- Error handling and retry mechanisms
- Configurable agent workflows

---

# System Architecture

```
                User Request
                      │
                      ▼
              Workflow Orchestrator
                 (LangGraph)
                      │
     ┌────────────────┼────────────────┐
     │                │                │
     ▼                ▼                ▼
 Planner Agent   Research Agent   Document Agent
     │                │                │
     └────────────┬───┴────────────────┘
                  ▼
          Summarization Agent
                  │
                  ▼
          Validation Agent
                  │
        Human Approval (Optional)
                  │
                  ▼
            Response Generator
                  │
                  ▼
                 User
```

---

# Agent Responsibilities

## Planner Agent

Responsible for:

- Breaking down user requests
- Planning workflow execution
- Assigning tasks to agents
- Managing execution order

---

## Research Agent

Responsible for:

- Searching external knowledge sources
- Collecting relevant information
- Filtering duplicate content
- Ranking search results

---

## Document Agent

Responsible for:

- Reading uploaded documents
- Extracting text
- Splitting documents into chunks
- Preparing context for retrieval

---

## Summarization Agent

Responsible for:

- Summarizing research
- Combining information
- Producing structured outputs
- Reducing redundancy

---

## Validation Agent

Responsible for:

- Fact verification
- Output quality checks
- Hallucination detection
- Confidence scoring

---

## Human Approval Agent

Optional approval stage before:

- Sending emails
- Running expensive tasks
- Publishing reports
- Executing external actions

---

# Workflow

```
User Request

↓

Planner

↓

Research

↓

Document Processing

↓

Summarization

↓

Validation

↓

Human Approval (Optional)

↓

Final Response
```

---

# Tech Stack

## AI

- OpenAI GPT-4o
- LangGraph
- LangChain
- MCP

## Backend

- FastAPI
- Pydantic
- Uvicorn

## Database

- PostgreSQL
- SQLite

## Infrastructure

- Docker
- Docker Compose

## Development

- Python 3.11+
- Git

---

# Project Structure

```
multi-agent-system/

│

├── agents/
│   ├── planner.py
│   ├── researcher.py
│   ├── summarizer.py
│   ├── validator.py
│   ├── document_agent.py
│   └── approval.py
│
├── graph/
│   ├── workflow.py
│   └── state.py
│
├── tools/
│   ├── search.py
│   ├── documents.py
│   ├── mcp_tools.py
│   └── utils.py
│
├── api/
│   ├── routes.py
│   └── server.py
│
├── models/
│
├── config/
│
├── tests/
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

# API Endpoints

## POST

```
/workflow/run
```

Execute complete workflow.

---

## POST

```
/workflow/approve
```

Approve pending workflow.

---

## GET

```
/workflow/status/{id}
```

Retrieve workflow status.

---

## GET

```
/health
```

Health check endpoint.

---

# Example Request

```json
{
  "task": "Research the latest developments in Retrieval-Augmented Generation and generate a technical report."
}
```

---

# Example Response

```json
{
  "status": "completed",
  "summary": "...",
  "sources": [
    "...",
    "..."
  ],
  "confidence": 0.96
}
```

---

# Future Improvements

- Memory-enabled agents
- Long-term memory storage
- Vector database integration
- Multi-modal agents
- Team collaboration
- Workflow scheduling
- Plugin system
- Authentication
- RBAC
- Dashboard
- Observability
- Audit logs
- Background task queue
- Webhooks
- Multi-model support (OpenAI, Anthropic, Gemini)
- Kubernetes deployment
- CI/CD pipeline

---

# Skills Demonstrated

- Multi-Agent Systems
- AI Workflow Automation
- LangGraph
- Model Context Protocol (MCP)
- FastAPI
- Docker
- REST APIs
- Prompt Engineering
- State Management
- Human-in-the-Loop AI
- AI Agent Orchestration
- Backend Engineering
- Distributed Workflow Design

---

# Learning Outcomes

- Building collaborative AI agents
- Designing stateful workflows
- Tool integration using MCP
- Coordinating multiple LLM agents
- Human approval workflows
- Production-ready backend architecture
- Scalable AI system design

---

## Author

**Mohammed Amaan Uddin**

- GitHub: https://github.com/mohd-amaan807
- LinkedIn: https://linkedin.com/in/mohammed-amaanuddin-bb0822383

---

## License

This project is licensed under the MIT License.
