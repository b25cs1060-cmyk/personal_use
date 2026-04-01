import os
from dotenv import load_dotenv
from pinecone import Pinecone
from sentence_transformers import SentenceTransformer

load_dotenv()
PINECONE_KEY = os.getenv("PINECONE_API_KEY")


model = SentenceTransformer('all-MiniLM-L6-v2')


pc = Pinecone(api_key=PINECONE_KEY)

index = pc.Index("counsel-core-culture")