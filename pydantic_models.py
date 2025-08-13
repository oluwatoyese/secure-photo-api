	# pydantic_models.py
from typing import Optional
	
from sqlmodel import SQLModel
	
class UserCreate(SQLModel):
	username: str
	password: str
	
class UserLogin(SQLModel):
	username: str
	password: str
	
class Token(SQLModel):
	access_token: str
	token_type: str
	
class TokenData(SQLModel):
	username: Optional[str] = None
	
