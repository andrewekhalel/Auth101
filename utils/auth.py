import bcrypt
from fastapi import HTTPException, status

# Fake database for demonstration, password is the same as the username
DB = {
    "user": {"username": "user", "password_hash": "$2a$12$8551NiE9AP1nmrFQNfUysercthmEED6aeLi/MU5zNmzflxhuXUKAq", "role": "user"},
    "admin": {"username": "admin", "password_hash": "$2a$12$TnXmbUGM8Z56EAGYTtjlK.EYP92kUbHd3OzYz2qhvvceilA/b/7kS", "role": "admin"},
}

def check_credentials(username, password):
    user = DB.get(username)
    if not user or not bcrypt.checkpw(
            password.encode("utf-8"),
            user["password_hash"].encode("utf-8"),
        ):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, 
                detail="Incorrect username or password")
