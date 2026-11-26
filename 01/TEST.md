# Test Instructions

Run with `uvicorn demo:app` and call it:

```bash
curl -i localhost:8000/me                                          # 401
curl -i -H 'Authorization: Bearer token-bob'  localhost:8000/me     # 200
curl -i -H 'Authorization: Bearer token-bob'  localhost:8000/admin  # 403
curl -i -H 'Authorization: Bearer token-anne' localhost:8000/admin  # 200
```

**Real results**

```
no token  /me     401 {'detail': 'who are you?'}
bob       /me     200 {'name': 'bob', 'role': 'member'}
no token  /admin  401 {'detail': 'who are you?'}
bob       /admin  403 {'detail': 'you may not do this'}
anne      /admin  200 {'secret': 'admin panel'}
```