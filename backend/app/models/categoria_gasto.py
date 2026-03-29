
from sqlalchemy import String, Boolean, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base
from app.models.usuario import Usuario

class CategoriaGasto(Base):
    __tablename__ = "categorias_gasto"

    # Columns
    id:               Mapped[int]  = mapped_column(primary_key=True, autoincrement=True)
    nombre:           Mapped[str]  = mapped_column(String(100), nullable=False)
    descripcion:      Mapped[str]  = mapped_column(String(255), nullable=True)
    color:            Mapped[str]  = mapped_column(String(7), nullable=True)
    icono:            Mapped[str]  = mapped_column(String(50), nullable=True)
    es_personalizada: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

    # Autoreference for inheritance betwen different types of expenses
    categoria_padre_id: Mapped[int] = mapped_column(ForeignKey("categorias_gasto.id"), nullable=True)
    categoria_padre:    Mapped["CategoriaGasto"] = relationship("CategoriaGasto", remote_side="CategoriaGasto.id", back_populates="subcategorias")
    subcategorias:      Mapped[list["CategoriaGasto"]] = relationship("CategoriaGasto", back_populates="categoria_padre")

    # FKs
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"), nullable=True)
    usuario:    Mapped[Usuario] = relationship("Usuario")