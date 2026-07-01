"""Authentication."""
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from pydantic import BaseModel
from g4_bias.core.config import settings

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token", auto_error=False)

class User(BaseModel):
    username: str
    scopes: list[str] = []

async def get_current_user(token: str | None = Depends(oauth2_scheme)) -> User | None:
    if not settings.auth_enabled or not token:
        return None
    try:
        payload = jwt.decode(token, settings.jwt_secret, algorithms=["HS256"])
        return User(username=payload.get("sub", "anonymous"), scopes=payload.get("scopes", []))
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")

def require_scope(scope: str):
    async def _check(user: User | None = Depends(get_current_user)) -> User:
        if not settings.auth_enabled:
            return user or User(username="anonymous")
        if user is None or scope not in user.scopes:
            raise HTTPException(status_code=403, detail=f"Missing scope: {scope}")
        return user
    return _check
