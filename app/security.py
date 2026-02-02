#app/security.py

from passlib.context import CryptContext

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

def hash_password(pwd:str) ->str:
    return pwd_context.hash(pwd)

def verify_password(plain_pwd:str,hashed_pwd:str) ->bool:
    return pwd_context.verify(plain_pwd,hashed_pwd)


