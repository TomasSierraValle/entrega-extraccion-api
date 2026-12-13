# Pre-entrega: Extracción y Almacenamiento Seguro de Datos vía API

## Objetivo
Consultar una API REST pública mediante una petición HTTP GET, seleccionar y normalizar campos de la respuesta y guardar los datos en un archivo JSON.

**API utilizada:** [JSONPlaceholder - Posts](https://jsonplaceholder.typicode.com/posts). Es una API pública de prueba y no requiere API Key.

## Estructura del repositorio

```text
entrega-extraccion-api/
├── data/
│   └── data_extracted.json
├── main.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Requisitos
- Python 3.9 o superior.
- `requests`
- `python-dotenv`

## Instalación

Clonar el repositorio y entrar en su carpeta:

```bash
git clone https://github.com/TomasSierraValle/entrega-extraccion-api.git
cd entrega-extraccion-api
```

Instalar dependencias:

```bash
python -m pip install -r requirements.txt
```

## Configuración de variables de entorno

Crear un archivo `.env` en la carpeta raíz, tomando como referencia `.env.example`.

Contenido:

```env
API_URL=https://jsonplaceholder.typicode.com/posts
API_LIMIT=10
```

`API_URL` y `API_LIMIT` son parámetros de configuración. Esta API no requiere credenciales. Si se utilizara una API autenticada, el token se guardaría en `.env`, nunca directamente en el código.

El archivo `.env` está excluido del repositorio mediante `.gitignore`. No subir credenciales ni archivos `.env` reales.

## Ejecución

Desde la carpeta raíz del proyecto:

```bash
python main.py
```

El script consulta hasta 10 publicaciones y guarda el resultado actualizado en:

```text
data/data_extracted.json
```

## Etapas del proceso

1. **Configuración:** `python-dotenv` carga las variables del archivo `.env`.
2. **Extracción:** `requests.get()` realiza la petición GET con un timeout de 15 segundos.
3. **Validación y errores:** `raise_for_status()` detecta respuestas HTTP fallidas. Se controlan errores HTTP, timeout, conexión y formato JSON.
4. **Transformación:** se conservan `id`, `userId`, `title` y `body`; `userId` se renombra a `user_id`, se eliminan espacios externos y se descartan registros incompletos o inválidos.
5. **Almacenamiento:** se escribe el resultado en JSON UTF-8, con indentación legible.

## Cómo verificar el resultado

Después de ejecutar `main.py`, abrir `data/data_extracted.json`. También puede leerse con Python:

```python
import json

with open("data/data_extracted.json", encoding="utf-8") as file:
    records = json.load(file)

print("Registros:", len(records))
print(records[:3])
```

## Manejo de errores

Si la API devuelve un código HTTP 4xx/5xx, no responde a tiempo, hay un problema de conexión o la respuesta no es una lista JSON, el programa muestra un mensaje y termina con código de error.

## Criterios de la actividad

| Criterio | Evidencia en el repositorio |
|---|---|
| README con configuración y ejecución | Este archivo |
| Petición a API externa | `extract_data()` en `main.py` |
| Variables de entorno | `.env.example` y `load_dotenv()` |
| Archivo estructurado | `data/data_extracted.json`, actualizado al ejecutar |
| Manejo de errores | `try/except` y `raise_for_status()` en `main.py` |

## Nota sobre el JSON incluido
El archivo JSON del repositorio es una muestra de salida para facilitar la inspección. La prueba de extracción actual se realiza ejecutando `python main.py`, que consulta nuevamente la API y reemplaza el archivo con la respuesta obtenida.
