import json
import os
from dotenv import load_dotenv
from pinecone import Pinecone, ServerlessSpec
from sentence_transformers import SentenceTransformer


load_dotenv()
PINECONE_KEY = os.getenv("PINECONE_API_KEY")

if not PINECONE_KEY:
    raise ValueError("Missing PINECONE_API_KEY in .env file!")

print("Connecting to Pinecone...")
pc = Pinecone(api_key=PINECONE_KEY)


print("Loading local Embedding Model (this might take a few seconds)...")
model = SentenceTransformer('all-MiniLM-L6-v2')


index_name = "counsel-core-culture"


if index_name not in pc.list_indexes().names():
    print(f"Creating new Pinecone index: '{index_name}'...")
    pc.create_index(
        name=index_name,
        dimension=384, 
        metric='cosine',
        spec=ServerlessSpec(cloud='aws', region='us-east-1') 
    )

index = pc.Index(index_name)

def seed_vector_db():
    print("Reading College Culture JSON...")
    with open('dataset/college_culture.json', 'r') as f:
        culture_data = json.load(f)
        
    vectors_to_upsert = []
    
    print("Translating human text into mathematical vectors...")
    for i, item in enumerate(culture_data):
        
        text_chunk = f"College: {item['college']}. Focus: {item['data_type']}. Details: {item['text']}"
        
        
        embedding = model.encode(text_chunk).tolist()
        
        
        vectors_to_upsert.append({
            "id": f"culture_{i}",
            "values": embedding,
            "metadata": {
                "college": item['college'],
                "branch": item.get('branch', 'Overall'),
                "data_type": item['data_type'],
                "text": item['text']
            }
        })
        
    print(f"Pushing {len(vectors_to_upsert)} data blocks to the Pinecone cloud...")
    index.upsert(vectors=vectors_to_upsert)
    print("Pinecone Ingestion Complete! The AI has now learned the soft data.")

if __name__ == "__main__":
    seed_vector_db()