from sqlalchemy import create_engine
#this is used to establish a relationship between the database and the python file
from sqlalchemy.orm import sessionmaker
#this session isa temporary conversation with the database
from dotenv import load_dotenv
#for the purpose of loading the url
import os

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)
