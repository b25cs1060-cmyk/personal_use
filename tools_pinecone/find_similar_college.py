from tools_pinecone.embeddings import model, index
from mcp_server import mcp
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