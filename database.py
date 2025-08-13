# database.py
from sqlmodel import create_engine, Session
	
sqlite_file_name = "database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"
	
engine = create_engine(sqlite_url, echo=True)
	
def create_db_and_tables():
	from sqlmodel import SQLModel
	SQLModel.metadata.create_all(engine)
	
def get_db():
	with Session(engine) as session:
	    yield session
