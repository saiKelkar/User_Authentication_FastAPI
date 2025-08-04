from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import schemas, controllers, database

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/signup", response_model=schemas.UserResponse)
def signup(user: schemas.UserCreate, db: Session = Depends(database.get_db)):
    return controllers.auth_controller.signup(user, db)

@router.post("/login")
def login(user: schemas.UserLogin, db: Session = Depends(database.get_db)):
    return controllers.auth_controller.login(user, db)
