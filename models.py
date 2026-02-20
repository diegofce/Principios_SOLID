class Producto:
    """Modelo de dominio que representa un producto."""

    def __init__(self, nombre: str, precio: float):
        """Inicializa un producto.

        Argumentos:
            nombre (str): Nombre del producto.
            precio (float): Precio del producto.
        """
        self._nombre = nombre
        self._precio = precio

    @property
    def precio(self):
        """Obtiene el precio del producto.

        Retorna:
            float: Precio actual del producto.
        """
        return self._precio

    @precio.setter
    def precio(self, valor):
        """Define el precio del producto.

        Argumentos:
            valor (float): Nuevo precio del producto.

        Lanza:
            ValueError: Si el precio es negativo.
        """
        if valor < 0: raise ValueError("El precio no puede ser negativo")
        self._precio = valor

    def to_dict(self):
        """Serializa el producto a un diccionario.

        Retorna:
            dict: Diccionario con los datos del producto.
        """
        return {"nombre": self._nombre, "precio": self._precio}
