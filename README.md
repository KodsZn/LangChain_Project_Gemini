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

## Demo screenshots

### Grounded answer with source citations

![Grounded answer demo](demo_grounded_answer.png)

### Anti-hallucination guardrail

![Out-of-scope guardrail demo](Anti-Hallucination_Guardrail.png)

## Repository structure

```text
.
├── README.md
├── requirements.txt
├── LICENSE
├── demo_grounded_answer.png
├── Anti-Hallucination_Guardrail.png
├── tests/
│   └── test_app.py
├── .github/
│   └── workflows/
│       └── ci.yml
└── tableau_chatbot_project/
    ├── Introduction_to_Tableau.pdf
    ├── LangChain_Project_Gemini.ipynb
    └── app.py
```

The notebook and Streamlit app create `tableau_chatbot_project/chroma_db/` when the vector index is built. This generated directory is excluded from Git.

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

The model setting is optional. The notebook and app use `gemini-2.5-flash` by default. Use a model available to your Google AI API account if needed.

## Usage

### 1. Build the vector index (Jupyter Notebook)

From the repository root, launch Jupyter:

```bash
jupyter notebook
```

Open `tableau_chatbot_project/LangChain_Project_Gemini.ipynb`, select the kernel from `.venv`, and run the cells from top to bottom. The first run downloads the embedding model and creates `tableau_chatbot_project/chroma_db/`.

If you change the PDF and want to rebuild the index, stop the notebook and delete `tableau_chatbot_project/chroma_db/`, then rerun the notebook.

### 2. Launch the Streamlit app

Build the vector index first, then start the web interface:

```bash
streamlit run tableau_chatbot_project/app.py
```

Open the local URL shown in the terminal (usually http://localhost:8501), enter a Tableau question, and expand **Retrieved Source Pages** to inspect the PDF pages used for grounding.

For Streamlit Community Cloud, configure `GOOGLE_API_KEY` and optional `GEMINI_MODEL` as secrets. Deploying a fresh vector index on startup is recommended because `chroma_db/` is intentionally excluded from Git.

## Example questions

**In-scope:** "Why do we use SUM when calculating GM%?" — Retrieves passages from the custom calculation lecture and cites the source pages.

**Out-of-scope guardrail:** "How do I configure Kubernetes clusters?" — The assistant should explain that the supplied course material does not support an answer.

## Certificate

I earned a **Certificate of Achievement** after completing DataCamp's *Build Chat Applications with OpenAI and LangChain* course. The certificate is for course completion; this repository showcases my adaptation to Google Gemini and RAG application development.

**Certification link:** https://learn.365datascience.com/c/07a05d50f1/

## Known scope and next steps

This is a learning prototype, not a production chatbot. It includes a Jupyter indexing pipeline and a single-turn Streamlit Q&A interface, without an automated retrieval benchmark.

Possible improvements include automated ingestion, conversation history, configurable retrieval settings, retrieval evaluation, and user feedback for ranking improvements.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
