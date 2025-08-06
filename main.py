
import os
from dotenv import load_dotenv
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain.vectorstores import FAISS
#from langchain_community.embeddings import o


load_dotenv()
os.environ["HF_TOKEN"] = os.getenv("HF_TOKEN")

data = TextLoader("file.txt")

documents = data.load()
text_splitter = RecursiveCharacterTextSplitter(chunk_size=300,chunk_overlap=30)
docs = text_splitter.split_documents(documents)


embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
db=FAISS.from_documents(docs,embeddings)
query= "what are the components in langchain?"
#query_results=db.similarity_search(query)

retriever = db.as_retriever()
query_results = retriever.invoke(query)
print(query_results)
# query_results = embeddings.embed_query("")
# doc_results = embeddings.embed_documents(docs)