from sentence_transformers import SentenceTransformer
import pinecone
import uuid

model=SentenceTransformer('all-MiniLM-L6-v2')
#toy data-set!!
pinecone.init(
    api_key="YOUR_API_KEY",
    environment="YOUR_ENV"
)
index=pinecone.Index('counselAI')
courses_data = [
    {
        "college": "IIIT Hyderabad",
        "branch": "CSE",
        "text": "Includes Machine Learning, Deep Learning, Artificial Intelligence, Data Science, strong coding focus"
    },
    {
        "college": "NIT Trichy",
        "branch": "CSE",
        "text": "Includes Data Structures, Algorithms, Operating Systems, some Machine Learning and AI"
    },
    {
        "college": "DTU Delhi",
        "branch": "ECE",
        "text": "Includes electronics, communication systems, signal processing, limited coding and AI exposure"
    },
    {
        "college": "BITS Pilani",
        "branch": "CSE",
        "text": "Includes flexible electives like AI, ML, systems, and software engineering"
    },
    {
        "college": "IIIT Allahabad",
        "branch": "IT",
        "text": "Strong coding culture with Data Science, Machine Learning, and competitive programming focus"
    }
]
def upload_data():
    vectors=[]
    for item in courses_data:
        text=f"{item['college']} {item['branch']} {item['text']}"
        embeddings=model.encode(text).tolist()

        vectors.append({
        "id": uuid.uuid4(),
        "embeddings": embeddings,
        "metadata":{
            "college":item['college'],
            "branch":item['branch'],
            "text":item['text'],
    }
    })
    index.upsert(vectors)   #stored vectors

upload_data()