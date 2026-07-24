from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class LoginRequest(BaseModel):
    email: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str
    rol: str
    nombre: str

class ProductoResponse(BaseModel):
    id: int
    nombre: str
    marca: Optional[str]
    modelo: Optional[str]
    descripcion: Optional[str]
    categoria: Optional[str]
    stock_actual: Optional[int]
    precio_venta: Optional[float]

    class Config:
        from_attributes = True

class SolicitudCreate(BaseModel):
    canal_entrada: str
    tipo_entrada: str
    contenido_original: str
    texto_extraido: Optional[str]

class CotizacionCreate(BaseModel):
    solicitud_id: int
    cliente_nombre: str
    cliente_contacto: Optional[str]
    observaciones: Optional[str]

class DetalleCotizacionItem(BaseModel):
    producto_id: int
    proveedor_id: Optional[int]
    cantidad: int
    precio_unitario: float

class CotizacionResponse(BaseModel):
    id: int
    cliente_nombre: str
    estado: str
    total_estimado: Optional[float]
    created_at: datetime

    class Config:
        from_attributes = True