from sqlalchemy import Column, Integer, String
from app.db.database import Base

class UserModel(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    username = Column(String(255), nullable=False, unique=True, index=True)
    hashed_password = Column(String(100), nullable=True)