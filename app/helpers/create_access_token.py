

from app.core.envs.config import ACCESS_TOKEN_EXPIRE_MINUTES, ALGORITHM, SECRET_KEY
from datetime import datetime, timedelta
from jose import jwt


def create_access_token(data: dict, expire_date:timedelta|None = None) -> str:
    """
    Crea un token de acceso JWT con los datos proporcionados y una fecha de expiración opcional.
    Args:
        data (dict): Los datos a codificar en el token JWT.
        expire_date (timedelta | None): Tiempo opcional para la expiración del token. Si no se proporciona, se usa el valor por defecto.
    Returns:
        str: El token JWT codificado como una cadena.   
    """

    to_encode = data.copy() # Creas una copia de los datos para codificar para agregar la expiración
    
    if expire_date: # Si se proporciona una fecha de expiración persona lizada
        expire = datetime.utcnow() + expire_date # Calcula la fecha de expiración personalizada
    else:
        expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES) # Usa el valor por defecto de configuración

    to_encode.update({"exp": expire}) # Agrega la fecha de expiración a los datos a codificar

    encode_jwt = jwt.encode(to_encode, SECRET_KEY, ALGORITHM) # Codifica el token JWT con la clave secreta y el algoritmo especificado

    return encode_jwt # Retorna el token JWT codificado

