from sqlalchemy import String, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from app.database import Base
from app.models.moneda import  Moneda

class Usuario(Base):
    __tablename__ = "usuarios"

    # Columns
    id:                    Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nombre:                Mapped[str] = mapped_column(String(100), nullable=False)
    email:                 Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    password_hash:         Mapped[str] = mapped_column(String(255), nullable=False)
    zona_horaria:          Mapped[str] = mapped_column(String(50), nullable=False, default="America/Bogota")
    fecha_registro:        Mapped[DateTime] = mapped_column(DateTime, server_default=func.now())
    
    #Relationships
    moneda_principal_id:   Mapped[int] = mapped_column(ForeignKey("monedas.id"), nullable=False)
    moneda_principal:      Mapped[Moneda] = relationship("Moneda")
    cuentas: Mapped[list["CuentaFinanciera"]] = relationship("CuentaFinanciera", back_populates="usuario")