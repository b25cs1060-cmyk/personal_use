from embeddings import model,index
from mcp_server import mcp

@mcp.tool()
def branch_change_rules(query:str):  #here , college name will be included in the query asked by the user
    query_embeddings= model.encode(query).tolist()
    response=index.query(
        vectors=query_embeddings,
        include_metadata=True,
    )
    result=[]
    for item in response:
        data=item["metadata"]

    explanation=({
        "college":data['college'],
        "rule":data['branch_change_rule'],

    })
    result.append(explanation)
    return "\n\n".join(result)
