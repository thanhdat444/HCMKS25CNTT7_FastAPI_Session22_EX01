from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from app.db.database import get_db
import app.services.user as service
from app.schemas.user import UserCreate, UserResponse, TokenResponse, UserLogin
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.core.sercurity import verify_access_token
from app.models.user import UserModel

router = APIRouter(
    prefix="/api",
    tags=["Authentication"]
)

security = HTTPBearer()

@router.post("/register", status_code=status.HTTP_201_CREATED, response_model=UserResponse)
def register_user(user: UserCreate, db: Session = Depends(get_db)):
    return service.create_user(db, user)

@router.post("/login",response_model=TokenResponse)
def login_user(user_input: UserLogin,db: Session = Depends(get_db)):
    access_token = service.login_user(user_input, db)

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security),db: Session = Depends(get_db)):
    token = credentials.credentials

    payload = verify_access_token(token)

    user_id = payload.get("sub")

    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token không hợp lệ"
        )

    user = db.query(UserModel).filter(UserModel.id == int(user_id)).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token không hợp lệ"
        )

    return user

@router.get("/profile")
def get_profile(user: UserModel = Depends(get_current_user)):
    return {
        "message": f"Welcome, {user.username}!"
    }