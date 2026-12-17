from fastapi import HTTPException, Header

API_KEY = None

def verify_api_key(x_api_key: str = Header(default="")):
    import os
    expected = os.getenv("API_KEY", "")

    if not expected or x_api_key != expected:
        raise HTTPException(status_code=401, detail="Unauthorized")

    return True
