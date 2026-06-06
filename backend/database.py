from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session

# 1. Configuración de la Base de Datos
SQLALCHEMY_DATABASE_URL = "sqlite:///./sql_app.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# 2. Definición del Modelo de Usuario (La Tabla)
class Usuario(Base):
    __tablename__ = "usuarios"

    num_control = Column(String, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    semestre = Column(String)
    especialidad = Column(String)
    edad = Column(Integer)
    contrasena = Column(String, nullable=False)

# 3. Funciones de Control
def inicializar_bd():
    """Crea la tabla si no existe en sql_app.db"""
    Base.metadata.create_all(bind=engine)
    print("Base de datos e hilos inicializados en un solo archivo.")

def guardar_usuario_db(num_control: str, nombre: str, semestre: str, especialidad: str, edad: int, contrasena: str):
    """Guarda al alumno directamente usando los parámetros individuales"""
    db: Session = SessionLocal()
    try:
        # Verificar si ya existe el número de control
        usuario_existente = db.query(Usuario).filter(Usuario.num_control == num_control).first()
        if usuario_existente:
            return False
        
        # Crear e insertar nuevo registro
        nuevo_usuario = Usuario(
            num_control=num_control,
            nombre=nombre,
            semestre=semestre,
            especialidad=especialidad,
            edad=edad,
            contrasena=contrasena
        )
        db.add(nuevo_usuario)
        db.commit()
        return True
    except Exception as e:
        print(f"Error al registrar: {e}")
        db.rollback()
        return False
    finally:
        db.close()