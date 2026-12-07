# Customer Email Assistant

An AI agent that reads a customer email, looks up the customer, the price list and the orders, and saves a **draft** reply for a person to review. It never sends email.

Case study: [business-analyst-portfolio-tea.vercel.app/projects/email-agent/](https://business-analyst-portfolio-tea.vercel.app/projects/email-agent/)

All company data (customers, prices, orders, emails) is fictional. Code comments and test data are in Italian.

## Contents

| Folder | What it is |
|---|---|
| `code/agente.py` | The Python agent: tools, instructions and the agent loop (Gemini API) |
| `code/dati/` | Fictional customer list, price list and orders (JSON) |
| `code/email_esempio/` | The four test emails |
| `results/run-1-before-fixes/` | Drafts from the first run, with the three mistakes described in the case study |
| `results/run-2-after-fixes/` | Drafts after the fixes, for all four test emails |
| `n8n/email-agent-workflow.json` | The n8n version (Gmail trigger → AI Agent with Google Sheets tools → Gmail draft). Credentials and sheet IDs removed |
| `n8n/*.csv` | The same data as CSV, to import into Google Sheets (tabs `clienti`, `listino`, `ordini`) |

## Run the Python version

```bash
cd code
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
export GEMINI_API_KEY="your-key"        # from Google AI Studio
.venv/bin/python agente.py email_esempio/01_preventivo.txt
```

Drafts are written to `code/bozze/`. Optional: `export MODELLO=gemini-3.5-flash-lite` to choose another Gemini model.

## Import the n8n version

1. Import the three CSV files into one Google Sheet, one tab each.
2. In n8n: **Create workflow → ⋯ → Import JSON** and choose `email-agent-workflow.json`.
3. Reconnect the credentials (Gmail, Google Sheets, Gemini) and select your sheet in the three Google Sheets tools.
4. Send a test email to the connected Gmail account and click **Execute workflow**; the draft appears in Gmail.
