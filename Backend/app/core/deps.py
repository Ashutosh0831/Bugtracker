from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.db.session import sessionLocal
from app.model.user import User, Project
from app.model.project_member import ProjectMember
from app.core.jwt import decode_token
from app.model.tickets import Ticket
from app.model.comments import Comments

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_current_user(
        token : str = Depends(oauth2_scheme),
        db: Session = Depends(get_db)
):
    payload = decode_token(token)

    if not payload or "sub" not in payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid Token",
        )
    
    user = db.query(User).filter(User.id == payload["sub"]).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found"
        )
    
    return user


def require_project_owner(
        project_id : int,
        db: Session = Depends(get_db),
        current_user : User = Depends(get_current_user),
):
    project = db.query(Project).filter(Project.id == project_id).first()

    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail = "Project not found",
        )
    
    if project.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only project owner can perform this action",
        )
    
    return project


def require_project_member(
        project_id : int,
        db: Session = Depends(get_db),
        current_user : User = Depends(get_current_user)
):
    member = (
        db.query(ProjectMember).filter(
            ProjectMember.project_id == project_id,
            ProjectMember.user_id == current_user.id
        ).first()
    )

    if not member:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User is not a project member",
        )
    
    return member



def require_project_member_for_ticket(
        ticket_id : int,
        db: Session = Depends(get_db),
        current_user = Depends(get_current_user)
):
    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()

    if not ticket:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail = "Ticket not found",
        )
    
    member = (
        db.query(ProjectMember).filter(
            ProjectMember.project_id == ticket.project_id,
            ProjectMember.user_id == current_user.id
        ).first()
    )

    if not member:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail  = " Not a project member"
        )
    
    return ticket


def require_comment_owner_or_project_owner(
        comment_id : int,
        db:Session = Depends(get_db),
        current_user = Depends(get_current_user)
):
    comment = (
        db.query(Comments).filter(Comments.id == comment_id).first()
    )

    if not comment:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail = "Comment not found"
        )
    
    project = (
        db.query(Project).filter(Project.id == comment.ticket.project_id)
        .first()
    )

    if not project:

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Project not found for comment",
        )
    
    if(
        comment.created_by != current_user.id and project.owner_id != current_user.id
    ):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not allowed to delete this comment",
        )
    
    return comment