from mcp.server.fastmcp import FastMCP

mcp = FastMCP("CounselAI")


import tools_postgreSQL.branch_change_info
import tools_postgreSQL.get_admission_chances
import tools_postgreSQL.get_colleges
import tools_postgreSQL.number_of_seats_reserved

import tools_pinecone.find_similar_college
import tools_pinecone.find_your_interests


if __name__ == "__main__":
    mcp.run(transport='stdio')