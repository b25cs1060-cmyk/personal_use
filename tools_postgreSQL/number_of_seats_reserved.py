from sqlalchemy import and_
from tools_postgreSQL.mcp_server import mcp
from databases import finding_colleges,branch_change,seat_matrix
from models import SessionLocal


@mcp.tool()
def number_of_seats_reserved( gender:str ,year:int ,category_name:str ,college_name:str,branch_name:str):
    """
       Returns number of seats available for a given category and branch.
       """
    db=SessionLocal()
    results=db.query(seat_matrix).filter(and_(
        seat_matrix.college_name == category_name,
        seat_matrix.year == year,
        seat_matrix.category==category_name,
        seat_matrix.gender == gender,
        seat_matrix.branch == branch_name,
   ))

    if not results:
        return[{
            "status":"No_Results",
            "message":"No seats reserved , please try again",
        }]
    return [{
        "number_of_seats":res.number_of_seats
    }for res in results]


if __name__ == "__main__":
    mcp.run()