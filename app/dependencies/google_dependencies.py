
from app.controllers.google_auth_controller import GoogleAuthController
from app.core.auth.google_auth_core import oauth

from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, Cookie, Depends
from app.core.database.db_core import get_db_connection

from app.core.envs.config import ALGORITHM, SECRET_KEY
from app.models.user_model import User
from jose import jwt, JWTError


def get_google_oauth_controller() -> GoogleAuthController:
    return GoogleAuthController(oauth)


async def get_cuurrent_user(
    access_token:str = Cookie(None),
    db: AsyncSession = Depends(get_db_connection)
):

    print(access_token)

    if not access_token:
        raise HTTPException(status_code=401, detail="No token")

    try:

        payload = jwt.decode(access_token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id:str = payload.get("sub")

        if user_id is None:
            raise HTTPException(status_code=401, detail="Invalid token")


    except JWTError:
        raise HTTPException(status_code=401, detail="Token inválido o expirado")

    user = await db.get(User, user_id)

    if not user:
        raise HTTPException(status_code=401, detail="User no existe")

    return user
       




