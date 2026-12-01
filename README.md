# Pre-entrega: Extracción y Almacenamiento Seguro de Datos vía API

## Objetivo
Consultar una API REST pública mediante HTTP GET, transformar la respuesta JSON y guardar los datos en un archivo JSON.

Se utiliza [JSONPlaceholder](https://jsonplaceholder.typicode.com/posts), una API pública de prueba que no requiere API Key.

## Estructura

```text
pre-entrega-api/
├── data/
│   └── data_extracted.json
├── main.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Requisitos
Python 3.9 o superior.

## Instalación

```bash
pip install -r requirements.txt
```

## Configuración
Copiar `.env.example` y crear un archivo llamado `.env` en la raíz del proyecto:

```env
API_URL=https://jsonplaceholder.typicode.com/posts
API_LIMIT=10
```

El archivo `.env` está excluido del repositorio mediante `.gitignore`. Esta API no requiere credenciales; las variables se utilizan para separar la configuración del código.

## Ejecución

```bash
python main.py
```

El script consulta hasta 10 publicaciones y genera `data/data_extracted.json`.

## Proceso implementado
1. Carga variables de entorno con `python-dotenv`.
2. Realiza una petición GET con `requests` y timeout de 15 segundos.
3. Valida el código HTTP mediante `raise_for_status()`.
4. Maneja timeout, errores HTTP, problemas de conexión y respuestas con formato inesperado.
5. Conserva `id`, `userId`, `title` y `body`; renombra `userId` a `user_id`, elimina espacios innecesarios y descarta registros incompletos.
6. Guarda el resultado en JSON con UTF-8 e indentación.

## Seguridad
- No se incluyen tokens ni contraseñas en el código.
- `.env` está incluido en `.gitignore`.
- `.env.example` documenta las variables necesarias sin contener secretos.
- Para una API que requiera autenticación, guardar el token únicamente en `.env` y leerlo con `os.getenv()`.

## Leer el archivo generado

```python
import json

with open("data/data_extracted.json", encoding="utf-8") as file:
    datos = json.load(file)

print(datos[:3])
```

## Fuente
https://jsonplaceholder.typicode.com/posts

El JSON incluido es una muestra de la respuesta pública. Al ejecutar `main.py`, se vuelve a consultar la API y se actualiza el archivo.
