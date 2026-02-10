from datetime import datetime, timedelta
from jose import jwt, JWTError
from fastapi import HTTPException, status


from app.core.config import JWT_SECRET, JWT_ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTE


def create_access_token(user_id : int):
    payload = {
        "sub" : str(user_id),
        "exp" : datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTE),
        "iat" : datetime.utcnow(),
        "type" : "access"
    }


    return jwt.encode(payload, JWT_SECRET, algorithm= JWT_ALGORITHM)


def decode_token(token : str):
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        return payload
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expire Token"
        )