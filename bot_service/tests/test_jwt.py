from jose import jwt
from app.core.config import settings

def test_jwt_decode():
    payload = {
        "sub": "1",
        "role": "user"
    }

    token = jwt.encode(payload, settings.JWT_SECRET, algorithm=settings.JWT_ALG)

    decoded = jwt.decode(token, settings.JWT_SECRET, algorithms=[settings.JWT_ALG])

    assert decoded["sub"] == "1"
    assert decoded["role"] == "user"
