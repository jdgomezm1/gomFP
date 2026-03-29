
from sqlalchemy import String, Boolean, Date, Enum as SAEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from sqlalchemy import ForeignKey
import enum
from app.database import Base
from app.models.moneda import Moneda
from app.models.usuario import Usuario

class TipoCuenta(enum.Enum):
    EFECTIVO          = "EFECTIVO"
    CUENTA_BANCARIA   = "CUENTA_BANCARIA"
    TARJETA_CREDITO   = "TARJETA_CREDITO"
    BILLETERA_DIGITAL = "BILLETERA_DIGITAL"

class CuentaFinanciera(Base):
    __tablename__ = "cuentas_financieras"
    
    # Columns
    id:             Mapped[int]          = mapped_column(primary_key=True, autoincrement=True)
    nombre:         Mapped[str]          = mapped_column(String(100), nullable=False)
    tipo:           Mapped[TipoCuenta]   = mapped_column(SAEnum(TipoCuenta), nullable=False)
    activa:         Mapped[bool]         = mapped_column(Boolean, default=True, nullable=False)
    fecha_apertura: Mapped[Date]         = mapped_column(Date, server_default=func.now())

    # FKs
    usuario_id:     Mapped[int]          = mapped_column(ForeignKey("usuarios.id"), nullable=False)
    moneda_id:      Mapped[int]          = mapped_column(ForeignKey("monedas.id"), nullable=False)

    # Relationships
    usuario:        Mapped[Usuario]      = relationship("Usuario", back_populates="cuentas")
    moneda:         Mapped[Moneda]       = relationship("Moneda")
    transacciones:  Mapped[list["Transaccion"]] = relationship("Transaccion", back_populates="cuenta")
    # El tipado de mapa se pone como String y no como Class para evitar problemas de importación en relaciones circulares, con el tipado en Str alembic resuelve por afuera la clase de referencia