from pydantic import BaseModel


class SigninRequest(BaseModel):
    email: str
    password: str


class SignupRequest(SigninRequest):
    name: str
