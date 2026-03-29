from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base

class Moneda(Base):
    __tablename__ = "monedas"
    
    # Columns
    id:       Mapped[int]  = mapped_column(primary_key=True, autoincrement=True)
    codigo:   Mapped[str]  = mapped_column(String(3), unique=True, nullable=False)
    nombre:   Mapped[str]  = mapped_column(String(50), nullable=False)
    simbolo:  Mapped[str]  = mapped_column(String(5), nullable=False)
    