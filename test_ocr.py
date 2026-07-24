from app.utils.ocr_service import procesar_documento

resultado = procesar_documento("uploads/prueba.png", ".png")
print("Éxito:", resultado["exito"])
print("Texto extraído:")
print(resultado["texto"])