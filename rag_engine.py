import os
from dotenv import load_dotenv
from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import FAISS
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

def process_invoice(pdf_path):

    loader = PyPDFLoader(pdf_path)
    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
    chunks = splitter.split_documents(docs)

    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/embedding-001",
        google_api_key=api_key
    )

    db = FAISS.from_documents(chunks, embeddings)
    retriever = db.as_retriever()

    llm = ChatGoogleGenerativeAI(
        model="gemini-pro",
        google_api_key=api_key
    )

    query = "Extract invoice details: amount, due date, client, invoice number"

    docs = retriever.get_relevant_documents(query)
    context = "\n".join([d.page_content for d in docs])

    prompt = f"""
    Extract structured invoice information.

    Return JSON ONLY:
    {{
      "invoice_number": "",
      "client": "",
      "amount": "",
      "due_date": "",
      "risk": "LOW/MEDIUM/HIGH"
    }}

    Context:
    {context}
    """

    response = llm.invoke(prompt)

    return response.content
