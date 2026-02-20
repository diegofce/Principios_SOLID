class Settings:
    """Singleton con la configuración de la aplicación."""

    _instance = None
    def __new__(cls):
        """Crea o devuelve la instancia singleton.

        Retorna:
            Settings: La instancia singleton de configuración.
        """
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.APP_NAME = "Tienda SOLID API"
            cls._instance.VERSION = "1.0.0"
        return cls._instance

settings = Settings()
