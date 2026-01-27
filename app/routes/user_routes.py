from fastapi import APIRouter, Cookie, HTTPException



route: APIRouter =  APIRouter(
    prefix="/user",
    tags=["users"]
)


async def get_user() -> str:
    return ''