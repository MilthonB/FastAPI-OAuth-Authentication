
from app.controllers.google_auth_controller import GoogleAuthController
from app.core.auth.google_auth_core import oauth

def get_google_oauth_controller() -> GoogleAuthController:
    return GoogleAuthController(oauth)


