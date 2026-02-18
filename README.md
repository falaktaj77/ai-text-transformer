📘 README.md 

# AI Text Transformer (StrOutputParser)

## Objective
Build a text transformation pipeline using a language model, custom prompts, and `StrOutputParser`.

## Features
- Accepts a paragraph as input
- Generates:
  - A short summary (3–4 lines)
  - Detected tone (Formal / Casual / Technical)
  - Improved version of the paragraph
- Uses LangChain `PromptTemplate`
- Uses `StrOutputParser`
- Clean chaining using pipe (`|`) operator
- Output is plain text (no JSON)

## Tech Stack
- Python
- LangChain
- Ollama
- phi3 language model

## Setup Instructions

### 1. Create Virtual Environment
```powershell
python -m venv venv
2. Activate Virtual Environment
venv\Scripts\Activate.ps1
3. Install Dependencies
pip install -r requirements.txt
4. Ensure Ollama Is Running
Check using:

ollama list
If models are listed, Ollama is already running.
⚠️ Do NOT run ollama serve manually.

5. Run the Application
python main.py
Output
The application returns:

A concise summary of the input paragraph

The detected tone

An improved and refined version of the paragraph
All outputs are returned as plain text.