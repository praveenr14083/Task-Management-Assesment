from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.depends import get_db
from schemas.auth import SigninRequest, SignupRequest
from services.auth import signin, signup
from security.auth import create_access_token

# from fastapi.security import OAuth2PasswordBearer

# auth = OAuth2PasswordBearer(tokenUrl="/auth/signin")

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/signin")
def signin_route(request: SigninRequest, db: Session = Depends(get_db)):
    user = signin(db, request.email, request.password)
    if user:
        token = create_access_token(data={"user_id": user.user_id, "email": user.email})
        return {
            "message": "Signin successful",
            "data": {
                "user_id": user.user_id,
                "name": user.name,
                "email": user.email,
                "token": token,
            },
        }
    return {"message": "Invalid credentials", "data": None}


@router.post("/signup")
def signup_route(request: SignupRequest, db: Session = Depends(get_db)):
    user = signup(db, request.name, request.email, request.password)
    if user:
        return {
            "message": "User registered successfully",
            "data": {
                "user_id": user.user_id,
                "name": user.name,
                "email": user.email,
            },
        }
    return {"message": "User registration failed", "data": None}
