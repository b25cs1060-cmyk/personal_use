from embeddings import model,index
from mcp_server import mcp

def campus_life(college_name:str):
    refined_query="""
    """
    results=[]
    query_embeddings=model.encode(refined_query,convert_to_tensor=True)
    response=model.index(
        vectors=query_embeddings,
        include_metadata=True,
    )
    for item in response:
        data=item["metadata"]
        score=data["score"]
        explanation={
          f'The campus life of the college {college_name} is {data.get("text", "")}'
        }
        results.append(explanation)
    return "\n\n".join(results)
if __name__ == "__main__":
    mcp.run()

