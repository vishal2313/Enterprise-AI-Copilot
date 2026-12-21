# Enterprise AI Copilot

## Overview

Enterprise AI Copilot is an enterprise-focused AI assistant designed to help users interact with organizational knowledge through natural-language queries.

The system uses **Retrieval-Augmented Generation (RAG)** to retrieve relevant information from uploaded documents and provide that context to a locally running Large Language Model (LLM). This enables grounded responses while maintaining conversational context and providing source attribution.

The current implementation focuses on document-based question answering, hybrid retrieval, selected-text follow-ups, source-based verification, response regeneration, version history for both answers and edited questions, and local LLM inference.

The application is built using a **React frontend, FastAPI backend, SQLite database, hybrid document retrieval pipeline, and Ollama-powered local LLM**.

## Design Goals

The project is designed around the following goals:

- Provide grounded and context-aware responses
- Make organizational knowledge easier to access and analyze
- Provide source attribution for retrieved information
- Maintain conversational context across follow-up questions
- Support response regeneration and version history
- Enable local LLM inference for privacy-conscious AI applications
- Provide a foundation for extending AI assistance to broader enterprise workflows

## Features

- 📄 **Document-based Question Answering**
  - Upload PDF, DOCX and TXT documents and ask questions about them.
  - Relevant chunks are retrieved with hybrid search that combines semantic similarity, keyword matching and filename matching.

- 🧠 **Retrieval-Augmented Generation (RAG)**
  - Relevant document context is retrieved before response generation.
  - A strict grounding prompt and a relevance threshold keep answers tied to the documents.
  - Questions with no relevant document get a clear "not enough information" reply instead of a guess.

- 🔗 **Source Attribution**
  - Displays the documents used to generate an answer.
  - Sources are added by the backend from the retrieved chunks, not written by the model, so cited documents cannot be invented.

- 💬 **Conversational Context**
  - Maintains previous conversation context.
  - Supports follow-up questions.

- ✂️ **Selected-Text Follow-ups**
  - Select text inside an answer and ask a follow-up question about it.

- ⚡ **Streaming Responses**
  - Responses are streamed from the backend as they are generated.

- 🔄 **Response Regeneration**
  - Regenerate an answer when a different response is desired.
  - Navigate between generated versions using version controls.

- ✏️ **Question Editing with Version History**
  - Edit a previously submitted question, including questions that refer to selected text.
  - The original question and its answers are kept, and `‹ 2/2 ›` controls switch between versions.

- 💬 **Small-Talk Handling**
  - Greetings and thanks get an instant reply without running retrieval or the LLM.

- 👍👎 **Response Feedback**
  - Rate generated responses with thumbs-up or thumbs-down controls.

- 📋 **Copy Responses**
  - Quickly copy questions or generated answers.

- 🗂️ **Conversation Management**
  - Create and switch between conversations.
  - Maintain conversation history.

- 🔒 **Local LLM Inference**
  - Uses Ollama for local model execution instead of requiring a paid cloud LLM API.

## Architecture

                         ┌──────────────────────┐
                         │      React UI        │
                         │   Vite Frontend      │
                         └──────────┬───────────┘
                                    │
                                    │ HTTP
                                    ▼
                         ┌──────────────────────┐
                         │     FastAPI API      │
                         │      Backend         │
                         └──────────┬───────────┘
                                    │
                    ┌───────────────┼────────────────┐
                    │               │                │
                    ▼               ▼                ▼
             ┌────────────┐  ┌─────────────┐  ┌─────────────┐
             │  SQLite    │  │ RAG Search  │  │ Conversation│
             │  Database  │  │   Engine    │  │   Context   │
             └────────────┘  └──────┬──────┘  └─────────────┘
                                    │
                                    ▼
                           ┌──────────────────┐
                           │ Retrieved Docs   │
                           │ / Document Chunks│
                           └────────┬─────────┘
                                    │
                                    ▼
                           ┌──────────────────┐
                           │ Ollama + Llama   │
                           │ Local LLM        │
                           └────────┬─────────┘
                                    │
                                    ▼
                           ┌──────────────────┐
                           │ Grounded Answer  │
                           │ + Sources        │
                           └──────────────────┘

## Tech Stack

### Frontend

- React
- Vite
- JavaScript
- HTML
- CSS
- React Markdown

### Backend

- Python
- FastAPI
- SQLAlchemy
- SQLite

### AI / RAG

- Ollama
- Llama 3.2 (3B)
- `nomic-embed-text` embeddings
- Hybrid retrieval (semantic similarity, keyword matching and filename matching)
- Document parsing with `pypdf` and `python-docx`
- NumPy for similarity scoring
- Retrieval-Augmented Generation

### Development

- Git
- GitHub
- Python virtual environment
- npm

## Project Structure

```text
Enterprise-AI-Copilot/
│
├── app/
│   ├── database/
│   │   ├── db.py
│   │   └── models.py
│   │
│   ├── llm/
│   │   └── client.py
│   │
│   └── main.py
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── index.css
│   │   └── main.jsx
│   │
│   ├── package.json
│   ├── package-lock.json
│   └── vite.config.js
│
├── screenshots/
│   ├── edit.png
│   ├── follow_up.png
│   ├── main_chat.png
│   ├── new_chat.png
│   └── regenerate.png
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Screenshots

### Main Chat Interface with Source Attribution

Every answer lists the document it was generated from.

![Main Chat](screenshots/main_chat.png)

### Regenerate Responses

![Regenerate](screenshots/regenerate.png)

### Edit Question with Version History

![Edit](screenshots/edit.png)

### Selected-Text Follow-up Questions

Select text inside an answer and ask a follow-up about it. When the documents don't say, the assistant says so instead of guessing.

![Follow Up](screenshots/follow_up.png)

### New Conversation

![New Chat](screenshots/new_chat.png)


## How It Works

### Document ingestion

When a document is uploaded, its text is extracted (PDF, DOCX or TXT), split into overlapping chunks, embedded with `nomic-embed-text`, and stored in SQLite.

### 1. User asks a question

The user submits a question through the React interface. Greetings and thanks are answered instantly without running retrieval.

### 2. Backend receives the question

The FastAPI backend stores the user message and retrieves the relevant conversation context.

### 3. Document retrieval

The question is embedded and compared against all stored document chunks. Each chunk gets a hybrid score that combines semantic similarity, keyword overlap and filename match. Only a few chunks per document are kept, so one document cannot crowd out the rest.

### 4. RAG prompt construction

Chunks below a semantic relevance threshold are dropped. The remaining chunks and the conversation context are placed in a strict prompt that tells the model to answer only from the provided documents.

### 5. Local LLM generation

Ollama runs the configured local language model and generates the response.

### 6. Streaming

The generated response is streamed back to the React frontend.

### 7. Source attribution

Sources are added by the backend from the retrieved chunks, not generated by the model, so cited documents cannot be invented.

### Versioning

Regenerated answers are stored as versions of the same reply. Edited questions are stored as branches: the old question and its following messages are archived, not deleted, and switching versions swaps the whole branch back in.


## Installation

### Prerequisites

Make sure the following are installed:

- Python 3.10+
- Node.js
- npm
- Ollama

### Clone the Repository

```bash
git clone https://github.com/vishal2313/Enterprise-AI-Copilot.git
cd Enterprise-AI-Copilot
```

### Backend Setup

Create and activate a virtual environment:

    python3 -m venv venv
    source venv/bin/activate

Install Python dependencies:

    pip install -r requirements.txt


### Ollama Setup

Pull the required models:

    ollama pull llama3.2:3b
    ollama pull nomic-embed-text

Start Ollama:

    ollama serve

If Ollama was installed as a system service (the default on Linux), it is already running and `ollama serve` is not needed.


### Frontend Setup

Open another terminal:

    cd frontend
    npm install
    npm run dev


### Start the Backend

From the project root:

    source venv/bin/activate
    uvicorn app.main:app --reload

Always start the backend from the project root, so the SQLite database (`copilot.db`) is created and found in the same place each time.

## Configuration

Create a `.env` file in the project root for local configuration if required.

Sensitive configuration files such as `.env`, local databases, and virtual environments are excluded from Git through `.gitignore`.

## Known Limitations

- The local 3B model can sometimes blend retrieved passages or add an unnecessary refusal after a correct answer. A larger model or a reranker would improve this.
- Retrieval scans every stored chunk in Python, which is fine for a demo but would need a vector index (such as FAISS or Chroma) at scale.
- Follow-up questions are embedded on their own, so very vague follow-ups ("what about that?") can retrieve poorly.
- Generation speed depends on hardware, and on CPU the first response after idle can take a while.
- There is no authentication, and documents are shared across all users.
- Documents cannot yet be listed or deleted from the interface.

## Future Work

Potential future extensions include:

- Authentication and authorization
- Role-based access control
- Stronger enterprise security
- Codebase-aware coding assistance
- Advanced document and code analysis
- Multi-user enterprise deployment
- Vector index for large document collections
- Query rewriting for follow-up questions
- Improved retrieval and document re-ranking
- Document management (list and delete)
- Retrieval and answer-quality evaluation set
- Evaluation and monitoring
- Docker-based deployment and production readiness

## 👤 Author

**Vishal Sonkar**

Bachelor of Technology (B.Tech)  
Department of Computer Science and Engineering  
National Institute of Technology Calicut

GitHub: https://github.com/vishal2313
