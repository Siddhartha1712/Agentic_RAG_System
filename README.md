# Agentic_RAG_System

Create and activate a virtual environment:

```powershell
python -m venv .venv

.venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

Set these values in `.env`:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=llama-3.3-70b-versatile
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
PINECONE_API_KEY=your_pinecone_api_key
```

`run.py` checks the Groq chat connection. `ingest_sample_kb.py` creates local
Sentence Transformers embeddings and stores them in Pinecone. The MiniLM model
uses 384-dimensional vectors; changing from the previous 1536-dimensional model
causes the current index setup to replace the mismatched Pinecone index.