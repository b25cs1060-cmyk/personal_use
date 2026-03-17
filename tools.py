from sqlalchemy import and_
from mcp_server import mcp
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



@mcp.tool()
def get_admission_chances(rank: int, gender: str, category_name: str, college_name: str, branch_name: str):
    """
       Predicts admission probability based on past closing ranks.
       """
    db = SessionLocal()
    try:

        target = db.query(finding_colleges).filter(and_(
            finding_colleges.college_name.ilike(f"%{college_name}%"),
            finding_colleges.branch.ilike(f"%{branch_name}%"),
            finding_colleges.gender == gender,
            finding_colleges.category == category_name
        )).order_by(finding_colleges.year.desc()).first()

        if not target:
            return {"status": "Data Missing", "message": "No historical data found for this specific combination."}

        diff_pct = ((target.closing_rank - rank) / target.closing_rank) * 100
        if diff_pct >= 15:
            status = "Safety (High Probability)"
        elif 5 <= diff_pct < 15:
            status = "Match (Moderate Probability)"
        elif -5 <= diff_pct < 5:
            status = "Dream (Low Probability / Risky)"
        else:
            status = "Unlikely"

        return {
            "probability_status": status
        }
    finally:
        db.close()



if __name__ == "__main__":
    mcp.run()
