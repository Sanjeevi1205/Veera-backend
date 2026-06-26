from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.utils.security import verify_token

security = HTTPBearer()


def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials

    result = verify_token(token)

    # ✅ EXPIRED TOKEN
    if result == "expired":
        raise HTTPException(status_code=401, detail="Token expired")

    # ✅ INVALID TOKEN
    if not result:
        raise HTTPException(status_code=401, detail="Invalid token")

    return result