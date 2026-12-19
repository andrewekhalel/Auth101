import secrets
from fastapi import FastAPI, HTTPException, Request, Response
from pydantic import BaseModel
from utils.auth import check_credentials

app = FastAPI()
SESSIONS: dict[str, dict] = {}  # production: Redis with TTL
COOKIE = "__Host-session"

class UserCredentials(BaseModel):
    username: str
    password: str

@app.post("/login")
def login(user: UserCredentials, response: Response):
    check_credentials(user.username, user.password)
    sid = secrets.token_urlsafe(32)  # always a NEW id at login
    SESSIONS[sid] = {"username": user.username}
    response.set_cookie(
        COOKIE, sid, max_age=3600, path="/",
        secure=True, httponly=True, samesite="lax",
    )
    return {"ok": True}

@app.get("/me")
def me(request: Request):
    session = SESSIONS.get(request.cookies.get(COOKIE, ""))
    if not session:
        raise HTTPException(401)
    return session

@app.post("/logout")
def logout(request: Request, response: Response):
    SESSIONS.pop(request.cookies.get(COOKIE, ""), None)
    response.delete_cookie(COOKIE, path="/")
