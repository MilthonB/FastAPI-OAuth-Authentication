# FastAPI OAuth Authentication

![Estado](https://img.shields.io/badge/STATUS-IN%20PROGRESS-yellow?style=for-the-badge)
![Python Version](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)


Backend minimalista y limpio construido con FastAPI que demuestra la implementación
de autenticación OAuth 2.0 con proveedores sociales.

Este proyecto está diseñado como un **portafolio técnico**, enfocado en:
- Flujos reales de autenticación
- Buenas prácticas de seguridad
- Simplicidad sin sobre-arquitectura

---

## ✨ Características

- Autenticación OAuth 2.0
- Inicio de sesión social (Google implementado)
- Manejo de sesiones con JWT
- Cookies seguras HttpOnly
- Endpoints protegidos
- Documentación automática (Swagger / OpenAPI)

---

## 🧱 Stack Tecnológico

- **FastAPI**
- **Python 3.11**
- **OAuth 2.0 / OpenID Connect**
- **JWT**
- **HTML (Jinja templates)** para una interfaz mínima

No se utiliza ningún framework frontend.

---

## 🔐 Flujo de Autenticación

1. El usuario hace clic en **Iniciar sesión con Google**
2. El usuario es redirigido al proveedor OAuth
3. El proveedor devuelve un `authorization code`
4. El backend intercambia el código por los tokens
5. Se valida el `id_token`
6. Se extrae la identidad del usuario (`sub`, email, nombre)
7. El backend genera su propio JWT de sesión
8. El JWT se almacena en una cookie segura HttpOnly

---

## 📂 Estructura del Proyecto
```bash
app/
├─ main.py # Punto de entrada de la aplicación FastAPI
├─ auth.py # Endpoints de autenticación OAuth
├─ users.py # Rutas protegidas
├─ config.py # Configuración de variables de entorno
├─ templates/ # Páginas HTML mínimas
└─ static/ # Archivos estáticos opcionales
```


Estructura simple, legible y fácil de extender.

---

## 🚀 Cómo ejecutar el proyecto

### 1️⃣ Clonar el repositorio
```bash
git clone https://github.com/tu-usuario/fastapi-oauth-authentication.git
cd fastapi-oauth-authentication
```


### 2️⃣ Instalar dependencias
```bash
poetry install
```

### 3️⃣ Configurar variables de entorno
```bash
GOOGLE_CLIENT_ID=tu_google_client_id
GOOGLE_CLIENT_SECRET=tu_google_client_secret
JWT_SECRET=clave_super_secreta
```

### 4️⃣ Ejecutar la aplicación
```bash
poetry run dev 

Abrir en el navegador:

http://localhost:8000
 → Página de login

http://localhost:8000/docs
 → Documentación de la API
 ```


## 🔑 Variables de Entorno

| Variable | Descripción |
|--------|-----------|
| GOOGLE_CLIENT_ID | Client ID de Google OAuth |
| GOOGLE_CLIENT_SECRET | Client Secret de Google |
| JWT_SECRET | Clave para firmar JWT |
| JWT_EXPIRE_MINUTES | Tiempo de vida del JWT |
| BASE_URL | URL base del backend |

## 🔗 Endpoints Principales

| Método | Ruta | Descripción |
|------|------|------------|
| GET | /auth/google/login | Inicia OAuth con Google |
| GET | /auth/google/callback | Callback OAuth |
| GET | /users/me | Endpoint protegido |
| POST | /auth/logout | Cierra sesión |


## 🧪 Tests

Este proyecto no incluye pruebas automatizadas por el momento,
ya que su objetivo principal es demostrar el flujo de autenticación OAuth.

Puede extenderse fácilmente con pytest si se requiere.


## 🔒 Notas de Seguridad

- Los JWT se almacenan en cookies HttpOnly

- Las credenciales se cargan desde variables de entorno

- Los tokens del proveedor OAuth no se usan directamente para acceder a la API

- En producción es obligatorio usar HTTPS


## 🔌 Extensión a otros proveedores OAuth

La arquitectura permite agregar fácilmente otros proveedores:

- Facebook

- GitHub

- Apple

- Microsoft

Solo cambian las URLs y los scopes específicos del proveedor.



## 📌 Estado del Proyecto

### 🚧 En progreso
Actualmente está implementado Google OAuth. Se agregarán mejoras y nuevos proveedores de forma incremental.
