import os
import re
from PyPDF2 import PdfMerger

PDF_DIR = "pdf"
OUTPUT_FILENAME = "join.pdf"

def get_numeric_part(filename):
    """
    Extrae la parte numérica inicial del nombre de un archivo para usarla como clave de ordenamiento.
    Ejemplos: "1-acta.pdf" -> 1, "10_resumen.pdf" -> 10.
    Si no encuentra un número, devuelve un valor muy alto para enviarlo al final.
    """
    match = re.match(r'(\d+)', filename)
    if match:
        return int(match.group(1))
    return float('inf')

def merge_pdfs():
    """
    Función principal que encuentra, ordena y une los archivos PDF.
    """
    if not os.path.isdir(PDF_DIR):
        print(f"Error: El directorio '{PDF_DIR}' no fue encontrado.")
        print("Por favor, crea la carpeta y agrega tus archivos PDF en ella.")
        return

    try:
        pdf_files = [f for f in os.listdir(PDF_DIR) if f.lower().endswith('.pdf')]
    except FileNotFoundError:
        print(f"Error: No se pudo acceder al directorio '{PDF_DIR}'.")
        return

    if not pdf_files:
        print(f"No se encontraron archivos PDF en el directorio '{PDF_DIR}'.")
        return

    pdf_files.sort(key=get_numeric_part)

    merger = PdfMerger()
    print("Iniciando la unión de los siguientes archivos en orden:")
    for filename in pdf_files:
        if get_numeric_part(filename) == float('inf'):
            print(f"  - Ignorando '{filename}' (no comienza con un número).")
            continue
        
        print(f"  - Agregando: {filename}")
        filepath = os.path.join(PDF_DIR, filename)
        try:
            merger.append(filepath)
        except Exception as e:
            print(f"  - ERROR: No se pudo procesar el archivo '{filename}'. Razón: {e}")
    try:
        with open(OUTPUT_FILENAME, "wb") as output_file:
            merger.write(output_file)
        print(f"\n¡Éxito! Los archivos PDF han sido unidos en '{OUTPUT_FILENAME}'.")
    except Exception as e:
        print(f"\nError al escribir el archivo final '{OUTPUT_FILENAME}': {e}")
    finally:
        merger.close()

if __name__ == "__main__":
    merge_pdfs()
