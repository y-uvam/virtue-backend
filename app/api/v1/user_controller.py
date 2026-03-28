from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from datetime import timedelta

from app.db.database import get_db
from app.api.deps import get_current_user
from app.models.user import User
from app.schemas.user import UserCreate, UserLogin, UserChangePassword, UserResponse
from app.services.utils import hash_password, verify_password, create_access_token
from app.utils.helpers import createSuccessResponse, createErrorResponse, getObjectDetails
from app.utils.constant import ResponseCode, ResponseMessage
from app.core.config import settings

router = APIRouter()

@router.post("/register")
def register(user: UserCreate, db: Session = Depends(get_db)):
    # Check if user already exists
    existing_user = db.query(User).filter(
        (User.username == user.username) | (User.email == user.email)
    ).first()

    if existing_user:
        if existing_user.username == user.username:
            return JSONResponse(
                status_code=status.HTTP_400_BAD_REQUEST, 
                content=createErrorResponse(False, ResponseMessage.usernameTaken)
            )
        else:
            return JSONResponse(
                status_code=status.HTTP_400_BAD_REQUEST, 
                content=createErrorResponse(False, ResponseMessage.emailTaken)
            )

    # Hash password and save user
    hashed_pwd = hash_password(user.password)
    new_user = User(username=user.username, email=user.email, password=hashed_pwd)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    # Prepare response data
    response_data = getObjectDetails(new_user, pop_keys=["password", "_sa_instance_state"])
    return JSONResponse(
        status_code=status.HTTP_201_CREATED, 
        content=createSuccessResponse(True, ResponseMessage.regSuccess, response_data)
    )

@router.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):
    # Get user by email
    existing_user = db.query(User).filter(User.email == user.email).first()
    
    if not existing_user or not verify_password(user.password, existing_user.password): 
        return JSONResponse(
            status_code=status.HTTP_401_UNAUTHORIZED, 
            content=createErrorResponse(False, ResponseMessage.invalidCredentials.value)
        )
    
    # Generate token
    token_expiry = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    if user.rememberMe:
        token_expiry = timedelta(days=365)
        
    access_token = create_access_token(
        data={"sub": existing_user.email}, 
        expires_delta=token_expiry
    )
    
    # Prepare response data
    user_details = getObjectDetails(
        existing_user, 
        push_keys={"access_token": access_token}, 
        pop_keys=["password", "_sa_instance_state"]
    )
    return JSONResponse(
        status_code=status.HTTP_200_OK, 
        content=createSuccessResponse(True, ResponseMessage.loginSuccess.value, user_details)
    )

@router.post("/change-password")
def change_password(
    user_data: UserChangePassword, 
    current_user: User = Depends(get_current_user), 
    db: Session = Depends(get_db)
):
    # Verify old password
    if not verify_password(user_data.oldPassword, current_user.password):
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST, 
            content=createErrorResponse(False, ResponseMessage.oldPasswordNot.value)
        )
    
    # Update password
    current_user.password = hash_password(user_data.newPassword)
    db.commit()
    
    return JSONResponse(
        status_code=status.HTTP_200_OK, 
        content=createSuccessResponse(True, ResponseMessage.passwordChanged.value)
    )