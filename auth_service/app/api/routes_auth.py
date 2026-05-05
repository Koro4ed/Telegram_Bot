from fastapi import APIRouter, Depends
from app.api.deps import get_auth_uc

router = APIRouter(prefix="/auth")

@router.post("/register")
async def register(email: str, password: str, uc=Depends(get_auth_uc)):
    user = await uc.register(email, password)
    return {"id": user.id, "email": user.email}

@router.post("/login")
async def login(email: str, password: str, uc=Depends(get_auth_uc)):
    token = await uc.login(email, password)
    return {"access_token": token}

