from fastapi import FastAPI
from config import settings
from database import MemoryRepository
from services import ProductoService

app = FastAPI(title=settings.APP_NAME, version=settings.VERSION)

# Inyectamos la dependencia manualmente (DIP)
repo = MemoryRepository()
service = ProductoService(repo)

@app.get("/")
def read_root():
    """Devuelve un mensaje de bienvenida.

    Retorna:
        dict: Carga útil del mensaje.
    """
    return {"message": f"Bienvenido a {settings.APP_NAME}"}

@app.post("/productos/")
def crear_producto(nombre: str, precio: float):
    """Crea un nuevo producto.

    Argumentos:
        nombre (str): Nombre del producto.
        precio (float): Precio del producto.

    Retorna:
        dict: Estado de creación y datos serializados del producto.
    """
    producto = service.registrar_producto(nombre, precio)
    return {"status": "creado", "data": producto.to_dict()}

@app.get("/productos/")
def listar_productos():
    """Lista todos los productos.

    Retorna:
        list: Lista de datos serializados de productos.
    """
    return [p.to_dict() for p in service.listar_productos()]
