# Tableau Q&A Chatbot with LangChain and Google Gemini

An educational retrieval-augmented generation (RAG) chatbot that answers questions about Tableau course material. The notebook loads a course PDF, splits it into chunks, embeds the content locally, retrieves relevant passages from Chroma, and sends the question and context to Google Gemini through LangChain.

## Project background

This project was completed while following DataCamp's **Build Chat Applications with OpenAI and LangChain** course. The course instruction used OpenAI; this version adapts the project to Google Gemini because a free API option was available to me. The implementation and provider choice are my adaptation, not an official DataCamp release or endorsement.

## Domain

**Generative AI / LLM application development**, specifically **RAG**, document question answering, semantic search, prompt construction, and LangChain orchestration. The example knowledge domain is Tableau instruction.

## Features

- Loads Tableau course content from a PDF with `PyPDFLoader`
- Splits text by Markdown headers and token limits
- Creates local embeddings with `sentence-transformers/all-MiniLM-L6-v2`
- Persists retrieved documents in Chroma
- Uses maximal marginal relevance (MMR) retrieval to find course context
- Answers questions through Google Gemini
- Streams responses through a LangChain runnable chain
- Prompts the model to identify the relevant section and lecture

## Project structure

```text
.
└── tableau_chatbot_project/
    ├── Introduction_to_Tableau.pdf
    ├── LangChain_Project_Gemini.ipynb
    └── intro-to-tableau/
        ├── chroma.sqlite3
        └── 290c9e68-de55-4f07-8df4-b91eb6ad1dd8/
```

## Requirements

- Python 3.10+
- Jupyter Notebook or JupyterLab
- A Google Gemini API key

Install the packages used by the notebook:

```bash
python -m pip install jupyter python-dotenv pypdf tiktoken
python -m pip install langchain langchain-community langchain-core langchain-text-splitters
python -m pip install langchain-google-genai langchain-huggingface langchain-chroma sentence-transformers
```

For reproducible setup, dependency versions should be pinned in a `requirements.txt` or `pyproject.toml` (not yet included).

## Setup

1. Clone the repository and create a virtual environment:

```bash
git clone https://github.com/KodsZn/LangChain_Project_Gemini.git
cd LangChain_Project_Gemini
python -m venv .venv
source .venv/bin/activate
```

On Windows, activate the environment with:

```powershell
.venv\Scripts\activate
```

2. Install the dependencies listed above.

3. Create a `.env` file in the repository root:

```dotenv
GOOGLE_API_KEY=your_google_gemini_api_key
```

Never commit `.env` or your API key. The notebook also has a cell assigning the literal placeholder `your-api-key-here` to `GOOGLE_API_KEY`. Remove or skip that cell when using `.env`; otherwise it can replace the key loaded from the environment.

## Run the notebook

Start Jupyter from the project directory so the PDF path used by the notebook resolves correctly:

```bash
cd tableau_chatbot_project
jupyter notebook LangChain_Project_Gemini.ipynb
```

Run the cells in order, after removing or skipping the placeholder-key cell. The notebook loads `Introduction_to_Tableau.pdf`, splits and embeds its text, creates or writes the Chroma store under `intro-to-tableau/`, and retrieves relevant course material to ground Gemini's answer.

The notebook currently uses the model name `gemini-3.8-flash`. Model availability and names change; if the request fails, replace it with a Gemini model currently available to your API account.

## Example question

The notebook demonstrates a question about why `SUM` is used when calculating GM% in the lecture `Adding a custom calculation`. The retrieval prompt asks Gemini to answer from the supplied course context and name the source section and lecture.

## Current limitations and next steps

This is a learning project and prototype, not a production-ready chatbot. Before presenting it as a polished, reproducible project:

- Run the notebook from a clean environment and fix any execution-order or import errors (a saved PDF-loader cell currently has a `NameError` output).
- Verify the Gemini model name and API behavior.
- Remove the placeholder API-key assignment and clear stale notebook outputs.
- Add pinned dependencies and a `.gitignore` for `.env`, `.venv/`, caches, and notebook checkpoints.
- Consider generating the Chroma database during setup instead of committing generated database files.
- Add tests or a small interface if extending beyond the notebook demonstration.

## Certificate

I earned a **Certificate of Achievement** after completing DataCamp's **Build Chat Applications with OpenAI and LangChain** course. This repository demonstrates my adaptation of the course project to Google Gemini.

## License

No license is currently specified. Add a license before reusing or distributing this project outside personal use.
