# Policy Q&A Chatbot (RAG)

A chatbot that answers questions from company documents, cites the section it used, and says when the answer is not in the documents.

Case study: [business-analyst-portfolio-tea.vercel.app/projects/docs-chatbot/](https://business-analyst-portfolio-tea.vercel.app/projects/docs-chatbot/)

The company and its documents are fictional. Documents, code comments and the chat interface are in Italian.

## Contents

| File | What it is |
|---|---|
| `code/documenti/` | Four fictional policy documents: sales terms, returns and warranties, product sheets, FAQ |
| `code/rag.py` | Retrieval engine: split by section, embed with `gemini-embedding-001`, cosine similarity with NumPy, answer with Gemini |
| `code/app.py` | Streamlit chat page that shows each answer and the passages it was based on |

## Run it

```bash
cd code
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
export GEMINI_API_KEY="your-key"        # from Google AI Studio

# one question from the terminal
.venv/bin/python rag.py "Quanto costa la spedizione?"

# chat page on http://localhost:8501
.venv/bin/streamlit run app.py --server.address localhost
```

The first run creates `indice.json` (the embedded passages). It is rebuilt automatically when a document changes.
