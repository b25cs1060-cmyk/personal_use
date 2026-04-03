import os
from dotenv import load_dotenv
from pinecone import Pinecone
from sentence_transformers import SentenceTransformer

load_dotenv()
PINECONE_KEY = os.getenv("PINECONE_API_KEY")


model = SentenceTransformer('all-MiniLM-L6-v2')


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

pc = Pinecone(api_key=PINECONE_KEY)

index = pc.Index("counsel-core-culture")
     },{
     "college":"Indian Institute of Technology Mandi   " ,
     "branch_change_rule":"No Branch Change Option is available."
     }]



technical_culture=[{
    "college":"Indian Institue of Technology jodhpur",
    "tech_culture":"The technical culture at Indian Institute of Technology Jodhpur is steadily growing and is largely student-driven, with active participation in programming, robotics, electronics, and innovation-based activities. Technical clubs such as the Programming Club and ACM Student Chapter regularly organize coding contests, workshops, and hackathons that help students build strong problem-solving and development skills"},{
     "college":"Indian Institue of Technology Bombay",
    "tech_culture":"The technical culture at Indian Institute of Technology Bombay is widely regarded as one of the strongest in India, with a long-established ecosystem of student-led technical societies, competitive programming groups, robotics teams, and research communities. Students actively participate in national and international competitions such as ICPC, hackathons, and robotics contests, supported by highly active clubs like the Programming Club, Web and Coding Club, and the Electronics Club"

}]


campus_life=[{
    "college":"Indian Institue of Technology jodhpur",
    "campus_life":"The campus life at Indian Institute of Technology Jodhpur is known for being modern, peaceful, and community-oriented, as the institute operates from a large and newly developed residential campus near Jodhpur. Most academic buildings, hostels, sports facilities, and student activity centers are located within the same campus area, which encourages strong interaction among students and faculty."
},{  "college":"Indian Institue of Technology Bombay",
    "campus_life":"The campus life at Indian Institute of Technology Bombay is considered one of the most vibrant among Indian engineering institutes, with a large, green residential campus located in Mumbai and surrounded by natural areas like Powai Lake. The institute offers a highly active student ecosystem with numerous technical clubs, cultural societies, entrepreneurship cells, and sports facilities that remain active throughout the year."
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



def upload_technical_culture_data():
    vectors=[]
    for item in technical_culture:
        text=f"{item['college']} {item['tech_culture']}"
        embeddings=model.encode(text).tolist()

        vectors.append({
        "id": uuid.uuid4(),
        "embeddings": embeddings,
        "metadata":{
            "college":item['college'],
            "tech_culture":item['tech_culture'],
        }
    })
    index.upsert(vectors)



def campus_life_of_college():
    vectors=[]
    for item in campus_life:
        text=f"{item['college']} {item['campus_life']}"
        embeddings=model.encode(text).tolist()
        vectors.append({
            "id": uuid.uuid4(),
            "embeddings": embeddings,
            "metadata":{
                "college":item['college'],
                "campus_life":item['campus_life'],
            }
        })
        index.upsert(vectors)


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
