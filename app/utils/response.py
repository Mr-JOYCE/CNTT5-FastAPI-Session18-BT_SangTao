from fastapi import HTTPException
from fastapi.responses import JSONResponse

def error_response(status_code: int, detail: str):
    raise HTTPException(status_code=status_code, detail=detail)

def success(data, status_code: int = 200):
    return JSONResponse(status_code=status_code, content={'data': data})
