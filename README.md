# Agentic RAG System

Agentic RAG is a full-stack retrieval-augmented generation application for
answering questions over a private knowledge base. It combines a FastAPI
backend, a LangGraph agent workflow, Groq-hosted LLMs, Hugging Face embeddings,
Pinecone vector search, Tavily web search, SQLite audit logging, and a
browser-based chat interface.

The included sample knowledge base describes a fictional company,
Nexora Technologies, and provides IT policy and service-desk examples for
testing private-KB retrieval.

## Features

- Agentic question routing between direct chat and knowledge-base retrieval
- Private document ingestion for PDF, Markdown, and text files
- 384-dimensional normalized embeddings from
  `sentence-transformers/all-MiniLM-L6-v2`
- Pinecone cosine-similarity search with top-k document retrieval
- Evidence grading for private-KB and web-search results
- Automatic Tavily web fallback when private evidence is insufficient
- Bounded query rewriting and retry flow
- Source badges, web citations, and execution trace in the UI
- Admin-key-protected document uploads
- SQLite audit records for chat questions and selected sources
- Health monitoring from the browser

## High-Level Architecture

```text
Browser UI
    |
    | POST /api/chat
    | POST /api/ingest
    v
FastAPI Application
    |
    +--> LangGraph Agent
    |      +--> Route Question
    |      +--> Retrieve Pinecone Documents
    |      +--> Grade Private-KB Evidence
    |      +--> Tavily Web Search
    |      +--> Grade Web Evidence
    |      +--> Rewrite Query / Generate Answer
    |
    +--> Hugging Face Embeddings --> Pinecone
    +--> Groq Chat Model
    +--> SQLite Audit Database
```

## Technical Stack

| Area | Technology |
|---|---|
| Web framework | FastAPI, Uvicorn |
| Agent orchestration | LangGraph |
| LLM integration | LangChain, LangGraph, ChatGroq |
| LLM provider | Groq |
| Embeddings | Hugging Face Sentence Transformers |
| Vector database | Pinecone serverless |
| Web fallback | Tavily Search |
| Document loaders | PyMuPDF, TextLoader, python-docx |
| Text splitting | LangChain `RecursiveCharacterTextSplitter` |
| Structured output | Pydantic models |
| Audit storage | SQLite |
| Frontend | HTML, CSS, vanilla JavaScript |
| Templates | Jinja2 |
| Configuration | Pydantic Settings and `.env` |

## Agent Workflow

Every chat request starts in `app/rag/workflow.py` as an `AgentState`.

1. **Route question**
   - A Groq model uses the `RouteDecision` Pydantic schema.
   - Greetings and general conversation are routed to `direct`.
   - Information and support questions are routed to `kb`.

2. **Retrieve private documents**
   - The retriever performs Pinecone search in the configured namespace.
   - The configured `top_k` value controls how many chunks are returned.

3. **Grade private-KB evidence**
   - A second structured LLM call assigns `Strong` or `Weak`.
   - Strong evidence goes directly to answer generation.
   - Weak evidence triggers the Tavily web fallback.

4. **Search the web**
   - Tavily returns an answer and up to five search results.
   - Titles, URLs, and content are converted into readable context.
   - Web citations are collected for the API response.

5. **Grade web evidence**
   - Strong web evidence generates a web-based answer.
   - Weak web evidence may rewrite the query and retry retrieval.
   - After the configured retry limit, the system returns an insufficient-
     evidence response.

6. **Generate the answer**
   - Private-KB answers are generated only from retrieved document text.
   - Web answers state that Tavily web search was used.
   - Direct answers are short responses for conversational messages.

The final state contains the answer, source label, execution trace,
citations, and rewritten query. The `/api/chat` endpoint exposes these values
to the frontend.

## Request and Data Flow

### Chat request

```text
Question
  -> POST /api/chat
  -> Pydantic validation
  -> LangGraph agent.invoke(...)
  -> Source selection and evidence grading
  -> LLM answer generation
  -> SQLite audit record
  -> JSON response
  -> Browser rendering
```

### Document ingestion

```text
File upload
  -> Admin-key validation
  -> File saved under uploads/
  -> Format-specific loader
  -> 800-character chunks with 100-character overlap
  -> Normalized MiniLM embeddings
  -> Pinecone namespace storage
  -> Chunk and document ID response
```

Document chunks are split with
`RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100,
add_start_index=True)`. Metadata includes the document source path.

## Project Structure

```text
app/
  api/
    routes.py                 FastAPI chat, health, and ingestion endpoints
  core/
    config.py                 Environment-backed application settings
    logging.py                Application logging configuration
  rag/
    llm.py                    Groq ChatGroq model initialization
    state.py                  Typed agent state and structured LLM schemas
    vectorstore.py            Embeddings and Pinecone vector-store integration
    workflow.py               LangGraph routing and fallback workflow
  services/
    audit.py                  SQLite audit database operations
    ingestion.py              File loaders and document chunking
  main.py                     FastAPI application setup
data/
  audit.db                    Persistent query audit database
  sample_kb/                 Fictional Nexora policy and runbook documents
static/
  css/style.css              Browser interface styles
  js/app.js                  Chat, upload, health, and display behavior
template/
  index.html                 Jinja2 web page
uploads/                     Uploaded source documents
ingest_sample_kb.py          Batch indexing script for sample_kb/
run.py                       Uvicorn development entry point
requirements.txt             Python dependencies
.env                         Local environment configuration
Dockerfile                   Docker configuration
```

## Prerequisites

- Python 3.11 or later
- A Groq API key
- A Pinecone API key
- A Tavily API key for web fallback
- Internet access for provider APIs and initial Hugging Face model download

## Installation

From the project root in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If script activation is blocked, use Command Prompt activation:

```bat
.venv\Scripts\activate.bat
```

## Environment Configuration

Create or update `.env` in the project root:

```env
APP_NAME=Agentic RAG
APP_ENV=development

GROQ_API_KEY=replace-with-your-groq-key
GROQ_MODEL=openai/gpt-oss-20b

TAVILY_API_KEY=replace-with-your-tavily-key

PINECONE_API_KEY=replace-with-your-pinecone-key
PINECONE_INDEX_NAME=fde-support-rag-minilm
PINECONE_NAMESPACE=company-kb

EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
TOP_K=4
MAX_RETRIES=1
ADMIN_API_KEY=replace-with-a-private-admin-key

AUDIT_DB_PATH=./data/audit.db
UPLOAD_DIR=./uploads
SAMPLE_KB_DIR=./data/sample_kb
```

Configuration behavior:

- `GROQ_API_KEY` is required before the chat model can start.
- `PINECONE_API_KEY` is required before retrieval or ingestion can run.
- `TAVILY_API_KEY` is required only when the KB evidence is weak and web
  fallback is selected.
- The embedding model must match the existing Pinecone index dimensions.
  The currently supported MiniLM model uses 384 dimensions.
- `TOP_K` controls private-KB retrieval size.
- `MAX_RETRIES` is read from settings, while the workflow currently has a
  module-level `MAX_RETRIES = 1`, so changing only `.env` does not currently
  alter the retry boundary.
- `ADMIN_API_KEY` protects `POST /api/ingest`.
- The Groq chat model is initialized with a temperature of `0`.

The Groq integration currently constructs `ChatGroq` with
`openai/gpt-oss-20b` explicitly. Although `GROQ_MODEL` is present in settings,
it is not passed into `ChatGroq` in `app/rag/llm.py`.

Never commit real API keys or the `.env` file. If keys have previously been
committed or shared, rotate them with the provider before deployment.

## Running the Application

Start the FastAPI server:

```powershell
python run.py
```

The server runs on:

- Web UI: `http://127.0.0.1:8080`
- API documentation: `http://127.0.0.1:8080/docs`
- Health endpoint: `http://127.0.0.1:8080/api/health`

Uvicorn uses reload mode in `run.py`.

## Loading the Sample Knowledge Base

Before the sample documents can be queried, index them in Pinecone:

```powershell
python ingest_sample_kb.py
```

The script loads every file in `data/sample_kb`, chunks all documents, and
adds them to the configured Pinecone index and namespace.

Pinecone index behavior:

- A missing index is created in AWS `us-east-1` with cosine distance.
- An existing index with a dimension other than 384 causes a dimension
  mismatch error.
- The vector store waits up to 120 seconds for Pinecone index readiness.
- Documents are written into `company-kb` unless `PINECONE_NAMESPACE` changes.

## API Reference

### Health

`GET /api/health`

Response:

```json
{
  "status": "ok",
  "service": "Agentic RAG"
}
```

### Chat

`POST /api/chat`

Request:

```json
{
  "question": "How do I report a lost laptop?"
}
```

Response fields:

| Field | Description |
|---|---|
| `answer` | Generated response |
| `source_used` | Direct, private KB, web, or insufficient-evidence source |
| `trace` | Workflow trace for web fallback |
| `citations` | Structured Tavily citations |
| `rewritten_query` | Rewritten search query, when one was produced |

Example:

```powershell
Invoke-RestMethod `
  -Uri "http://127.0.0.1:8080/api/chat" `
  -Method Post `
  -ContentType "application/json" `
  -Body '{"question":"How do I report a lost laptop?"}'
```

### Document ingestion

`POST /api/ingest`

- Multipart file field: `file`
- Header: `x-admin-key`

PowerShell example:

```powershell
$headers = @{ "x-admin-key" = "replace-with-a-private-admin-key" }
$form = @{ file = Get-Item ".\uploads\example.pdf" }

Invoke-RestMethod `
  -Uri "http://127.0.0.1:8080/api/ingest" `
  -Method Post `
  -Headers $headers `
  -Form $form
```

The endpoint currently advertises support for `.pdf`, `.txt`, `.md`, and
`.docx`. The PDF and text loader paths are implemented. The DOCX loader contains
a suffix typo (`',docx'` instead of `'.docx'`) and should be corrected before
relying on `.docx` uploads.

## SQLite Audit Logging

The application initializes `data/audit.db` on startup. Each chat request
creates a `query_audit` row containing:

- UTC creation timestamp
- Original question
- Selected source
- JSON-serialized agent trace

The database is local to the application and is not used for chat-memory state.

## Frontend Behavior

- Server status is checked immediately and every 30 seconds.
- Enter sends a message; Shift+Enter inserts a newline.
- A single chat request can run at a time.
- New Chat clears UI messages but does not send conversation history to the
  backend.
- LLM-generated text is rendered using `textContent`, not HTML.
- The UI shows source, citations, execution trace, and rewritten query details
  when those values exist.
- The upload panel requires a file and the configured admin key.

The current backend is stateless from chat to chat: `ask_agent` receives only
the new question and initializes a fresh agent state for every request.

## Security and Operational Notes

- Keep provider API keys and `ADMIN_API_KEY` outside source control.
- The `/api/ingest` endpoint is protected with a shared admin header, not an
  OAuth or identity-provider authentication system.
- Uploaded documents are stored as filenames under `uploads/`. The ingestion
  route strips directories from the uploaded filename.
- SQLite audit logging stores the original question in plaintext.
- The chat endpoint has no per-user authentication or rate limiting.
- Do not upload confidential information unless provider, storage, and retention
  requirements have been reviewed.

## Troubleshooting

### `GROQ_API_KEY is missing`

Set `GROQ_API_KEY` in `.env`, replace placeholder text, and restart the server.

### `PINECONE_API_KEY is missing`

Set `PINECONE_API_KEY` in `.env` and restart the application.

### Index dimension mismatch

Create a Pinecone index with 384 dimensions or change
`PINECONE_INDEX_NAME` to point to a compatible index. The configured MiniLM
embedding model produces 384-dimensional vectors.

### `Tavily api key not found`

Set `TAVILY_API_KEY` to enable the web fallback. Local-KB-only answers do not
require Tavily.

### `.docx` upload fails

The DOCX suffix check contains an implementation typo. Use PDF or text/Markdown
documents until the loader is corrected.

### Pinecone index readiness timeout

Verify the provider credentials and network connection. Serverless index
creation may take time; the application stops waiting after 120 seconds.

## Testing and Validation

No automated test suite is currently present in the repository. At minimum,
validate the following after changes:

1. `/api/health` returns `status: ok`.
2. The sample KB indexes successfully.
3. A private-KB question returns a private-KB answer.
4. A weak-KB question triggers the Tavily fallback.
5. Admin ingestion rejects an invalid admin key.
6. PDF and Markdown uploads create the expected chunk count.
7. Audit rows are created in SQLite.
