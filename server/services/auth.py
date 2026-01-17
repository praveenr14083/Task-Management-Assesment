from passlib.hash import argon2
from models.user import Users

def signin(db, email: str, password: str):
    user = db.query(Users).filter_by(email=email).first()
    if user and argon2.verify(password, user.password):
        return user
    return None

def signup(db,name:str,email:str,password:str):
    hashed_password = argon2.hash(password)
    new_user = Users(name=name, email=email, password=hashed_password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
    