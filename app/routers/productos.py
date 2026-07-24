from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload
from app.database import get_db
from app.models import Producto, Inventario, Categoria

router = APIRouter(prefix="/productos", tags=["Productos"])

@router.get("/")
def listar_productos(db: Session = Depends(get_db)):
    productos = db.query(Producto).options(
        joinedload(Producto.categoria),
        joinedload(Producto.inventario)
    ).filter(Producto.activo == True).all()

    return [
        {
            "id": p.id,
            "nombre": p.nombre,
            "marca": p.marca,
            "modelo": p.modelo,
            "descripcion": p.descripcion,
            "categoria": p.categoria.nombre if p.categoria else None,
            "stock_actual": p.inventario.stock_actual if p.inventario else 0,
            "precio_venta": float(p.inventario.precio_venta) if p.inventario else None
        }
        for p in productos
    ]

@router.get("/buscar")
def buscar_productos(q: str, db: Session = Depends(get_db)):
    productos = db.query(Producto).options(
        joinedload(Producto.inventario)
    ).filter(
        Producto.activo == True,
        Producto.nombre.ilike(f"%{q}%") |
        Producto.marca.ilike(f"%{q}%") |
        Producto.modelo.ilike(f"%{q}%")
    ).all()

    return [
        {
            "id": p.id,
            "nombre": p.nombre,
            "marca": p.marca,
            "stock_actual": p.inventario.stock_actual if p.inventario else 0,
            "precio_venta": float(p.inventario.precio_venta) if p.inventario else None
        }
        for p in productos
    ]

@router.get("/{producto_id}")
def obtener_producto(producto_id: int, db: Session = Depends(get_db)):
    producto = db.query(Producto).options(
        joinedload(Producto.categoria),
        joinedload(Producto.inventario)
    ).filter(Producto.id == producto_id).first()
    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return {
        "id": producto.id,
        "nombre": producto.nombre,
        "marca": producto.marca,
        "modelo": producto.modelo,
        "descripcion": producto.descripcion,
        "categoria": producto.categoria.nombre if producto.categoria else None,
        "stock_actual": producto.inventario.stock_actual if producto.inventario else 0,
        "precio_venta": float(producto.inventario.precio_venta) if producto.inventario else None
    }