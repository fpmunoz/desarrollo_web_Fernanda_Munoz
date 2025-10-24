import re
import filetype
from datetime import datetime, timedelta

#DONDE
def validate_region(value):
    return value

def validate_comuna(value):
    return value

def validate_sector(value):
    if value is None:
        return True
    return len(value)<= 100


#CONTACTO
def validate_username(value):
    if value is None:
        return False
    return value and len(value)>=3 and len(value)<=200

def validate_email(value):
    if value is None:
        return False
    patron_email = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(patron_email, value)) and len(value)<=100

def validate_celu(value):
    if value is None:
        return True
    if not value:
        return True
    return bool(re.match(r'^[\d\s\+\-\(\)]{6,20}$', value))


#MASCOTA
def validate_tipo(value):
    if value is None:
        return False
    return value in ['perro', 'gato']

def validate_cantidad(value):
    if value is None:
        return False
    return int(value)>0

def validate_edad(value):
    if value is None:
        return False
    return int(value)>0

def validate_medida(value):
    if value is None:
        return False
    return value in ['m', 'a']

def validate_entrega(value):
    if value is None:
        return False
    return True

def validate_descripcion(value):
    if value is None:
        return True
    return len(value)<=1000



#--------------------------------------

def validate_pics(imgs):
    ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif"}
    ALLOWED_MIMETYPES = {"image/jpeg", "image/png", "image/gif"}
    if imgs is None:
        return False
    
    for img in imgs:
        if img.filename == "":
            return False
    
        ftype_guess = filetype.guess(img)
        if ftype_guess.extension not in     ALLOWED_EXTENSIONS:
            return False
        if ftype_guess.mime not in ALLOWED_MIMETYPES:
            return False
        
    return True



#--------------------------------------

def validate_aviso(region, comuna, sector, nombre, email, celular, tipo, cantidad, edad, unidad_medida, fecha_entrega, descripcion):
    error = ""

    #DONDE
    if validate_region(region) == False:
        error += "Region no válida.<br>"

    if validate_comuna(comuna) == False:
        error += "Comuna no válida.<br>"
    
    if validate_sector(sector) == False:
        error += "Sector no válido.<br>"

    #CONTACTO
    if validate_username(nombre) == False:
        error += "Nombre no válido.<br>"

    if validate_email(email) == False:
        error += "Correo no válido.<br>"

    if validate_celu(celular) == False:
        error += "Teléfono no válido.<br>"

    
    #MASCOTA
    if validate_tipo(tipo) == False:
        error += "Tipo de animal no válido.<br>"
    
    if validate_cantidad(cantidad) == False:
        error += "Cantidad de animales no válida.<br>"

    if validate_edad(edad) == False:
        error += "Edad no válida.<br>"
    
    if validate_medida(unidad_medida) == False:
        error += "Medida de edad no válida.<br>"

    if validate_entrega(fecha_entrega) == False:
        error += "Fecha de entrega no válida.<br>"
    
    if validate_descripcion(descripcion) == False:
        error += "Descripción no válida.<br>"

    
    return error=="", error