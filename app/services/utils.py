from passlib.context import CryptContext
from datetime import datetime, timedelta, timezone
from jose import JWTError, jwt # type: ignore
from pydantic import BaseModel
from typing import Optional  # Import Optional
from app.core.config import settings

# Define the hashing algorithm
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Secret key for JWT (keep it safe!)

ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Pydantic model for token data
class TokenData(BaseModel):
    username: str

# Hashing password
def hash_password(password: str) -> str:
    return pwd_context.hash(password)

# Verifying password
def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

# Create JWT token
def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta  # Use timezone-aware UTC now
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt

# Verify JWT token
def verify_access_token(token: str) -> Optional[TokenData]:
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        username: str = payload.get("sub") # type: ignore
        if username is None:
            raise JWTError("Username not found in token")
        return TokenData(username=username)
    except JWTError:
        return None
