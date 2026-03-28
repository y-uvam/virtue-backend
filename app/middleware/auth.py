from fastapi import Request, Depends
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from jose import JWTError, jwt  # type: ignore
from sqlalchemy.orm import Session
from app.models.user import User
from app.db.database import get_db  # get_db function returns a database session
from app.core.config import SECRET_KEY, ALGORITHM

class TokenVerificationMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        print(request.url.path)
        public_paths = ["/user/login", "/user/register", "/docs", "/openapi.json"]
        if request.url.path in public_paths:
            return await call_next(request)

        auth_header = request.headers.get("Authorization")
        if not auth_header or not auth_header.startswith("Bearer "):
            return JSONResponse(status_code=401, content={"error": "Authorization Required", "detail": "Token is missing"})

        token = auth_header.split(" ")[1]

        try:
            payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
            email: str = payload.get("sub")  # type: ignore
            if email is None:
                return JSONResponse(status_code=401, content={"error": "Invalid token", "detail": "Invalid token"})
        except JWTError as e:
            return JSONResponse(status_code=401, content={"error": "Invalid or expired token", "detail": str(e)})

        # Fetch the database session using the dependency injection
        db: Session = next(get_db())

        user = db.query(User).filter_by(email=email).first()
        if user is None:
            return JSONResponse(status_code=401, content={"error": "User not found", "detail": "User not found"})

        # Attach the user to the request state
        request.state.user = user

        # Close the session after use to avoid leaks
        db.close()

        return await call_next(request)
