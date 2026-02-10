from sqlalchemy import Column, String, Integer, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from app.db.base import Base


class ProjectMember(Base):
    __tablename__ = "ProjectMembers"

    id = Column(Integer, primary_key=True)
    project_id = Column(Integer, ForeignKey("Projects.id", ondelete="CASCADE"))
    user_id = Column(Integer, ForeignKey("usersData.id", ondelete="CASCADE"))


    __table_args__ = (
        UniqueConstraint("project_id", "user_id", name= "uq_project_user"),
    )


    project = relationship("Project", back_populates="members")
    user = relationship("User", back_populates="project_memberships")