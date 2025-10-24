from flask import Flask, request, render_template, redirect, url_for, jsonify
from utils.validations import validate_aviso, validate_pics
from database import db
from werkzeug.utils import secure_filename
import hashlib
import filetype
import os

UPLOAD_FOLDER = 'static/uploads'

app = Flask(__name__)

app.secret_key = "apps_web_key"
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1000 * 1000



#--------------------------------------

@app.route("/")
def portada():
    avisos = db.getAvisosPortada(5)
    avisosLista = []

    for aviso in avisos:
        foto = db.getPrimeraFoto(aviso.id)
        ruta_foto = f"static/uploads/{foto.ruta_archivo}"

        if aviso.unidad_medida == 'a':
            unidad = 'Años'
        else:
            unidad = 'Meses'
        
        avisosLista.append({
            'fecha': aviso.fecha_ingreso.strftime("%Y/%m/%d<br>%H:%M"),
            'comuna': aviso.comuna_nombre,
            'sector': aviso.sector if aviso.sector else 'No especificado',
            'mascota_info': f"{aviso.cantidad} {aviso.tipo}{'s' if aviso.cantidad > 1 else ''}<br>{aviso.edad} {unidad}",
            'foto': ruta_foto
        })

    return render_template("portadaT1.html", avisos=avisosLista)



#--------------------------------------

@app.route("/avisoAdop", methods=["GET", "POST"])

def avisoAdop():   
    if request.method == "GET":
        regiones = db.getRegiones()
        return render_template("avisoAdop.html", regiones=regiones)
    

    if request.method == "POST":
        #DONDE
        region_id = request.form.get("region")
        comuna_id = request.form.get("comuna")
        sector = request.form.get("sector")

        #CONTACTO
        nombre = request.form.get("names")
        email = request.form.get("email")
        telefono = request.form.get("cell")
        wspUser = request.form.get("wspUser")
        telegramUser = request.form.get("telegramUser")
        xUser = request.form.get("xUser")
        igUser = request.form.get("igUser")
        tiktokUser = request.form.get("tiktokUser")
        otroRed = request.form.get("otroRed")
        otroUser = request.form.get("otroUser")

        #MASCOTA
        tipo = request.form.get("tipo")
        cantidad = request.form.get("cantidad")
        edad = request.form.get("edad")
        unidad_medida = request.form.get("medida")
        fecha_entrega = request.form.get("entrega")
        descripcion = request.form.get("descripcion")

        pics = request.files.getlist("fotos[]")

    
        #--------------------------------------
        valido, error = validate_aviso(region=region_id, comuna=comuna_id, sector=sector, nombre=nombre, email=email, celular=telefono, tipo=tipo, cantidad=cantidad, edad=edad, unidad_medida=unidad_medida, fecha_entrega=fecha_entrega, descripcion=descripcion)

        if valido == False:
            regiones = db.getRegiones()
            return render_template("avisoAdop.html", error=error, regiones=regiones)
        
        if validate_pics(pics) == False:
            regiones = db.getRegiones()
            error = "Las imagenes no son válidas. <br>"
            return render_template("avisoAdop.html", error=error, regiones=regiones)
        
    
        #--------------------------------------
        lista_img = []

        for pic in pics:
            if pic and pic.filename !="":
                _filename = hashlib.sha256(secure_filename(pic.filename).encode("utf-8")).hexdigest()

                _extension = filetype.guess(pic).extension
            
                img_filename = f"{_filename}.{_extension}"

                pic.save(os.path.join(app.config["UPLOAD_FOLDER"], img_filename))
                lista_img.append(img_filename)
            
    
        #--------------------------------------
    
        aviso_id = db.createAviso(comuna_id=comuna_id, sector=sector, nombre=nombre, email=email, celular=telefono, tipo=tipo, cantidad=cantidad, edad=edad, unidad_medida=unidad_medida, fecha_entrega=fecha_entrega, descripcion=descripcion)

        for img_filename in lista_img:
            db.createPic(ruta=img_filename, nombre=img_filename, actividad_id=aviso_id)


        if request.form.get("wsp") and wspUser:
            db.createContacto(nombre='whatsapp', identificador=wspUser, actividad_id=aviso_id)     
        if request.form.get("telegram") and telegramUser:
            db.createContacto(nombre='telegram', identificador=telegramUser, actividad_id=aviso_id)
        if request.form.get("x") and xUser:
            db.createContacto(nombre='X', identificador=xUser, actividad_id=aviso_id)
        if request.form.get("ig") and igUser:
            db.createContacto(nombre='instagram', identificador=igUser, actividad_id=aviso_id)
        if request.form.get("tiktok") and tiktokUser:
            db.createContacto(nombre='tiktok', identificador=tiktokUser, actividad_id=aviso_id)
        if request.form.get("otro") and otroUser and otroRed:
            db.createContacto(nombre='otra', identificador=f"{otroRed}: {otroUser}", actividad_id=aviso_id)

        return render_template("avisoAdop.html", success="Hemos recibido la información para el Aviso de Adopción<br> ¡Muchas Gracias!")




#--------------------------------------

@app.route("/listaAdop")
@app.route("/listaAdop/<int:page>")
def listaAdop(page=1):
    datosPage = db.getTablaAvisos(page=page, per_page=5)
    avisos = datosPage['avisos']
    avisosLista = []

    for aviso in avisos:
        totalFotos = db.getTotalFotos(aviso.id)

        if aviso.unidad_medida == 'a':
            unidad = 'Años'
        else:
            unidad = 'Meses'
        
        avisosLista.append({
            'id': aviso.id,
            'fechaIng': aviso.fecha_ingreso.strftime("%Y/%m/%d<br>%H:%M"),
            'fechaPub': aviso.fecha_entrega.strftime("%Y/%m/%d<br>%H:%M"),
            'comuna': aviso.comuna_nombre,
            'sector': aviso.sector if aviso.sector else 'No especificado',
            'mascota_info': f"{aviso.cantidad} {aviso.tipo}{'s' if aviso.cantidad > 1 else ''}<br>{aviso.edad} {unidad}",
            'nombre': aviso.nombre,
            'totFotos': totalFotos
        })

    return render_template("listaAdop.html", avisos=avisosLista, paginas=datosPage, current_page=page)



#--------------------------------------

@app.route("/detalleAdop/<int:aviso_id>")
def detallesAdop(aviso_id):
    avisos = db.getAvisoPorId(aviso_id=aviso_id)
    
    if not avisos or len(avisos) == 0:
        return "Aviso no encontrado", 404
    
    aviso = avisos[0]
    fotos = db.getFotos_by_aviso(aviso_id)
    contactos = db.getContacto_by_aviso(aviso_id)
    
    if aviso.unidad_medida == 'a':
        unidad = 'Años'
    else:
        unidad = 'Meses'
    
    aviso_data = {
        'id': aviso.id,
        'fechaIng': aviso.fecha_ingreso.strftime("%Y/%m/%d<br>%H:%M"),
        'fechaPub': aviso.fecha_entrega.strftime("%Y/%m/%d<br>%H:%M"),
        'comuna': aviso.comuna_nombre,
        'sector': aviso.sector if aviso.sector else 'No especificado',
        'mascota_info': f"{aviso.cantidad} {aviso.tipo}{'s' if aviso.cantidad > 1 else ''}<br>{aviso.edad} {unidad}",
        'nombre': aviso.nombre,
        'correo': aviso.email,
        'celular': aviso.celular if aviso.celular else 'No especificado',
        'descripcion': aviso.descripcion if aviso.descripcion else 'Sin descripción',
        'totFotos': len(fotos),
        'fotos': fotos,
        'contactos': contactos
    }

    return render_template("detallesAdop.html", aviso=aviso_data, fotos=fotos) 


@app.route("/api/comentarios/<int:aviso_id>", methods=['GET'])
def getComentarios(aviso_id):
    comments = db.getComentarios_by_aviso(aviso_id)
    return jsonify([{'id': c.id,
                     'nombre': c.nombre,
                     'texto': c.texto,
                     'fecha': c.fecha.strftime("%d/%m/%Y %H:%M")} for c in comments])


@app.route("/api/comentarios", methods=['POST'])
def postComentarios():
    info = request.get_json()
    nombre = info.get('nombre')
    texto = info.get('texto')
    aviso_id = info.get('aviso_id')

    if not nombre or not texto:
        return jsonify({'error': 'Faltan datos'}), 400
    
    newComment = db.createComment(nombre, texto, aviso_id)
    return jsonify({'id': newComment.id,
                     'nombre': newComment.nombre,
                     'texto': newComment.texto,
                     'fecha': newComment.fecha.strftime("%d/%m/%Y %H:%M")}), 201


#--------------------------------------

@app.route("/estadistica")
def estadistica():
    return render_template("estadistica.html")



#--------------------------------------

@app.route("/linea-stats")
def lineaStats():
    stats = db.getAvisos_por_dia()
    return jsonify(stats)


@app.route("/torta-stats")
def tortaStats():
    stats = db.getAvisos_por_tipo()
    return jsonify(stats)


@app.route("/barras-stats")
def barrasStats():
    stats = db.getAvisos_por_mes()
    return jsonify(stats)



#--------------------------------------

@app.route("/get-comunas")
def getComunas():
    region_id = request.args.get("region_id", type=int)
    if not region_id:
        return jsonify([])
    
    comunas = db.getComuna_by_Region(region_id)
    comunasList = [{"id": c.id, "nombre": c.nombre} for c in comunas]

    return jsonify(comunasList)



#--------------------------------------

if __name__ == "__main__":
    app.run(debug=True)