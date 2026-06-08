from sqlalchemy import Column, Integer, String
from core.database import Base
# from core.database import
class User(Base):
    __tablename__="users"
    
    id=Column(Integer, primary_key=True, index=True)
    name=Column(Integer, nullable=False)
    email=Column(String, unique=True, nullable=False)