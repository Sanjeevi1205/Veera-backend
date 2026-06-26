import hashlib
from datetime import datetime, timedelta
from jose import jwt, JWTError, ExpiredSignatureError

SECRET_KEY = "mysecretkey123"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30   # ✅ set expiry (30 mins)


# ✅ HASH
def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


# ✅ VERIFY PASSWORD
def verify_password(plain_password: str, hashed_password: str) -> bool:
    return hash_password(plain_password) == hashed_password


# ✅ CREATE TOKEN WITH EXPIRY
def create_access_token(data: dict):
    to_encode = data.copy()

    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})   # ✅ expiry added

    token = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return token


# ✅ VERIFY TOKEN WITH ERROR HANDLING
def verify_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload

    except ExpiredSignatureError:
        return "expired"

    except JWTError:
        return None
