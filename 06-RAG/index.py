from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore

pdf_path = Path(__file__).parent / "Beginning Nodejs.pdf"

#Load this file in python program
loader = PyPDFLoader(file_path=pdf_path)
docs = loader.load()

# We need to split this document into chunks
text_spliter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=400) # Overlap is help our agent the understand the little bit of privious chunks
chunks = text_spliter.split_documents(docs)

# Vector embeddings 
embedding_model = OpenAIEmbeddings(
     model="text-embedding-3-large")

# Store the embedded model into our vector db
vector_store = QdrantVectorStore.from_documents(
    documents=chunks,
    embedding=embedding_model,
    url="http://localhost:6333",
    collection_name="learning rag"
)

print("indexing of documents done...")

