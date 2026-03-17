from sqlalchemy import and_
from tools_postgreSQL.mcp_server import mcp
from databases import finding_colleges,branch_change,seat_matrix
from models import SessionLocal


@mcp.tool()
def get_colleges(rank:int , gender:str ,year:int ,round_number:int ,category_name:str):
    """
       Returns colleges and branches available for a given rank and category.
       """
    db=SessionLocal()

    try:
      results=db.query(finding_colleges).filter(and_(
        finding_colleges.year == year,
        finding_colleges.gender == gender,
        finding_colleges.category==category_name,
        finding_colleges.round_number == round_number,
        finding_colleges.opening_rank<=rank,
        finding_colleges.closing_rank_rank >= rank,

    )).all()
      if not results:
          return[{
              "status":"No_Results",
              "message":"No college found in this range , please try again",
          }]
      return [
        {
            "college":res.college,
            "branch":res.branch,
            "nirf":res.nirf
        }
        for res in results
    ]
    finally:
     db.close()
if __name__ == "__main__":
    mcp.run()