
from sqlalchemy import String, DateTime, Numeric, Enum as SAEnum, ForeignKey, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
import enum
from app.database import Base
from app.models.moneda import Moneda
from sqlalchemy import Boolean
from app.models.categoria_gasto import CategoriaGasto
from app.models.presupuesto import Presupuesto

class EstadoTransaccion(enum.Enum):
    PENDIENTE  = "PENDIENTE"
    COMPLETADA = "COMPLETADA"
    CANCELADA  = "CANCELADA"

class TipoTransaccion(enum.Enum):
    INGRESO      = "INGRESO"
    GASTO        = "GASTO"
    TRANSFERENCIA = "TRANSFERENCIA"

class FuenteIngreso(enum.Enum):
    SALARIO   = "SALARIO"
    FREELANCE = "FREELANCE"
    INVERSION = "INVERSION"
    REGALO    = "REGALO"
    OTRO      = "OTRO"

class Transaccion(Base):
    __tablename__ = "transacciones"

    # Columns
    id:                    Mapped[int]              = mapped_column(primary_key=True, autoincrement=True)
    fecha:                 Mapped[DateTime]         = mapped_column(DateTime, server_default=func.now())
    monto:                 Mapped[float]            = mapped_column(Numeric(12, 2), nullable=False)
    descripcion:           Mapped[str]              = mapped_column(String(255), nullable=True)
    estado:                Mapped[EstadoTransaccion]= mapped_column(SAEnum(EstadoTransaccion), nullable=False, default=EstadoTransaccion.COMPLETADA)
    tasa_de_cambio:        Mapped[float]            = mapped_column(Numeric(12, 6), nullable=False, default=1.0)

    # Inheritance
    tipo:                  Mapped[TipoTransaccion]  = mapped_column(SAEnum(TipoTransaccion), nullable=False)

    # FKs
    cuenta_id:             Mapped[int]              = mapped_column(ForeignKey("cuentas_financieras.id"), nullable=False)
    moneda_id:             Mapped[int]              = mapped_column(ForeignKey("monedas.id"), nullable=False)

    # Relationships
    cuenta:                Mapped["CuentaFinanciera"] = relationship("CuentaFinanciera", back_populates="transacciones")
    moneda:                Mapped[Moneda]            = relationship("Moneda")
    categoria:   Mapped[CategoriaGasto] = relationship("CategoriaGasto")
    presupuesto: Mapped[Presupuesto]    = relationship("Presupuesto", back_populates="gastos")

    # Inheritance settings 
    __mapper_args__ = {
        "polymorphic_on": tipo,
        "polymorphic_identity": None
    }


class Ingreso(Transaccion):
    __tablename__ = "ingresos"

    id:      Mapped[int]          = mapped_column(ForeignKey("transacciones.id"), primary_key=True)
    fuente:  Mapped[FuenteIngreso] = mapped_column(SAEnum(FuenteIngreso), nullable=False)

    __mapper_args__ = {
        "polymorphic_identity": TipoTransaccion.INGRESO
    }


class Gasto(Transaccion):
    __tablename__ = "gastos"

    id:              Mapped[int]  = mapped_column(ForeignKey("transacciones.id"), primary_key=True)
    es_esencial:     Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

    # FKs
    categoria_id:    Mapped[int]  = mapped_column(ForeignKey("categorias_gasto.id"), nullable=True)
    presupuesto_id:  Mapped[int]  = mapped_column(ForeignKey("presupuestos.id"), nullable=True)

    __mapper_args__ = {
        "polymorphic_identity": TipoTransaccion.GASTO
    }


class Transferencia(Transaccion):
    __tablename__ = "transferencias"

    id:                  Mapped[int] = mapped_column(ForeignKey("transacciones.id"), primary_key=True)
    cuenta_destino_id:   Mapped[int] = mapped_column(ForeignKey("cuentas_financieras.id"), nullable=False)

    __mapper_args__ = {
        "polymorphic_identity": TipoTransaccion.TRANSFERENCIA
    }