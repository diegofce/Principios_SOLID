from interfaces import IRepository

class MemoryRepository(IRepository):
    """Implementación de repositorio en memoria para almacenar elementos."""

    def __init__(self):
        """Inicializa el repositorio con una lista de almacenamiento vacía."""
        self._data = []

    def save(self, item):
        """Guarda un elemento en el repositorio.

        Argumentos:
            item: Cualquier objeto para almacenar.
        """
        self._data.append(item)

    def get_all(self):
        """Devuelve todos los elementos almacenados.

        Retorna:
            list: La lista de elementos almacenados.
        """
        return self._data
