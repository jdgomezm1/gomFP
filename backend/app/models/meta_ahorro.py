
from sqlalchemy import String, Numeric, Date, Enum as SAEnum, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
import enum
from app.database import Base
from app.models.usuario import Usuario

class EstadoMeta(enum.Enum):
    EN_PROGRESO = "EN_PROGRESO"
    COMPLETADA  = "COMPLETADA"
    ABANDONADA  = "ABANDONADA"

class MetaAhorro(Base):
    __tablename__ = "metas_ahorro"

    # ── Columnas ─────────────────────────────────────────
    id:              Mapped[int]       = mapped_column(primary_key=True, autoincrement=True)
    nombre:          Mapped[str]       = mapped_column(String(100), nullable=False)
    monto_objetivo:  Mapped[float]     = mapped_column(Numeric(12, 2), nullable=False)
    fecha_limite:    Mapped[Date]      = mapped_column(Date, nullable=True)
    estado:          Mapped[EstadoMeta]= mapped_column(SAEnum(EstadoMeta), nullable=False, default=EstadoMeta.EN_PROGRESO)

    # ── Claves foráneas ───────────────────────────────────
    usuario_id:          Mapped[int] = mapped_column(ForeignKey("usuarios.id"), nullable=False)
    cuenta_asociada_id:  Mapped[int] = mapped_column(ForeignKey("cuentas_financieras.id"), nullable=True)

    # ── Relaciones ────────────────────────────────────────
    usuario:         Mapped[Usuario]              = relationship("Usuario")
    cuenta_asociada: Mapped["CuentaFinanciera"]   = relationship("CuentaFinanciera")