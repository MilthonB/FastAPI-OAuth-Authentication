from fastapi import APIRouter, Cookie, HTTPException, Depends, Request

from app.models.user_model import User

from app.dependencies.google_dependencies import get_cuurrent_user

route_user: APIRouter =  APIRouter(
    prefix="/user",
    tags=["users"]
)

@route_user.get("/test")
async def test_cookies(
    request: Request,
):
    cookies = request.cookies.get("access_token")
    return {"token": cookies}

@route_user.get("/get-user")
async def get_user(
    user: User =  Depends(get_cuurrent_user)
): 
    return {'user':user}



# 2026-01-27T21:11:30.244Z
# 2026-01-27T21:15:17.587Z