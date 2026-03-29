from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from dotenv import load_dotenv
import os

# Buscar el contenido en el archivo .env y cargar su contenido como variables del sistema
load_dotenv()

# accede a la variable espicifica que se definio en el archivo .env
DATABASE_URL=os.getenv("DATABASE_URL")

# conexión fisica con POSTGRESSQL que mantiene conexiones reutilizables en lugar de lanzar una nueva con cada petición
engine = create_engine(DATABASE_URL)

# genera una sesion local que permite trabajar en la base de datos siempre que se necesite, los dos parametros extras permiten que yo controle los cambios que llegan a la base de datos
SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False
)


# esta sera la clase base de la que van a heredar todas las clases del proy, con esta herencia SLQalchemy ve que clases son tablas
class Base(DeclarativeBase):
    pass
# esta función la usara FastAPI para pasar la sesión al endpoint y hacer sus consultas necesarias hasta terminar, se usa el yield para no terminar todo
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()