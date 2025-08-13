# sql_models.py
from typing import List, Optional
from sqlmodel import SQLModel, Field, Relationship, photo
	
class User(SQLModel, table=True):
	id: Optional[int] = Field(default=None, primary_key=True)
	username: str = Field(unique=True, index=True)
	hashed_password: str
	photo: List["Photo"] = Relationship(back_populates="owner")
    
	
class Photo(SQLModel, table=True):
	id: Optional[int] = Field(default=None, primary_key=True)
	filename: str
	description: Optional[str] = None
	owner_id: int = Field(foreign_key="user.id")
	owner: Optional[User] = Relationship(back_populates="photos")
