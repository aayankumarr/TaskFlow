from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key = True, index = True)
    name  = Column(String(100),nullable = False)
    email = Column(String(150), unique =True, nullable = False)
    is_active = Column(Boolean, default= True)
    projects = relationship("Project", back_populates="owner")

   
class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key = True, index = False)
    name = Column(String(200), nullable = False)
    description = Column(String(500),nullable=True)
    is_active = Column(Boolean, default=True)
    owner_id = Column(Integer,ForeignKey("users.id"),nullable = False)
    owner = relationship("User", back_populates="projects")
