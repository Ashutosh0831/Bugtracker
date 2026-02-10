from sqlalchemy import Column, Integer, Text, ForeignKey, TIMESTAMP,DateTime
from app.db.base import Base
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func




class Comments(Base):

    __tablename__ = "Comments"

    id = Column(Integer, primary_key=True)
    ticket_id = Column(Integer, ForeignKey("Tickets.id" , ondelete="CASCADE"))
    created_by = Column(Integer, ForeignKey("usersData.id", ondelete="RESTRICT"))
    content = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone = True), server_default=func.now())

    ticket = relationship("Ticket", back_populates="comments")
    creator = relationship("User")



    