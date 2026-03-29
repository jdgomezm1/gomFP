
from fastapi import FastAPI
from app.database import engine, Base

# Crea la instancia de FastAPI que sera la aplicación, los parametros se añaden automatica a una carpeta docs
app = FastAPI(
    title="gomFP API",
    description="API para gestión de presupuestos y finanzas personales",
    version="0.1.0"
)

# Cuando se inicia la app aqui se revisan todos los models que hereden de la Class Base y los usa para crear tablas de PostgreSql
Base.metadata.create_all(bind=engine)

# Esto es para verificar que el servidor funciona es como el "hola mundo"
# Crea un endpoint simple
@app.get("/")
def root():
    return {"status": "ok", "mensaje": "API gomFP funcionando"}