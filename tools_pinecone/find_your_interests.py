from tools_pinecone.embeddings import model, index
from mcp_server import mcp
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


if __name__ == "__main__":
    mcp.run()
