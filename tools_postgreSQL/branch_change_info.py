from sqlalchemy import and_
from tools_postgreSQL.mcp_server import mcp
from databases import finding_colleges,branch_change,seat_matrix
from models import SessionLocal

@mcp.tool()
def branch_change_info(college_name:str ,target_branch_name:str):
    """
       Returns branch change policy for a college.
       """
    db=SessionLocal()
    college=db.query(branch_change).filter(
        branch_change.college_name.ilike(f"%{college_name}%")

    ).first()
    permits_branch_change="Yes" if college.boolean else "No"
    if not college:
        return[{
            "status":"No_Results",
            "message":"This college is not found in our database , please try again",
        }]

    if permits_branch_change=="No":
        return[{
            "message":"This college no longer permits branch change!"
        }]

    if permits_branch_change=="Yes":
        return[{
            "minimum_cg":res.Min_cgpa,
        } for res in college]

if __name__ == "__main__":
    mcp.run()