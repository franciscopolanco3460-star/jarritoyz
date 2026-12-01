from flask import Flask, render_template, url_for, request, redirect, flash
from flask_mysqldb import MySQL
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from config import config
from models.entities.User import User
from models.ModelUser import ModelUser
from werkzeug.security import generate_password_hash
from flask_mail import Mail
from flask_weasyprint import HTML, render_pdf
from werkzeug.utils import secure_filename
from datetime import datetime
import os

jarritohatsApp = Flask(__name__)
adminUsuarios  = LoginManager(jarritohatsApp)
jarritohatsApp.config.from_object(config['development'])
jarritohatsApp.config.from_object(config['mail'])
db = MySQL(jarritohatsApp)
mail = Mail(jarritohatsApp)

@adminUsuarios.user_loader
def agregarUsuario(id):
    return ModelUser.get_by_id(db, id)

@jarritohatsApp.route('/')
def home():
    return render_template('home.html')

@jarritohatsApp.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        nombre = request.form['nombre']
        correo = request.form['correo']
        clave  = request.form['clave']
        claveCifrada = generate_password_hash(clave)
        regUsuario = db.connection.cursor()
        regUsuario.execute("INSERT INTO usuario (nombre, correo, clave) VALUES (%s,%s,%s)", (nombre,correo,claveCifrada))
        db.connection.commit()
        return render_template('home.html')
    else:
        return render_template('signup.html')

@jarritohatsApp.route('/signin', methods = ['GET', 'POST'])
def signin():
    if request.method == 'POST':
        usuario = User(0, None, request.form['correo'], request.form['clave'], None)
        usuarioAutenticado = ModelUser.signin(db, usuario)
        if usuarioAutenticado is not None:
            if usuarioAutenticado.clave:
                login_user(usuarioAutenticado)
                if usuarioAutenticado.perfil == 'A':
                   if usuarioAutenticado.perfil == 'A':
                    return redirect(url_for('home_admin'))
                else:
                    return redirect(url_for('home_user'))
            else:
                flash('Contraseña incorrecta')
                return redirect(url_for('home'))
        else:
            flash('Usuario inexistente')
            return redirect(url_for('home'))

@jarritohatsApp.route('/signout', methods=['GET', 'POST'])
def signout(): 
    logout_user()
    return redirect(url_for('home'))


@jarritohatsApp.route('/home_admin', methods=['GET', 'POST'])
@login_required
def home_admin():
    if current_user.perfil == 'A':
        return render_template('home_admin.html')
    else:
        return redirect(url_for('home'))
     
@jarritohatsApp.route('/home_user', methods=['GET', 'POST'])
@login_required
def home_user():
    if current_user.perfil == 'U':
        selProducto = db.connection.cursor()
        selProducto.execute("SELECT * FROM producto")
        p = selProducto.fetchall()
        selProducto.close()
        return render_template('home_user.html', productos=p)
    else:
        return render_template('home_user.html')

@jarritohatsApp.route('/sUsuario', methods=['GET', 'POST'])
@login_required
def sUsuario():
    selUsuario = db.connection.cursor()
    selUsuario.execute("SELECT * FROM usuario")
    u = selUsuario.fetchall()
    selUsuario.close()
    return render_template('users.html', usuarios=u)

@jarritohatsApp.route('/iUsuario', methods=['GET', 'POST'])
def iUsuario(): 
    if request.method == 'POST':
        nombre = request.form['nombre']
        correo = request.form['correo']
        clave  = request.form['clave']
        claveCifrada = generate_password_hash(clave)
        perfil = request.form['perfil']
        regUsuario = db.connection.cursor()
        regUsuario.execute("INSERT INTO usuario (nombre, correo, clave, perfil) VALUES (%s, %s, %s, %s)", (nombre, correo, claveCifrada, perfil))
        db.connection.commit()
        regUsuario.close()
        flash('Usuario Registrado Satisfactoriamente')
        return redirect(url_for('sUsuario'))
    else:
        return render_template('users.html')

    
@jarritohatsApp.route('/uUsuario/<int:id>', methods=['GET', 'POST'])
@login_required
def uUsuario(id): 
        if request.method == 'POST':
            nombre = request.form['nombre']
            correo = request.form['correo']
            perfil = request.form['perfil']
            actUsuario = db.connection.cursor()
            actUsuario.execute("UPDATE usuario SET nombre=%s, correo=%s, perfil=%s WHERE id=%s",(nombre,correo,perfil,id))
            db.connection.commit()
            actUsuario.close()
            flash('Usuario editado')
            return redirect(url_for('sUsuario'))
        else:    
                return render_template('users.html')
    

@jarritohatsApp.route('/dUsuario/<int:id>', methods=['GET', 'POST'])
@login_required
def dUsuario(id): 
        if request.method == 'POST':
            delUsuario=db.connection.cursor()
            delUsuario.execute("DELETE FROM usuario WHERE id=%s",(id,))
            db.connection.commit()
            delUsuario.close()
            flash ('usuario eleminado')
            return redirect(url_for('sUsuario'))
        else:
            return render_template('users.html')

@jarritohatsApp.route('/sProducto', methods=['GET', 'POST'])
@login_required
def sProducto():
    if current_user.perfil == 'A':
        selProducto = db.connection.cursor()
        selProducto.execute("SELECT * FROM producto")
        p = selProducto.fetchall()
        selProducto.close()
        return render_template('producto.html', productos=p)
    else:
        return redirect(url_for('home'))

@jarritohatsApp.route('/iProducto', methods=['GET', 'POST'])
@login_required
def iProducto():
    if current_user.perfil != 'A':
        return redirect(url_for('home'))
    if request.method == 'POST':
        nombre      = request.form['nombre']
        descripcion = request.form['descripcion']
        categoria   = request.form['categoria']
        precio      = request.form['precio']
        color       = request.form['color']
        talla       = request.form['talla']
        stock       = request.form['stock']
        archivo     = request.files['imagen']
        imagen      = secure_filename(archivo.filename)
        archivo.save(os.path.join(jarritohatsApp.root_path, 'static', 'img', imagen))
        regProducto = db.connection.cursor()
        regProducto.execute("INSERT INTO producto (nombre, descripcion, categoria, precio, color, talla, stock, imagen) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)", (nombre, descripcion, categoria, precio, color, talla, stock, imagen))
        db.connection.commit()
        regProducto.close()
        flash('Producto registrado satisfactoriamente')
        return redirect(url_for('sProducto'))
    else:
        return redirect(url_for('sProducto'))

@jarritohatsApp.route('/uProducto/<int:id>', methods=['GET', 'POST'])
@login_required
def uProducto(id):
    if current_user.perfil != 'A':
        return redirect(url_for('home'))
    if request.method == 'POST':
        nombre      = request.form['nombre']
        descripcion = request.form['descripcion']
        categoria   = request.form['categoria']
        precio      = request.form['precio']
        color       = request.form['color']
        talla       = request.form['talla']
        stock       = request.form['stock']
        archivo     = request.files['imagen']
        actProducto = db.connection.cursor()
        if archivo and archivo.filename != '':
            imagen = secure_filename(archivo.filename)
            archivo.save(os.path.join(jarritohatsApp.root_path, 'static', 'img', imagen))
            actProducto.execute("UPDATE producto SET nombre=%s, descripcion=%s, categoria=%s, precio=%s, color=%s, talla=%s, stock=%s, imagen=%s WHERE idproducto=%s", (nombre, descripcion, categoria, precio, color, talla, stock, imagen, id))
        else:
            actProducto.execute("UPDATE producto SET nombre=%s, descripcion=%s, categoria=%s, precio=%s, color=%s, talla=%s, stock=%s WHERE idproducto=%s", (nombre, descripcion, categoria, precio, color, talla, stock, id))
        db.connection.commit()
        actProducto.close()
        flash('Producto editado')
        return redirect(url_for('sProducto'))
    else:
        return redirect(url_for('sProducto'))

@jarritohatsApp.route('/dProducto/<int:id>', methods=['GET', 'POST'])
@login_required
def dProducto(id):
    if current_user.perfil != 'A':
        return redirect(url_for('home'))
    if request.method == 'POST':
        delProducto = db.connection.cursor()
        delProducto.execute("DELETE FROM producto WHERE idproducto=%s", (id,))
        db.connection.commit()
        delProducto.close()
        flash('Producto eliminado')
        return redirect(url_for('sProducto'))
    else:
        return redirect(url_for('sProducto'))

@jarritohatsApp.route('/reporte', methods=['GET'])
@login_required
def reporte():
    if current_user.perfil == 'A':
        selProducto = db.connection.cursor()
        selProducto.execute("SELECT idproducto, nombre, categoria, precio, stock FROM producto")
        p = selProducto.fetchall()
        selProducto.close()
        fecha = datetime.now().strftime('%d/%m/%Y %H:%M')
        return render_template('reporte.html', productos=p, fecha=fecha, total=len(p), pdf=False)
    else:
        return redirect(url_for('home'))

@jarritohatsApp.route('/reportePDF', methods=['GET'])
@login_required
def reportePDF():
    if current_user.perfil == 'A':
        selProducto = db.connection.cursor()
        selProducto.execute("SELECT idproducto, nombre, categoria, precio, stock FROM producto")
        p = selProducto.fetchall()
        selProducto.close()
        fecha = datetime.now().strftime('%d/%m/%Y %H:%M')
        html = render_template('reporte.html', productos=p, fecha=fecha, total=len(p), pdf=True)
        descargar = request.args.get('descargar') == '1'
        return render_pdf(HTML(string=html), download_filename='reporte_productos.pdf', automatic_download=descargar)
    else:
        return redirect(url_for('home'))


@jarritohatsApp.route('/home_admin', methods=['GET', 'POST'])
@login_required
def homee_admin():
    if current_user.perfil == 'A':
        return render_template('home_admin.html')
    else:
        return render_template('home')
    
if __name__ == '__main__':
    jarritohatsApp.run(port=5000)