# 🚀 Tienda SOLID API con FastAPI

API para gestión de productos que demuestra arquitectura limpia y principios SOLID usando FastAPI.

## 🛠️ Tecnologías
- Python 3.10+
- FastAPI
- Uvicorn

## 🏗️ Arquitectura y principios
- SOLID: SRP en modelos/servicios/repositorios; OCP y DIP mediante abstracciones.
- Patrones: Singleton para configuración, Repository para persistencia.
- POO: uso de `@property` y setters para encapsulamiento.

## ⚙️ Instalación
1. Crear entorno virtual (opcional pero recomendado):
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # En PowerShell
   ```
2. Instalar dependencias mínimas:
   ```bash
   pip install fastapi uvicorn
   ```

## ▶️ Ejecución
Desde el directorio del proyecto (donde está main.py):
```bash
uvicorn main:app --reload
```
La API quedará en http://127.0.0.1:8000 y la documentación interactiva en http://127.0.0.1:8000/docs.

## 📂 Estructura básica
- main.py: arranque FastAPI y rutas.
- models.py: entidades de dominio.
- services.py: lógica de negocio.
- database.py: conexión y setup de datos.
- config.py: configuración de la app.
- interfaces.py: contratos/abstracciones.

## ✅ Pruebas rápidas
```bash
pip install httpx
python - <<"PY"
import httpx
r = httpx.get("http://127.0.0.1:8000/health")
print(r.status_code, r.text)
PY
```
