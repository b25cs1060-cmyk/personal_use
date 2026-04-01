from sqlalchemy import Column, Integer, Text, String, DateTime ,Boolean,Float,ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class finding_colleges(Base):
    __tablename__ = 'counsel_core.college'
    id = Column(Integer, primary_key=True)
    opening_rank=Column(Integer ,nullable=False)
    closing_rank=Column(Integer ,nullable=False)
    gender=Column(String ,nullable=False)
    year_data=Column(Integer ,nullable=False)
    round=Column(Integer ,nullable=False)
    college_name=Column(String ,nullable=False)
    branch=Column(String ,nullable=False)
    category=Column(String ,nullable=False)
    nirf=Column(Integer ,nullable=False)

class branch_change(Base):
    __tablename__ = 'counsel_core.branch_change'
    id = Column(Integer, primary_key=True) # <-- This was missing!
    college_name = Column(String, nullable=False)
    boolean=Column(Boolean,nullable=False)
    target_branch=Column(String,nullable=False)
    current_branch=Column(String,nullable=False)
    Min_cgpa=Column(Float,nullable=False)

class seat_matrix(Base):
    __tablename__ = 'counsel_core.seat_matrix'
    id = Column(Integer, primary_key=True) # <-- This was also missing!
    gender = Column(String, nullable=False)
    year_data = Column(Integer, nullable=False)
    college_name = Column(String, nullable=False)
    branch = Column(String, nullable=False)
    category = Column(String, nullable=False)
    number_of_seats = Column(Integer, nullable=False)


class college_stats(Base):
    __tablename__ = 'counsel_core_college_stats'
    id = Column(Integer, primary_key=True)
    college_name = Column(String, nullable=False)
    branch = Column(String, nullable=False)
    fee_4_years_lakhs = Column(Float, nullable=False)
    median_placement_lakhs = Column(Float, nullable=False)
    highest_placement_lakhs = Column(Float, nullable=True)
    food_rating = Column(String, nullable=True)