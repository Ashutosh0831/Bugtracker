from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.db.base import Base



class User(Base):
    __tablename__ = "usersData"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, index= True)
    email = Column(String, index=True, unique=True, nullable=False)
    hash_password = Column(String, nullable=False)
    role = Column(String, default="Developer")
    is_active = Column(Integer, default=1)
    created_at = Column(DateTime(timezone=True), server_default = func.now())

    owned_projects = relationship("Project", back_populates = "owner")
    project_memberships = relationship("ProjectMember", back_populates="user")
    assigned_tickets = relationship("Ticket", back_populates="assignee")




class Project(Base):
    __tablename__ = "Projects"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable = False)
    key = Column(String(10), unique=True, nullable=False)
    owner_id = Column(Integer, ForeignKey("usersData.id"), nullable = False)

    owner = relationship("User", back_populates="owned_projects")
    members = relationship("ProjectMember", back_populates="project", cascade = "all, delete-orphan")
    tickets = relationship("Ticket", back_populates="project")

