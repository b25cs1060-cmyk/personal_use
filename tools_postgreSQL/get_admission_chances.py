from sqlalchemy import and_
from tools_postgreSQL.mcp_server import mcp
from databases import finding_colleges,branch_change,seat_matrix
from models import SessionLocal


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
