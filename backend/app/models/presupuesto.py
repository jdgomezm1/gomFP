
from sqlalchemy import String, Numeric, Date, Enum as SAEnum, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
import enum
from app.database import Base
from app.models.usuario import Usuario
from app.models.categoria_gasto import CategoriaGasto

class EstadoPresupuesto(enum.Enum):
    ACTIVO   = "ACTIVO"
    CERRADO  = "CERRADO"
    EXCEDIDO = "EXCEDIDO"

class Presupuesto(Base):
    __tablename__ = "presupuestos"

    # Columns
    id:            Mapped[int]              = mapped_column(primary_key=True, autoincrement=True)
    nombre:        Mapped[str]              = mapped_column(String(100), nullable=False)
    monto_limite:  Mapped[float]            = mapped_column(Numeric(12, 2), nullable=False)
    fecha_inicio:  Mapped[Date]             = mapped_column(Date, nullable=False)
    fecha_fin:     Mapped[Date]             = mapped_column(Date, nullable=False)
    estado:        Mapped[EstadoPresupuesto]= mapped_column(SAEnum(EstadoPresupuesto), nullable=False, default=EstadoPresupuesto.ACTIVO)

    # FKs
    usuario_id:    Mapped[int]  = mapped_column(ForeignKey("usuarios.id"), nullable=False)
    categoria_id:  Mapped[int]  = mapped_column(ForeignKey("categorias_gasto.id"), nullable=True)

    # Relationships
    usuario:       Mapped[Usuario]       = relationship("Usuario")
    categoria:     Mapped[CategoriaGasto] = relationship("CategoriaGasto")
    gastos:        Mapped[list["Gasto"]] = relationship("Gasto", back_populates="presupuesto")