from sqlalchemy import Column, Integer, String, ForeignKey, Text, Enum
from app.db.base import Base
from sqlalchemy.orm import relationship
from app.schemas.project import TicketStatus



class Ticket(Base):
    __tablename__ = "Tickets"


    id = Column(Integer, primary_key = True)
    title = Column(String, nullable= False)
    description = Column(Text)
    status = Column(
        Enum(TicketStatus, name = "ticket_status"),
        default=TicketStatus.TODO,
        nullable=False
    )
    priority = Column(String, default="Easy")


    project_id = Column(Integer, ForeignKey("Projects.id", ondelete="CASCADE"))
    assignee_id = Column(Integer, ForeignKey("usersData.id", ondelete="SET NULL"))

    project = relationship("Project", back_populates = "tickets")
    assignee = relationship("User", back_populates="assigned_tickets")
    comments = relationship("Comments", back_populates="ticket", cascade="all, delete-orphan")