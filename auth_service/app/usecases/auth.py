from app.core.security import hash_password, verify_password, create_access_token

class AuthUsecase:
    def __init__(self, repo):
        self.repo = repo

    async def register(self, email: str, password: str):
        existing = await self.repo.get_by_email(email)
        if existing:
            raise Exception("User exists")

        hashed = hash_password(password)
        user = await self.repo.create(email, hashed)
        return user

    async def login(self, email: str, password: str):
        user = await self.repo.get_by_email(email)
        if not user or not verify_password(password, user.password_hash):
            raise Exception("Invalid credentials")

        token = create_access_token({"sub": str(user.id), "role": user.role})
        return token

