import os

from dotenv import load_dotenv
from langchain_pinecone import PineconeVectorStore
from pinecone import Pinecone, ServerlessSpec

from src.helper import get_embeddings, load_pdf_file, text_split

load_dotenv()
INDEX = "medicure"

chunks = text_split(load_pdf_file("Data/"))
files = sorted({c.metadata["source"] for c in chunks})
print(f"{len(chunks)} chunks from:", *files, sep="\n")
if not chunks:
    raise SystemExit("No text found. Check the PDFs in Data/.")
if input("Upload? (y/n): ").lower() != "y":
    raise SystemExit("Cancelled.")

embeddings = get_embeddings()
pc = Pinecone(api_key=os.environ["PINECONE_API_KEY"])
if INDEX in pc.list_indexes().names():
    pc.delete_index(INDEX)  # remove the old copy, then rebuild

pc.create_index(name=INDEX, dimension=384, metric="cosine",
                spec=ServerlessSpec(cloud="aws", region="us-east-1"))
PineconeVectorStore.from_documents(chunks, embeddings, index_name=INDEX)
print("Done")