from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Usuario
from app.schemas import LoginRequest, TokenResponse
from app.utils.security import verify_password, create_token, hash_password

router = APIRouter(prefix="/auth", tags=["Autenticación"])

@router.post("/login", response_model=TokenResponse)
def login(request: LoginRequest, db: Session = Depends(get_db)):
    usuario = db.query(Usuario).filter(Usuario.email == request.email).first()
    if not usuario or not verify_password(request.password, usuario.password_hash):
        raise HTTPException(status_code=401, detail="Credenciales incorrectas")
    if not usuario.activo:
        raise HTTPException(status_code=403, detail="Usuario inactivo")
    token = create_token({"sub": str(usuario.id), "rol": usuario.rol})
    return {
        "access_token": token,
        "token_type": "bearer",
        "rol": usuario.rol,
        "nombre": usuario.nombre
    }

@router.post("/setup-admin")
def crear_admin(db: Session = Depends(get_db)):
    existe = db.query(Usuario).filter(Usuario.email == "gerente@sevenatec.com").first()
    if existe:
        existe.password_hash = hash_password("admin123")
        db.commit()
        return {"mensaje": "Password actualizado"}
    admin = Usuario(
        nombre="Gerente SevenAtec",
        email="gerente@sevenatec.com",
        password_hash=hash_password("admin123"),
        rol="gerente"
    )
    personal = Usuario(
        nombre="Personal Cotizaciones",
        email="personal@sevenatec.com",
        password_hash=hash_password("personal123"),
        rol="personal"
    )
    db.add(admin)
    db.add(personal)
    db.commit()
    return {"mensaje": "Usuarios creados correctamente"}