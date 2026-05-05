from jose import jwt
from app.core.config import settings

def decode_and_validate(token: str):
    return jwt.decode(token, settings.JWT_SECRET, algorithms=[settings.JWT_ALG])
