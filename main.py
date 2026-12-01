"""Extracción, transformación y almacenamiento de datos desde una API pública."""
import json
import os
import sys
from pathlib import Path

import requests
from dotenv import load_dotenv
from requests.exceptions import HTTPError, RequestException, Timeout

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

API_URL = os.getenv("API_URL", "https://jsonplaceholder.typicode.com/posts")
API_LIMIT = int(os.getenv("API_LIMIT", "10"))
OUTPUT_DIR = BASE_DIR / "data"
OUTPUT_FILE = OUTPUT_DIR / "data_extracted.json"


def extract_data():
    """Realiza una petición GET y devuelve la respuesta JSON."""
    try:
        response = requests.get(API_URL, params={"_limit": API_LIMIT}, timeout=15)
        response.raise_for_status()
        data = response.json()
        if not isinstance(data, list):
            raise ValueError("La respuesta no tiene el formato de lista esperado.")
        return data
    except Timeout:
        print("Error: la API tardó demasiado en responder (timeout).")
    except HTTPError as error:
        print(f"Error HTTP: {error}")
    except RequestException as error:
        print(f"Error de conexión: {error}")
    except ValueError as error:
        print(f"Error al procesar la respuesta: {error}")
    return None


def transform_data(records):
    """Conserva y normaliza los campos relevantes."""
    cleaned = []
    for record in records:
        if not all(key in record for key in ("id", "userId", "title", "body")):
            continue
        title = str(record["title"]).strip()
        body = str(record["body"]).strip()
        if not title or not body:
            continue
        cleaned.append({
            "id": int(record["id"]),
            "user_id": int(record["userId"]),
            "title": title,
            "body": body
        })
    return cleaned


def save_data(records):
    """Guarda los registros en formato JSON."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(records, file, ensure_ascii=False, indent=4)
    print(f"Archivo guardado: {OUTPUT_FILE}")
    print(f"Registros guardados: {len(records)}")


def main():
    print(f"Consultando API: {API_URL}")
    records = extract_data()
    if records is None:
        sys.exit(1)
    cleaned = transform_data(records)
    if not cleaned:
        print("No se recibieron registros válidos.")
        sys.exit(1)
    save_data(cleaned)
    print("Proceso finalizado correctamente.")


if __name__ == "__main__":
    main()
