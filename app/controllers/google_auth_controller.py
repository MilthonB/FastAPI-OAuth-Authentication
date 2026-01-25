
from authlib.integrations.starlette_client import OAuth  # type: ignore
from fastapi import Request
from starlette.datastructures import URL

class GoogleAuthController:

    def __init__(self, oauth: OAuth) -> None:
        self.oauth = oauth  


    async def google_login(self,request: Request) -> str:
        redirect_uri: URL = request.url_for("google_callback")
        return await self.oauth.google.authorize_redirect(request,redirect_uri)  # type: ignore

    async def google_callback(self, request: Request) -> dict:
        token = await self.oauth.google.authorize_access_token(request)  # type: ignore
        user_info = await self.oauth.google.userinfo(token=token)  # type: ignore
        return user_info