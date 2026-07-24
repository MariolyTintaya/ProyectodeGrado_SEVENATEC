from sqlalchemy import Column, Integer, String, Boolean, Text, DECIMAL, TIMESTAMP, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class Usuario(Base):
    __tablename__ = "usuarios"
    id            = Column(Integer, primary_key=True)
    nombre        = Column(String(150))
    email         = Column(String(150), unique=True)
    password_hash = Column(Text)
    rol           = Column(String(30), default="personal")
    activo        = Column(Boolean, default=True)
    created_at    = Column(TIMESTAMP, server_default=func.now())

class Categoria(Base):
    __tablename__ = "categorias"
    id          = Column(Integer, primary_key=True)
    nombre      = Column(String(100))
    descripcion = Column(Text)
    productos   = relationship("Producto", back_populates="categoria")

class Producto(Base):
    __tablename__ = "productos"
    id           = Column(Integer, primary_key=True)
    categoria_id = Column(Integer, ForeignKey("categorias.id"))
    nombre       = Column(String(200))
    marca        = Column(String(100))
    modelo       = Column(String(100))
    descripcion  = Column(Text)
    activo       = Column(Boolean, default=True)
    created_at   = Column(TIMESTAMP, server_default=func.now())
    categoria    = relationship("Categoria", back_populates="productos")
    inventario   = relationship("Inventario", back_populates="producto", uselist=False)

class Inventario(Base):
    __tablename__ = "inventario"
    id           = Column(Integer, primary_key=True)
    producto_id  = Column(Integer, ForeignKey("productos.id"), unique=True)
    stock_actual = Column(Integer, default=0)
    stock_minimo = Column(Integer, default=5)
    precio_costo = Column(DECIMAL(10,2))
    precio_venta = Column(DECIMAL(10,2))
    updated_at   = Column(TIMESTAMP, server_default=func.now())
    producto     = relationship("Producto", back_populates="inventario")

class Proveedor(Base):
    __tablename__ = "proveedores"
    id       = Column(Integer, primary_key=True)
    nombre   = Column(String(150))
    contacto = Column(String(100))
    telefono = Column(String(20))
    email    = Column(String(150))
    activo   = Column(Boolean, default=True)

class Solicitud(Base):
    __tablename__ = "solicitudes"
    id                 = Column(Integer, primary_key=True)
    usuario_id         = Column(Integer, ForeignKey("usuarios.id"))
    canal_entrada      = Column(String(30), default="whatsapp")
    tipo_entrada       = Column(String(20))
    contenido_original = Column(Text)
    texto_extraido     = Column(Text)
    estado             = Column(String(30), default="pendiente")
    created_at         = Column(TIMESTAMP, server_default=func.now())
    cotizacion         = relationship("Cotizacion", back_populates="solicitud", uselist=False)

class Cotizacion(Base):
    __tablename__ = "cotizaciones"
    id               = Column(Integer, primary_key=True)
    solicitud_id     = Column(Integer, ForeignKey("solicitudes.id"))
    usuario_id       = Column(Integer, ForeignKey("usuarios.id"))
    cliente_nombre   = Column(String(150))
    cliente_contacto = Column(String(100))
    estado           = Column(String(30), default="borrador")
    total_estimado   = Column(DECIMAL(10,2))
    observaciones    = Column(Text)
    created_at       = Column(TIMESTAMP, server_default=func.now())
    aprobado_en      = Column(TIMESTAMP, nullable=True)
    solicitud        = relationship("Solicitud", back_populates="cotizacion")
    detalles         = relationship("DetalleCotizacion", back_populates="cotizacion")

class DetalleCotizacion(Base):
    __tablename__ = "detalle_cotizacion"
    id              = Column(Integer, primary_key=True)
    cotizacion_id   = Column(Integer, ForeignKey("cotizaciones.id"))
    producto_id     = Column(Integer, ForeignKey("productos.id"))
    proveedor_id    = Column(Integer, ForeignKey("proveedores.id"), nullable=True)
    cantidad        = Column(Integer)
    precio_unitario = Column(DECIMAL(10,2))
    subtotal        = Column(DECIMAL(10,2))
    disponible      = Column(Boolean, default=True)
    cotizacion      = relationship("Cotizacion", back_populates="detalles")