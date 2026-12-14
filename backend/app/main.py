from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import CORS_ORIGINS
from app.database import Base, engine
from app.routers.users import router as userrouter

app = FastAPI()

app.include_router(userrouter)

app.add_middleware(
    CORSMiddleware, allow_origins=CORS_ORIGINS, allow_methods=["*"], allow_headers=["*"]
)

Base.metadata.create_all(bind=engine)


@app.get("/health")
async def get_health():
    return {"state": "OK"}
