# AI-Powered Customer Support Automation System

## Project Overview

This project is an **AI-Powered Customer Support Automation System** built using **LangGraph**.  
The system accepts customer queries, classifies the issue type, routes the query to the correct support agent, retrieves relevant information from company knowledge base documents using RAG, stores conversation memory using SQLite, handles high-risk requests with human approval rules, and generates a final customer response through a supervisor agent.

The system is designed for **ABC Technologies**, a SaaS company that provides cloud-based business management software.

---

## Main Features

- Customer query input
- Customer profile extraction
- Intent classification
- Conditional routing using LangGraph
- Separate agents for:
  - Sales Support
  - Technical Support
  - Billing Support
  - Account Support
  - Memory Recall
- RAG-based retrieval from company documents
- SQLite checkpoint memory
- Human-in-the-loop approval for high-risk requests
- Supervisor agent for final response validation
- Demo support for assignment sample queries

---

## Technologies Used

- Python
- LangGraph
- LangChain
- Ollama
- FAISS Vector Database
- SQLite Checkpoint Memory
- Local LLM using Ollama
- Ollama Embeddings using `nomic-embed-text`

---

## Project Folder Structure

```text
assign-2/
│
├── main.py
│
├── agents/
│   ├── account_agent.py
│   ├── billing_agent.py
│   ├── sales_agent.py
│   ├── technical_agent.py
│   ├── memory_agent.py
│   └── supervisor_agent.py
│
├── graph/
│   ├── workflow.py
│   ├── state.py
│   ├── classify.py
│   ├── profile.py
│   └── router.py
│
├── knowledge_base/
│   ├── company_policy.txt
│   ├── pricing_guide.txt
│   ├── technical_manual.txt
│   └── faq_document.txt
│
├── rag/
│   ├── vector_db.py
│   └── retriever.py
│
├── memory/
│   └── checkpoint.py
│
├── model/
│   └── llm.py
│
└── customer_support_vector_db/
```

---

## Knowledge Base Documents

The RAG system uses the following company documents:

1. **Company Policy Document**
2. **Pricing Guide**
3. **Technical Manual**
4. **FAQ Document**

These files are stored inside the `knowledge_base/` folder.

---

## Support Departments

| Department | Handles |
|---|---|
| Sales | Product information, subscription plans, pricing details |
| Technical Support | Application errors, installation issues, login problems, configuration issues |
| Billing | Invoice requests, payment issues, refund requests |
| Account | Password reset, profile updates, account activation/deactivation |

---

## Human Approval Requirement

The following request types are not approved automatically by the AI system:

- Refund requests
- Subscription cancellation
- Account closure requests
- Compensation requests
- Escalation to management

For these queries, the system marks the request as requiring human supervisor approval.

---

## Installation Steps

### 1. Open the project folder

```bash
cd assign-2
```

### 2. Install required Python packages

```bash
pip install langgraph langgraph-checkpoint-sqlite langchain langchain-community langchain-ollama langchain-text-splitters faiss-cpu
```

### 3. Install and run Ollama

Download and install Ollama from the official Ollama website.

Then pull the required models:

```bash
ollama pull qwen2.5:3b
ollama pull nomic-embed-text
```

Make sure Ollama is running:

```bash
ollama serve
```

If Ollama is already running, the terminal may show that the port is already in use. That is fine.

---

## Model Configuration

The LLM is defined in:

```text
model/llm.py
```

Example:

```python
from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0.2
)
```

---

## Building the Vector Database

Before running the main application, create the FAISS vector database from the knowledge base documents.

Run:

```bash
python rag/vector_db.py
```

This creates:

```text
customer_support_vector_db/
```

The folder should contain:

```text
index.faiss
index.pkl
```

---

## Running the Project

After building the vector database, run:

```bash
python main.py
```

The system will start in the terminal:

```text
AI-Powered Customer Support Automation System
Type 'exit' to stop.
```

Enter customer queries one by one.

---

## Demo Queries

Use the following assignment demo queries:

```text
1. What are the pricing plans available for your software?
2. I forgot my account password.
3. My application crashes whenever I upload a file.
4. I need a refund for my annual subscription.
5. What was my previous support issue?
```

---

## Expected Routing

| Query | Expected Route |
|---|---|
| What are the pricing plans available for your software? | Sales |
| I forgot my account password. | Account |
| My application crashes whenever I upload a file. | Technical Support |
| I need a refund for my annual subscription. | Billing + Human Approval |
| What was my previous support issue? | Memory Recall |

---

## Workflow

```text
Customer Query
      ↓
Profile Extractor
      ↓
Intent Classification
      ↓
Conditional Routing
      ↓
Sales / Technical / Billing / Account / Memory Agent
      ↓
RAG Retrieval from Company Documents
      ↓
Human Approval Check
      ↓
Supervisor Agent
      ↓
Final Customer Response
      ↓
SQLite Memory Checkpoint
```

---

## SQLite Memory

SQLite checkpoint memory is used to store conversation state and message history.

The memory configuration is inside:

```text
memory/checkpoint.py
```

The system uses a `thread_id` to remember customer conversations.

Example:

```python
config = {
    "configurable": {
        "thread_id": "customer_001"
    }
}
```

Using the same `thread_id` allows the system to remember previous customer interactions.

---

## Output Evidence for Submission

Take screenshots of the following outputs:

1. Sales query routing
2. Account query routing
3. Technical query routing
4. Billing refund query with human approval
5. RAG retrieval output
6. Memory recall output
7. Final response generated by supervisor agent

Save these screenshots into a PDF named:

```text
screenshots.pdf
```

---

## Final Submission Checklist

Submit one ZIP file containing:

- Complete source code
- `README.md`
- Workflow diagram
- Screenshots PDF
- SQLite memory database or schema
- Knowledge base documents
- RAG implementation
- LangGraph workflow code
- Demo output screenshots

Recommended ZIP name:

```text
AI_Customer_Support_Assignment_2.zip
```

---

## Common Errors and Fixes

### Error: `No such file or directory: customer_support_vector_db/index.faiss`

Fix:

```bash
python rag/vector_db.py
```

Then run:

```bash
python main.py
```

### Error: `ModuleNotFoundError: No module named langchain_core`

Fix:

```bash
python -m pip install langchain-core langchain
```

Also check that VS Code is using the correct Python interpreter.

### Error: Ollama connection failed

Fix:

```bash
ollama serve
```

Then run the project again.

---

## Conclusion

This project demonstrates a complete LangGraph-based customer support automation workflow with RAG, local LLM usage through Ollama, SQLite memory, department routing, human approval handling, and supervisor-based final response generation.
