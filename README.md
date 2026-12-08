# LangChain Project — Tableau Q&A Chatbot with Google Gemini

A Jupyter Notebook project that uses LangChain and Google Gemini to answer Tableau course questions. It loads the `Introduction_to_Tableau.pdf` course material, splits it into lecture-aware chunks, stores embeddings in a local Chroma vector database, and retrieves relevant context for Gemini-generated answers.

## Features

- Loads Tableau course content from a PDF with `PyPDFLoader`
- Splits text by Markdown headers and token limits
- Creates local embeddings with `sentence-transformers/all-MiniLM-L6-v2`
- Persists retrieved documents in Chroma
- Uses MMR retrieval to find relevant course context
- Answers questions through Google Gemini
- Streams responses through a LangChain runnable chain
- Includes the matching section and lecture in the answer prompt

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

The notebook is designed for a Python virtual environment. Install the packages used by the notebook:

```bash
python -m pip install jupyter python-dotenv pypdf
python -m pip install langchain langchain-community langchain-core langchain-text-splitters
python -m pip install langchain-google-genai langchain-huggingface langchain-chroma
python -m pip install sentence-transformers tiktoken
```

## Setup

1. Clone the repository:

```bash
git clone https://github.com/KodsZn/LangChain_Project_Gemini.git
cd LangChain_Project_Gemini
```

2. Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

3. Install Jupyter and the required packages:

```bash
python -m pip install jupyter python-dotenv pypdf
python -m pip install langchain langchain-community langchain-core langchain-text-splitters
python -m pip install langchain-google-genai langchain-huggingface langchain-chroma
python -m pip install sentence-transformers tiktoken
```

4. Create a `.env` file in the repository root:

```dotenv
GOOGLE_API_KEY=your_google_gemini_api_key
```

Never commit your `.env` file or API key to GitHub.

## Run the project

Start Jupyter from the repository root:

```bash
jupyter notebook
```

Open:

```text
tableau_chatbot_project/LangChain_Project_Gemini.ipynb
```

Run the cells in order. The notebook will:

1. Load `GOOGLE_API_KEY` from `.env`.
2. Read `Introduction_to_Tableau.pdf`.
3. Split the transcript into chunks.
4. Create a Chroma vector database at `intro-to-tableau/`.
5. Retrieve relevant course material for a Tableau question.
6. Ask Gemini to generate an answer grounded in the retrieved context.

## Gemini model

The notebook is written for Google's Gemini chat API, but model availability varies between accounts and API versions. Use a model supported by your Google AI API account, for example:

```python
chat = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0,
    google_api_key=my_api_key,
)
```

Replace `gemini-2.5-flash` if your account uses a different supported model name.

## Example question

The notebook demonstrates a retrieval chain with:

- Lecture: `Adding a custom calculation`
- Title: `Why are we using SUM here? It's unclear to me.`
- Body: `This question refers to calculating the GM%.`

The generated response should explain the calculation and identify the source section and lecture used for the answer.

## Before publishing

This repository is an educational notebook. Before distributing or deploying it, consider:

- Adding a `requirements.txt` or `pyproject.toml` with pinned dependency versions
- Removing committed notebook outputs and API placeholders
- Adding a `.gitignore` for `.env`, `.venv/`, caches, and notebook checkpoints
- Not committing generated Chroma data or local database state
- Re-running every notebook cell from a clean environment
- Verifying the selected Gemini model name

## License

No license is currently specified. Add a license file before reusing or distributing this project outside personal use.
