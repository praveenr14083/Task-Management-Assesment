from jose import jwt
from datetime import timedelta, datetime


SECRET_KEY = "fastapi"
EXPIRATION_TIME_MINUTES = 30
ALGORITHM = "HS256"


def create_access_token(data: dict):
    encode_text = data.copy()
    expire = datetime.now() + timedelta(minutes=EXPIRATION_TIME_MINUTES)
    encode_text.update({"exp": expire})
    token = jwt.encode(encode_text, SECRET_KEY, algorithm=ALGORITHM)
    return token
