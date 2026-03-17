from sentence_transformers import SentenceTransformer
import pinecone
import uuid

from databases import branch_change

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

branch_change_data=[{
    "college":"Indian Institute of Technology Bhubaneswar " ,
     "branch_change_rule":"Starting from the Academic Session 2024-25, there is no provision to change academic branch for any of the B.Tech. programmes. However, there is a provision for a B.Tech. student to choose an M.Tech. Programme  within the concerned discipline after completion of 3rd year (sliding mode).  The modalities are similar to a 5-year B.Tech.-M.Tech. dual degree programme.  "


     },{
     "college":"Indian Institute of Technology Mandi   " ,
     "branch_change_rule":"No Branch Change Option is available."
     }]


def upload_course_data():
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

upload_course_data()

def upload_branch_change_data():
    vectors=[]

    for item in branch_change_data:
        text=f"{item['college']} {item['branch_change_rule']}"
        embeddings=model.encode(text).tolist()

        vectors.append({
            "id": uuid.uuid4(),
            "embeddings": embeddings,
            "metadata":{
                "college":item['college'],
                "branch_change_rule":item['branch_change_rule'],
            }
        })
        index.upsert(vectors)

upload_branch_change_data()