from fastapi import Depends, FastAPI, Header, HTTPException

app = FastAPI()

USERS = {   # stand-in for real login (episodes 2 to 6)
    'token-anne': {'name': 'anne', 'role': 'admin'},
    'token-bob':  {'name': 'bob',  'role': 'member'},
}
# Authorization: Bearer tokenxyz
def current_user(authorization: str = Header(default=None)) -> dict:   # AUTHENTICATION
    user = USERS.get((authorization or '').removeprefix('Bearer '))
    if not user:
        raise HTTPException(401, 'who are you?', headers={'WWW-Authenticate': 'Bearer'})
    return user

def require_role(role: str):                                                   # AUTHORIZATION
    def check(user: dict = Depends(current_user)) -> dict:
        if user['role'] != role:
            raise HTTPException(403, 'you may not do this')
        return user
    return check

@app.get('/me')
def me(user: dict = Depends(current_user)):
    return user

@app.get('/admin')
def admin(user: dict = Depends(require_role('admin'))):
    return {'secret': 'admin panel'}
