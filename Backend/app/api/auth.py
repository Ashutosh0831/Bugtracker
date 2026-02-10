from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import sessionLocal
from app.model.user import User
from app.schemas.user import UserCreate, UserOut, UserLogin
from app.core.security import hash_password, verify_password
from app.core.jwt import create_access_token


router = APIRouter(prefix="/auth", tags=["Auth"])



def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/register", response_model=UserOut)
def register(user:UserCreate, db: Session = Depends(get_db)):
    if db.query(User).filter(User.email == user.email).first():
        raise HTTPException(status_code=400, detail="Email already registered")
    
    new_user = User(
        email = user.email,
        hash_password = hash_password(user.password),
        full_name = user.full_name
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user



@router.post("/login")
def login(data : UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == data.email).first()

    if not user or not verify_password(data.password, user.hash_password):
        raise HTTPException(status_code=401, detail="Invalid Credentials")
    

    token = create_access_token(user.id)

    return {
        "access_token" : token,
        "token_type" : "bearer"
    }




