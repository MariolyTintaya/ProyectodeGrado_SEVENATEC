import pytesseract
from pdf2image import convert_from_path
from PIL import Image
from docx import Document
import fitz
import os
from dotenv import load_dotenv

load_dotenv()

TESSERACT_PATH = os.getenv("TESSERACT_PATH")
POPPLER_PATH   = os.getenv("POPPLER_PATH")

if TESSERACT_PATH:
    pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH


def extraer_texto_imagen(ruta_archivo: str) -> str:
    imagen = Image.open(ruta_archivo)
    texto = pytesseract.image_to_string(imagen, lang="spa")
    return texto.strip()


def extraer_texto_pdf(ruta_archivo: str) -> str:
    doc = fitz.open(ruta_archivo)
    texto_total = ""
    tiene_texto_digital = False

    for pagina in doc:
        texto_pagina = pagina.get_text()
        if texto_pagina.strip():
            tiene_texto_digital = True
            texto_total += texto_pagina + "\n"

    doc.close()

    if tiene_texto_digital:
        return texto_total.strip()

    if POPPLER_PATH:
        paginas = convert_from_path(ruta_archivo, poppler_path=POPPLER_PATH)
    else:
        paginas = convert_from_path(ruta_archivo)

    texto_total = ""
    for pagina in paginas:
        texto_total += pytesseract.image_to_string(pagina, lang="spa") + "\n"

    return texto_total.strip()


def extraer_texto_word(ruta_archivo: str) -> str:
    doc = Document(ruta_archivo)
    texto_total = ""

    for parrafo in doc.paragraphs:
        texto_total += parrafo.text + "\n"

    for tabla in doc.tables:
        for fila in tabla.rows:
            fila_textos = [celda.text.strip() for celda in fila.cells]
            texto_total += " | ".join(fila_textos) + "\n"

    return texto_total.strip()


def procesar_documento(ruta_archivo: str, extension: str) -> dict:
    extension = extension.lower()

    try:
        if extension in [".jpg", ".jpeg", ".png"]:
            texto = extraer_texto_imagen(ruta_archivo)
            metodo = "OCR_IMAGEN"
        elif extension == ".pdf":
            texto = extraer_texto_pdf(ruta_archivo)
            metodo = "OCR_PDF"
        elif extension in [".docx", ".doc"]:
            texto = extraer_texto_word(ruta_archivo)
            metodo = "EXTRACCION_DIRECTA"
        else:
            return {"exito": False, "error": "Formato no soportado", "texto": ""}

        if not texto:
            return {"exito": False, "error": "No se pudo extraer texto del documento", "texto": ""}

        return {"exito": True, "error": None, "texto": texto, "metodo": metodo}

    except Exception as e:
        return {"exito": False, "error": str(e), "texto": ""}