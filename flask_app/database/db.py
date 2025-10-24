from sqlalchemy import create_engine, Column, Integer, BigInteger, String, ForeignKey, DateTime, Text, Enum, func
from sqlalchemy.orm import sessionmaker, declarative_base, relationship
from datetime import datetime, timedelta


DB_NAME = "tarea2"
DB_USERNAME = "cc5002"
DB_PASSWORD = "programacionweb"
DB_HOST = "localhost"
DB_PORT = 3306

DATABASE_URL = f"mysql+pymysql://{DB_USERNAME}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

engine = create_engine(DATABASE_URL, echo=False, future=True)
SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()



#-----------------------------------------

class AvisoAdopcion(Base):
    __tablename__ = 'aviso_adopcion'

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    
    #DONDE
    comuna_id = Column(Integer, ForeignKey('comuna.id'), nullable=False)
    sector = Column(String(100), nullable=True)

    #CONTACTO
    nombre = Column(String(200), nullable=False)
    email = Column(String(100), nullable=False)
    celular = Column(String(200), nullable=True)

    #MASCOTA
    tipo = Column(Enum('gato', 'perro'), nullable=False)
    cantidad = Column(Integer, nullable=False)
    edad = Column(Integer, nullable=False)
    unidad_medida = Column(Enum('a', 'm'), nullable=False)
    fecha_entrega = Column(DateTime, nullable=False)
    descripcion = Column(Text, nullable=True)

    fecha_ingreso = Column(DateTime, default=datetime.now)

    comuna = relationship("Comuna", back_populates="avisos")
    contactos = relationship("ContactoAviso", back_populates="aviso")
    fotos = relationship("FotoAviso", back_populates="aviso")
    #comentarios = relationship("Comentario", back_populates="aviso")


class Region(Base):
    __tablename__ = 'region'

    id = Column(Integer, primary_key=True)
    nombre = Column(String(200), nullable=False)

    comunas = relationship("Comuna", back_populates="region")
    
    
class Comuna(Base):
    __tablename__ = 'comuna'

    id = Column(Integer, primary_key=True)
    nombre = Column(String(200), nullable=False)
    region_id = Column(Integer, ForeignKey('region.id'), nullable = False)

    avisos = relationship("AvisoAdopcion", back_populates="comuna")
    region = relationship("Region", back_populates="comunas")


class ContactoAviso(Base):
    __tablename__ = 'contactar_por'

    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(Enum('whatsapp', 'telegram', 'X', 'instagram', 'tiktok', 'otra'), nullable=False)
    identificador = Column(String(150), nullable = False)
    actividad_id = Column(Integer, ForeignKey('aviso_adopcion.id'), nullable=False)

    aviso = relationship("AvisoAdopcion", back_populates="contactos", foreign_keys=[actividad_id])


class FotoAviso(Base):
    __tablename__ ='foto'

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    ruta_archivo = Column(String(300), nullable=False)
    nombre_archivo = Column(String(300), nullable=False)
    actividad_id = Column(BigInteger, ForeignKey('aviso_adopcion.id'), nullable=False)
    
    aviso = relationship("AvisoAdopcion",  back_populates="fotos", foreign_keys=[actividad_id])


class Comentario(Base):
    __tablename__ = 'comentario'

    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(80), nullable=False)
    texto = Column(String(300), nullable=False)
    fecha = Column(DateTime, default=datetime.now, nullable=False)
    aviso_id = Column(Integer, ForeignKey('aviso_adopcion.id'), nullable=False)

    #aviso = relationship("AvisoAdopcion", back_populates="comentarios")



#-----------------------------------------

def getComuna_by_id(aviso_id):
    session = SessionLocal()
    aviso = session.query(AvisoAdopcion).filter_by(id=aviso_id).first()
    comuna_id = aviso.comuna_id
    comuna = session.query(Comuna).filter_by(id=comuna_id).first()
    session.close()
    return comuna

def getRegion_by_id(aviso_id):
    session = SessionLocal()
    comuna = getComuna_by_id(aviso_id)
    region_id = comuna.region_id
    region = session.query(Region).filter_by(id=region_id).first()
    session.close()
    return region

def getRegiones():
    session = SessionLocal()
    regiones = session.query(Region).order_by(Region.nombre).all()
    session.close()
    return regiones

def getComuna_by_Region(region_id):
    session = SessionLocal()
    comunas = session.query(Comuna).filter_by(region_id=region_id).order_by(Comuna.nombre).all()
    session.close()
    return comunas

def getAvisos_por_dia():
    session = SessionLocal()
    today = datetime.now().date()
    month = today - timedelta(days=30)

    dias = []
    diaActual = month
    while diaActual <= today:
        dias.append(diaActual)
        diaActual += timedelta(days=1)
    
    avisosXdia = session.query(
        func.date(AvisoAdopcion.fecha_ingreso).label("fecha"), 
        func.count(AvisoAdopcion.id).label("total")).filter(AvisoAdopcion.fecha_ingreso >= month).group_by(
        func.date(AvisoAdopcion.fecha_ingreso)).order_by(func.date(AvisoAdopcion.fecha_ingreso)).all()

    avisosDiarios = {aviso.fecha: aviso.total for aviso in avisosXdia}
    result = []
    for date in dias:
        result.append({"fecha": date.strftime("%Y-%m-%d"), "total": avisosDiarios.get(date, 0)})
    
    session.close()
    return result

def getAvisos_por_tipo():
    session = SessionLocal()
    avisosXtipo = session.query(AvisoAdopcion.tipo, func.count(AvisoAdopcion.id)).group_by(AvisoAdopcion.tipo).all()

    session.close()
    return [{"tipo": tipo, "total": total} for tipo, total in avisosXtipo]

def getAvisos_por_mes():
    session = SessionLocal()
    today = datetime.now()
    meses = []

    for i in range(11, -1, -1):
        month_date = today - timedelta(days=30*i)
        meses.append((month_date.year, month_date.month))

    avisosXmes = session.query(
        func.year(AvisoAdopcion.fecha_ingreso).label("anio"), 
        func.month(AvisoAdopcion.fecha_ingreso).label("mes"), 
        AvisoAdopcion.tipo, 
        func.count(AvisoAdopcion.id).label("total")).filter(AvisoAdopcion.fecha_ingreso >= (today - timedelta(days=365))).group_by(func.year(AvisoAdopcion.fecha_ingreso), 
        func.month(AvisoAdopcion.fecha_ingreso), 
        AvisoAdopcion.tipo).order_by(func.year(AvisoAdopcion.fecha_ingreso), 
        func.month(AvisoAdopcion.fecha_ingreso)).all()
    
    avisosMensual = {}
    for a, m, t, total in avisosXmes:
        key = f"{a}-{m:02d}"
        if key not in avisosMensual:
            avisosMensual[key] = {}
        avisosMensual[key][t.lower()] = total
    
    result = []    
    for year, month in meses:
        key = f"{year}-{month:02d}"
        month_data = avisosMensual.get(key, {})
        result.append({"anio": year, "mes": month, "tipo": "perro", "total": month_data.get("perro", 0)})
        result.append({"anio": year, "mes": month, "tipo": "gato", "total": month_data.get("gato", 0)})
    
    session.close()
    return result



#-----------------------------------------

def getAvisosPortada(max=5):
    session = SessionLocal()
    datosAvisos = session.query(AvisoAdopcion.id,
                                AvisoAdopcion.fecha_ingreso,
                                AvisoAdopcion.sector,
                                AvisoAdopcion.nombre,
                                AvisoAdopcion.email,
                                AvisoAdopcion.celular,
                                AvisoAdopcion.tipo,
                                AvisoAdopcion.cantidad,
                                AvisoAdopcion.edad,
                                AvisoAdopcion.unidad_medida,
                                AvisoAdopcion.fecha_entrega,
                                AvisoAdopcion.descripcion,
                                Comuna.nombre.label('comuna_nombre')).join(Comuna)
    
    avisos = datosAvisos.order_by(AvisoAdopcion.fecha_ingreso.desc()).limit(max).all()
    session.close()
    return avisos


def getPrimeraFoto(aviso_id):
    session = SessionLocal()
    foto = session.query(FotoAviso).filter_by(actividad_id=aviso_id).first()
    session.close()
    return foto

def getTablaAvisos(page=1, per_page=5):
    session = SessionLocal()
    offset = (page - 1) * per_page
    datosAvisos = session.query(AvisoAdopcion.id,
                                AvisoAdopcion.fecha_ingreso,
                                AvisoAdopcion.sector,
                                AvisoAdopcion.nombre,
                                AvisoAdopcion.email,
                                AvisoAdopcion.celular,
                                AvisoAdopcion.tipo,
                                AvisoAdopcion.cantidad,
                                AvisoAdopcion.edad,
                                AvisoAdopcion.unidad_medida,
                                AvisoAdopcion.fecha_entrega,
                                AvisoAdopcion.descripcion,
                                Comuna.nombre.label('comuna_nombre')).join(Comuna)
    
    totalAvisos = datosAvisos.count()
    avisos = datosAvisos.order_by(AvisoAdopcion.fecha_ingreso.desc()).offset(offset).limit(per_page).all()
    session.close()
    return {'avisos': avisos, 'totalAvisos': totalAvisos, 'page': page, 'per_page': per_page, 'totalPages': (totalAvisos + per_page - 1) // per_page}

def getTotalFotos(aviso_id):
    session = SessionLocal()
    n = session.query(FotoAviso).filter_by(actividad_id=aviso_id).count()
    return n

def getAvisoPorId(aviso_id):
    session = SessionLocal()
    datosAvisos = session.query(AvisoAdopcion.id,
                                AvisoAdopcion.fecha_ingreso,
                                AvisoAdopcion.sector,
                                AvisoAdopcion.nombre,
                                AvisoAdopcion.email,
                                AvisoAdopcion.celular,
                                AvisoAdopcion.tipo,
                                AvisoAdopcion.cantidad,
                                AvisoAdopcion.edad,
                                AvisoAdopcion.unidad_medida,
                                AvisoAdopcion.fecha_entrega,
                                AvisoAdopcion.descripcion,
                                Comuna.nombre.label('comuna_nombre')).join(Comuna)
    
    avisos = datosAvisos.filter(AvisoAdopcion.id == aviso_id).all()
    session.close()
    return avisos

def getFotos_by_aviso(aviso_id):
    session = SessionLocal()
    fotos = session.query(FotoAviso).filter_by(actividad_id=aviso_id).all()
    session.close()
    return fotos

def getContacto_by_aviso(aviso_id):
    session = SessionLocal()
    contactos = session.query(ContactoAviso).filter_by(actividad_id=aviso_id).all()
    session.close()
    return contactos

def getTotalAvisos():
    session = SessionLocal()
    total = session.query(AvisoAdopcion).count()
    session.close()
    return total

def getComentarios_by_aviso(aviso_id):
    session = SessionLocal()
    comment = session.query(Comentario).filter_by(aviso_id=aviso_id).order_by(Comentario.fecha.desc()).all()
    session.close()
    return comment



#-----------------------------------------

def createAviso(comuna_id, sector, nombre, email, celular, tipo, cantidad, edad, unidad_medida, fecha_entrega, descripcion):
    session = SessionLocal()
    fecha_dt = datetime.fromisoformat(fecha_entrega)
    newAviso = AvisoAdopcion(comuna_id=comuna_id, sector=sector, nombre=nombre, email=email, celular=celular, tipo=tipo, cantidad=cantidad, edad=edad, unidad_medida=unidad_medida, fecha_entrega=fecha_dt, descripcion=descripcion)

    session.add(newAviso)
    session.commit()

    aviso_id = newAviso.id

    session.close()

    return aviso_id

def createPic(ruta, nombre, actividad_id):
    session = SessionLocal()
    newPic = FotoAviso(ruta_archivo=ruta, nombre_archivo=nombre, actividad_id=actividad_id)

    session.add(newPic)
    session.commit()
    session.close()

def createContacto(nombre, identificador, actividad_id):
    session = SessionLocal()
    newContacto = ContactoAviso(nombre=nombre, identificador=identificador, actividad_id=actividad_id)

    session.add(newContacto)
    session.commit()
    session.close()

def createComment(nombre, texto, aviso_id):
    session = SessionLocal()
    comment = Comentario(nombre=nombre, texto=texto, aviso_id=aviso_id)
    session.add(comment)
    session.commit()
    session.refresh(comment)
    session.close()
    return comment  