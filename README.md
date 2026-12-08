# Tableau Q&A Chatbot with LangChain and Google Gemini

An educational **retrieval-augmented generation (RAG)** chatbot for asking questions about Tableau course material. It loads a PDF, chunks the text, creates local sentence-transformer embeddings, stores them in Chroma, retrieves relevant passages, and sends the retrieved context to Google Gemini for a grounded answer.

> **Portfolio project:** Completed while following DataCamp's *Build Chat Applications with OpenAI and LangChain* course. The course uses OpenAI; I adapted the chatbot to Google Gemini because it was freely accessible and suitable for experimenting with LangChain RAG patterns.

## What it demonstrates

- PDF document loading and text chunking
- Local semantic embeddings with `sentence-transformers/all-MiniLM-L6-v2`
- Persistent vector storage and MMR retrieval with Chroma
- Prompting an LLM to answer from retrieved context and be transparent when context is insufficient
- LangChain orchestration with Google Gemini
- Source/page references in the notebook's answer workflow

**Domain:** Generative AI / LLM application development, especially RAG, document question answering, semantic search, and LangChain. Tableau is the example subject domain.

## Screenshots

### Streamlit chatbot interface

![Streamlit chatbot interface](<Capture d'écran 2026-12-08 183529.png>)

### Chatbot question and answer example

![Chatbot question and answer example](<Capture d'écran 2026-12-08 183631.png>)

### Project workflow overview

![Project workflow overview](hulciation.png)

## Repository structure

```text
.
├── README.md
├── requirements.txt
├── Capture d'écran 2026-12-08 183529.png
├── Capture d'écran 2026-12-08 183631.png
├── hulciation.png
└── tableau_chatbot_project/
    ├── Introduction_to_Tableau.pdf
    └── LangChain_Project_Gemini.ipynb
```

The notebook creates a local `chroma_db/` directory on first run. It is generated data and is excluded from Git.

## Requirements

- Python 3.10 or newer
- A Google Gemini API key with API access/quota
- Internet access for the Gemini API and the initial download of the local embedding model

## Setup

Commands below assume macOS/Linux. Windows PowerShell activation is shown afterward.

```bash
git clone https://github.com/KodsZn/LangChain_Project_Gemini.git
cd LangChain_Project_Gemini
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

On Windows PowerShell, activate the environment with:

```powershell
.venv\Scripts\Activate.ps1
```

Create a `.env` file in the repository root (the same directory as this README):

```dotenv
GOOGLE_API_KEY=replace_with_your_own_key
GEMINI_MODEL=gemini-2.5-flash
```

The model setting is optional; the notebook uses `gemini-2.5-flash` by default. Change it to a model currently available to your Google AI API account if needed. Model availability and free-tier quotas can change, so confirm with Google AI Studio before deploying.

## Usage

**1. Build the vector index (Jupyter Notebook)**

From the repository root, launch Jupyter:

```bash
jupyter notebook
```

Open `tableau_chatbot_project/LangChain_Project_Gemini.ipynb`, choose the kernel from `.venv`, and run cells from top to bottom. On first run, the embedding model downloads and the notebook builds the local Chroma vector index.

If you change the PDF and want a clean index, stop the notebook, delete `tableau_chatbot_project/chroma_db/`, then rerun the notebook.

**2. Launch the interactive web app (Streamlit)**

Once `chroma_db/` has been created by the notebook, start the Streamlit web interface:

```bash
streamlit run tableau_chatbot_project/app.py
```

Open the local URL displayed in your terminal (typically http://localhost:8501), type a question into the input box, and expand Retrieved Source Pages beneath the answer to inspect the exact PDF pages used for grounding.

(Optional) To deploy on Streamlit Community Cloud, include `chroma_db/` in your repository and add `GOOGLE_API_KEY` and `GEMINI_MODEL` in your app's Secrets settings rather than committing `.env`.

## Example question

**In-scope:** "Why do we use SUM when calculating GM%?" — Retrieves passages from the custom calculation lecture and cites the exact source pages.

**Out-of-scope (guardrail check):** "How do I configure Kubernetes clusters?" — Demonstrates that the assistant declines to invent answers when the course PDF does not cover a topic.

## Certificate

I earned a **Certificate of Achievement** after completing DataCamp's *Build Chat Applications with OpenAI and LangChain* course. The certificate is for course completion; this repository showcases my own adaptation to Google Gemini and RAG application development.

***Certification Link:*** https://learn.365datascience.com/c/07a05d50f1/

## Known scope and next steps

This is a learning prototype, not a production chatbot. It includes a Jupyter indexing pipeline and a single-turn Streamlit Q&A interface, without automated unit tests or a retrieval evaluation benchmark.

Possible improvements include automated ingestion, a richer conversation history, configurable retrieval settings, retrieval evaluation, and user feedback for iterative ranking improvements.

## License

No license is currently specified. Add a license before reusing or distributing this project outside personal use.
