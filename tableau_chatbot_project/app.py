try:
    __import__('pysqlite3')
    import sys
    sys.modules['sqlite3'] = sys.modules.pop('pysqlite3')
except ImportError:
    pass

import os
from pathlib import Path
import streamlit as st
from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_huggingface import HuggingFaceEmbeddings

load_dotenv()
load_dotenv(Path('..') / '.env')

def get_config(key: str, default: str | None = None) -> str | None:
    try:
        if key in st.secrets:
            return st.secrets[key]
    except Exception:
        pass
    return os.getenv(key, default)

api_key = get_config('GOOGLE_API_KEY')
model_name = get_config('GEMINI_MODEL', 'gemini-3.5-flash-lite')
st.title('Tableau Course Q&A Assistant')

@st.cache_resource
def load_chain():
    embeddings = HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')
    vectorstore = Chroma(
        collection_name='tableau_course',
        embedding_function=embeddings,
        persist_directory=str(Path(__file__).parent / 'chroma_db'),
    )
    retriever = vectorstore.as_retriever(search_type='mmr', search_kwargs={'k': 5, 'fetch_k': 20})
    chat = ChatGoogleGenerativeAI(model=model_name, google_api_key=api_key)
    prompt = ChatPromptTemplate.from_messages([
        ('system', 'You are a helpful Tableau course assistant. Answer using only the supplied context. '
                   'If the context does not support an answer, say so plainly. Do not make up course details.'),
        ('human', 'Question: {question}\n\nCourse context:\n{context}'),
    ])
    return retriever, prompt | chat | StrOutputParser()

retriever, qa_chain = load_chain()

question = st.text_input('Ask a question about the Tableau course:', placeholder='e.g., Why do we use SUM when calculating GM%?')

if question:
    with st.spinner('Searching course notes...'):
        docs = retriever.invoke(question)
        context = '\n\n---\n\n'.join(
            f"Page {d.metadata.get('page', 0) + 1}: {d.page_content}" for d in docs
        )
        answer = qa_chain.invoke({'question': question, 'context': context})

    st.markdown('### Answer')
    st.write(answer)

    with st.expander('Retrieved Source Pages'):
        for d in docs:
            st.write(f"- **Introduction_to_Tableau.pdf**, page {d.metadata.get('page', 0) + 1}")