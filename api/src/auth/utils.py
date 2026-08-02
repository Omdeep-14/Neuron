from src.config import config
import bcrypt

ACCESS_TOKEN_EXPIRY = config.ACCESS_TOKEN_EXPIRY

def generate_password_hash(password:str):
    salt = bcrypt.gensalt()
    hashed_pass = bcrypt.hashpw(password.encode("UTF-8"),salt)
    return hashed_pass.decode("UTF-8")

def verify_password(password:str,hashed_pass:str)->bool:
    return bcrypt.checkpw(password.encode("UTF-8"),hashed_pass.encode("utf-8"))


