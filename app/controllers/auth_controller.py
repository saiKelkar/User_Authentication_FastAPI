from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from .. import models, schemas
from ..utils.hashing import hash_password, verify_password
from ..utils.token import create_access_token

def signup(request: schemas.UserCreate, db: Session):
    user = db.query(models.User).filter(models.User.email == request.email).first()
    if user:
        raise HTTPException(status_code=400, detail="Email already registered")

    new_user = models.User(email=request.email, password=hash_password(request.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def login(request: schemas.UserLogin, db: Session):
    user = db.query(models.User).filter(models.User.email == request.email).first()
    if not user or not verify_password(request.password, user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    access_token = create_access_token(data={"sub": user.email})
    return {"access_token": access_token, "token_type": "bearer"}
