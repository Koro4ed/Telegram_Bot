from app.db.session import AsyncSessionLocal
from app.repositories.users import UsersRepo
from app.usecases.auth import AuthUsecase

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session

async def get_auth_uc():
    async for session in get_db():
        repo = UsersRepo(session)
        yield AuthUsecase(repo)
