from sentence_transformers import SentenceTransformer
import pinecone
from mcp_server import mcp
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

@mcp.tool()
def find_your_interests(query:str , number_of_desired_results :int):
    """
       Finds colleges and branches matching a student's interests based on curriculum.
       """
    refined_query = f"""
        The student is interested in: {query}.
        Find engineering branches and colleges where the curriculum strongly focuses on these interests.
        Consider subjects, coursework, and specialization areas.
        """
    query_embeddings=model.encode(refined_query).tolist()

    responses=index.query(
        vectors=query_embeddings,
        top_k=number_of_desired_results,
        include_metadata=True
    )
    results=[]
    for items in responses:

            data=items["metadata"]
            score=items["score"]

            explanation = (
            f"{data['college']} - {data['branch']} (Match Score: {score})\n"
            f"Courses: {data['text']}"
    )

            results.append(explanation)
    return "\n\n".join(results)

@mcp.tool()
def find_similar_college(college_query:str ,number_of_desired_results :int):
    """
       Finds colleges with a curriculum similar to the given college and branch.
       """

    refined_query = f"""
        Find engineering colleges and branches with a curriculum similar to {college_query}.
        Focus on course structure, subjects, and academic focus areas.
        """

    query_embeddings=model.encode(refined_query).tolist()
    response=index.query(
        vectors=query_embeddings,
        top_k=number_of_desired_results,
        include_metadata=True
    )
    result=[]
    for items in response:
        data=items["metadata"]
        score=items["score"]

        if college_query.lower() in data["college"].lower():
            continue

        explanation = ({
            "college": data['college'],
            "branch": data['branch'],
            "text": data['text'],
            "score": score
        })

        result.append(explanation)

        if len(result) ==number_of_desired_results:
            break


    return "\n\n".join(result)

if __name__ == "__main__":
    mcp.run()

