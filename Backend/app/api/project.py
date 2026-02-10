from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import sessionLocal
from app.model import user
from app.model.user import Project, User
from app.model.tickets import Ticket
from app.schemas.project import CreateProject, CreateTicket, TicketStatus
from app.core.deps import require_project_owner, get_current_user
from app.model.project_member import ProjectMember


router = APIRouter(prefix="/project", tags=["Project"]) 

def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()

    
@router.post("/")
def create_project(project : CreateProject , 
                   current_user : User = Depends(get_current_user),
                   db:Session = Depends(get_db)):
    new_poject = Project(
        name = project.name,
        key = project.key,
        owner_id = current_user.id
    )

    db.add(new_poject)
    db.commit()
    db.refresh(new_poject)
    return new_poject


@router.post("/{project_id}/members")
def add_project_member(
    project_id : int,
    user_id : int,
    db:Session = Depends(get_db),
):
    member = ProjectMember(
        project_id = project_id,
        user_id = user_id
    )

    db.add(member)
    db.commit()
    return {
        "message" : "Member added"
    }


@router.get("/")
def get_project(db:Session = Depends(get_db)):
    return db.query(user.Project).all()
    


@router.get("/{id}")
def project_by_id(id : int , db: Session = Depends(get_db)):
    project = (
        db.query(user.Project).filter(user.Project.id == id).first()
    )

    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project



@router.post("/{project_id}/ticket")

def create_ticket(
    project_id : int,
    ticket : CreateTicket,
    db : Session = Depends(get_db),
    current_user : User = Depends(get_current_user)
):
    new_ticket = Ticket(
        title = ticket.title,
        description = ticket.description,
        project_id = project_id,
        status = TicketStatus.TODO
    )

    db.add(new_ticket)
    db.commit()
    db.refresh(new_ticket)
    return new_ticket


@router.get("/{id}/issues")
def get_tickets(id : int, db : Session = Depends(get_db) ):
    return db.query(Ticket).filter(Ticket.id == id).all()


@router.patch("/tickets/{id}/status")
def update_satuts(id : int, Status : TicketStatus , db : Session = Depends(get_db)):
    ticket = db.query(Ticket).filter(Ticket.id == id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    
    ticket.status = Status.status

    db.commit()
    db.refresh(ticket)
    return ticket
    