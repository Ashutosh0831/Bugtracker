from pydantic import BaseModel
from enum import Enum
from typing import Optional



class CreateProject(BaseModel):
    name : str
    key : str


class ProjectResponse(BaseModel):
    id : int
    name : str
    key : str
    owner_id : int

    class Config:
        from_attributes = True
    
class CreateTicket(BaseModel):
    title : str
    description : Optional[str] = None
    assignee_id : Optional[int] = None



class TicketStatus(str, Enum):
    TODO = "TODO"
    IN_PROGRESS = "IN_PROGRESS"
    REVIEW = "REVIEW"
    DONE = "DONE"


class TicketOut(BaseModel):

    id:int
    title:str
    description : Optional[str]
    status: TicketStatus
    assignee_id : Optional[int]

    class config:
        from_attributes = True