from interfaces import IRepository
from models import Producto

class ProductoService:
    """Servicio de aplicación para casos de uso de productos."""

    def __init__(self, repo: IRepository):
        """Inicializa el servicio con un repositorio.

        Argumentos:
            repo (IRepository): Repositorio usado para persistencia.
        """
        self.repo = repo

    def registrar_producto(self, nombre: str, precio: float):
        """Registra y persiste un nuevo producto.

        Argumentos:
            nombre (str): Nombre del producto.
            precio (float): Precio del producto.

        Retorna:
            Producto: El producto creado.
        """
        nuevo = Producto(nombre, precio)
        self.repo.save(nuevo)
        return nuevo

    def listar_productos(self):
        """Devuelve todos los productos registrados.

        Retorna:
            list: Lista de instancias de Producto.
        """
        return self.repo.get_all()
