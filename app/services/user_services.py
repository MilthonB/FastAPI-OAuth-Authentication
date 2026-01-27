
from app.models.user_model import User
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

async def get_or_create_user(db_session:AsyncSession, google_data:dict) -> User:
    """
    Retrieve a user by their Google ID or create a new user if not found.

    Args:
        db_session (AsyncSession): The database session.
        google_data (dict): The user data obtained from Google OAuth.

    Returns:
        User: The retrieved or newly created user instance.
    """
    print("Google Data Received:", google_data)  # Debugging line to inspect google_data
    google_id = google_data.get("sub") # 'sub' es el identificador único de Google para el usuario
    stmt = select(User).where(User.id == google_id) # Estamos buscando por el id de google
    result = await db_session.execute(stmt) # Ejecutamos la consulta
    user:User | None = result.scalars().first() # Obtenemos el primer resultado, si existe

    if user:
        return user

    # Si el usuario no existe, lo creamos
    new_user:User = User(
        id=google_id,
        name=google_data.get("name"),
        given_name=google_data.get("given_name"),
        family_name=google_data.get("family_name"),
        email = google_data.get("email"),
        email_verified = google_data.get("email_verified", False),
        picture = google_data.get("picture"),
    )


    db_session.add(new_user) # Esto no hace commit automáticamente 

    await db_session.commit() # Ahora se guarda en la base de datos
    await db_session.refresh(new_user) # Refresca la instancia para obtener datos actualizados desde la DB

    return new_user # Retorna el nuevo usuario creado

#     {
# #   "sub": "115248537858726276484",
# #   "name": "mb creations",
# #   "given_name": "mb",
# #   "family_name": "creations",
# #   "picture": "https://lh3.googleusercontent.com/a/ACg8ocKrsGb0GNEVLXT4tR3rvuDYu_zJydER-esvBKtgcMPCSzUS4Q=s96-c",
# #   "email": "mbcreationssolution@gmail.com",
# #   "email_verified": true
# # }