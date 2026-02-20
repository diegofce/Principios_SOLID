from abc import ABC, abstractmethod

class IRepository(ABC):
    """Contrato de repositorio para operaciones de persistencia."""

    @abstractmethod
    def save(self, item):
        """Persiste un único elemento.

        Argumentos:
            item: Objeto a almacenar.
        """
        pass

    @abstractmethod
    def get_all(self):
        """Recupera todos los elementos almacenados.

        Retorna:
            list: Todos los elementos almacenados.
        """
        pass
