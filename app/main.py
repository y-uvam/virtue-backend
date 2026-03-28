from contextlib import asynccontextmanager
from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session
from app.db.database import get_db, create_database, Base, engine
from app.api.v1.user_controller import router as user_router
from app.core.config import settings

@asynccontextmanager
async def lifespan(app: FastAPI):
    # This runs on startup
    create_database()
    Base.metadata.create_all(bind=engine)
    yield
    # This runs on shutdown (can add teardown logic if needed)

app = FastAPI(
    title=settings.PROJECT_NAME,
    lifespan=lifespan
)

# Routes
app.include_router(user_router, prefix="/user", tags=["User"])

# Health check route
@app.get("/health")
def read_root(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {"status": "ok", "message": "API and database are healthy"}
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Database connection failed: {str(e)}"
        )