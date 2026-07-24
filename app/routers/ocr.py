import os
import shutil
import uuid
from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Solicitud
from app.utils.ocr_service import procesar_documento

router = APIRouter(prefix="/ocr", tags=["OCR"])

UPLOAD_DIR = os.getenv("UPLOAD_DIR", "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/procesar")
async def procesar_archivo(
    archivo: UploadFile = File(...),
    usuario_id: int = 1,
    db: Session = Depends(get_db)
):
    extension = os.path.splitext(archivo.filename)[1]
    nombre_unico = f"{uuid.uuid4()}{extension}"
    ruta_guardado = os.path.join(UPLOAD_DIR, nombre_unico)

    with open(ruta_guardado, "wb") as buffer:
        shutil.copyfileobj(archivo.file, buffer)

    resultado = procesar_documento(ruta_guardado, extension)

    nueva_solicitud = Solicitud(
        usuario_id=usuario_id,
        canal_entrada="sistema",
        tipo_entrada=resultado.get("metodo", "DESCONOCIDO"),
        contenido_original=archivo.filename,
        texto_extraido=resultado.get("texto", ""),
        estado="procesada" if resultado["exito"] else "error"
    )
    db.add(nueva_solicitud)
    db.commit()
    db.refresh(nueva_solicitud)

    return {
        "solicitud_id": nueva_solicitud.id,
        "archivo": archivo.filename,
        "exito": resultado["exito"],
        "error": resultado.get("error"),
        "texto_extraido": resultado.get("texto", "")
    }