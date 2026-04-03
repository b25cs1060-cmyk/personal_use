import pandas as pd
from models import SessionLocal, engine
from databases import Base, finding_colleges, seat_matrix, college_stats

# 1. Create the tables if they don't exist yet
print("Creating database tables...")
Base.metadata.create_all(bind=engine)
def safe_int(value):
    try:
        # This converts "650.1" -> 650.1 -> 650
        return int(float(value))
    except (ValueError, TypeError):
        # If it's a weird word like "123P", safely return 0
        return 0

def seed_database():
    db = SessionLocal()
    
    try:
        
        print("Ingesting JoSAA Ranks...")
        ranks_df = pd.read_csv('dataset/josaa_ranks.csv') 
        for _, row in ranks_df.iterrows():
            record = finding_colleges(
                college_name=row['college_name'],
                branch=row['branch'],
                category=row['category'],
                gender=row['gender'],
                opening_rank=safe_int(row['opening_rank']),
                closing_rank=safe_int(row['closing_rank']),
                round=row.get('round', 6), 
                year_data=row['year'],
                nirf=row.get('nirf', 0)
            )
            db.add(record)
            
        
        print("Ingesting Seat Matrix...")
        seats_df = pd.read_csv('dataset/seat_matrix.csv')
        for _, row in seats_df.iterrows():
            seat_record = seat_matrix(
                college_name=row['college_name'],
                branch=row['branch'],
                category=row['category'],
                gender=row['gender'],
                year_data=row['year'],
                number_of_seats=row['number_of_seats']
            )
            db.add(seat_record)

        
        print("Ingesting College Stats (Fees/Placements/Food)...")
        stats_df = pd.read_csv('dataset/fees_placements.csv')
        for _, row in stats_df.iterrows():
            stat_record = college_stats(
                college_name=row['college_name'],
                branch=row['branch'],
                fee_4_years_lakhs=row['fee_4_years_lakhs'],
                median_placement_lakhs=row['median_placement_lakhs'],
                highest_placement_lakhs=0.0,
                food_rating=str(row.get('food_rating', 'N/A'))
            )
            db.add(stat_record)
            
        
        db.commit()
        print("PostgreSQL Ingestion Complete! All data is saved.")
        
    except Exception as e:
        db.rollback()
        print(f"Error during ingestion: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()