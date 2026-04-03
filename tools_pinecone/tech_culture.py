from transformers.modeling_gguf_pytorch_utils import read_field
from embeddings import model,index
from mcp_server import mcp


@mcp.tool
def tech_culture(college_name: str):
    """
    Retrieves information regarding the technical culture, campus life,
    and student activities of a specific college.
    """
    refined_query = (
        f"Technical culture, engineering clubs, hackathons, coding societies, "
        f"and overall campus student life at {college_name}."
    )
    query_embeddings = model.encode(refined_query).tolist()
    response = index.query(
        vector=query_embeddings,
        include_metadata=True
    )
    results = []
    for item in response["matches"]:
        data = item["metadata"]
        score = item["score"]
        explanation = f'The campus life of the college {college_name} is as follows: {data.get("text", "")}'
        results.append(explanation)

    return "\n\n".join(results)


if __name__ == "__main__":
    mcp.run()