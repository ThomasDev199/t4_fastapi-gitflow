

from fastapi import FastAPI

# Crear la aplicación
app = FastAPI(
    title="Mi primera API",
    description="API desarrollada con FastAPI",
    version="1.0.0"
)

# Primera ruta
@app.get("/")
def inicio():
    return {
        "mensaje": "¡Hola! Mi primera API funciona correctamente"
    }

# Segunda ruta
# @app.get("/usuarios")
# def obtener_usuarios():
#     return {
#         "usuarios": [
#             {"id": 1, "nombre": "Thomas"},
#             {"id": 2, "nombre": "Carlos"},
#             {"id": 3, "nombre": "Laura"}
#         ]
#     }
