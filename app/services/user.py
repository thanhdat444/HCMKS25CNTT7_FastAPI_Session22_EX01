from sqlalchemy.orm import Session
from app.schemas.user import UserCreate, UserLogin
from app.models.user import UserModel
from fastapi import HTTPException, status
from app.core.sercurity import hash_password, verify_password, create_access_token

def create_user(db: Session, user: UserCreate) :
    exist_user = db.query(UserModel).filter(UserModel.username == user.username).first()

    if exist_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username đã tồn tại"
        )

    hashed_password = hash_password(user.password)

    new_user = UserModel(
        username = user.username,
        hashed_password = hashed_password
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

def login_user(user_input: UserLogin, db: Session):
    user = db.query(UserModel).filter(UserModel.username == user_input.username).first()
    
    if (not user or not verify_password(user_input.password, user.hashed_password)):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password"
        )

    access_token = create_access_token({
        "sub": str(user.id)
    })

    return access_token
