from fastapi import FastAPI
from app.api.routes_auth import router
from app.db.base import Base
from app.db.session import engine

app = FastAPI()

app.include_router(router)

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.get("/health")
def health():
    return {"status": "ok"}
