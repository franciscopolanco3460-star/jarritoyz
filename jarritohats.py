from flask import Flask, render_template, url_for, request, redirect, flash
import flask
from flask_mysqldb import MySQL
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from config import config
from models.entities.User import User
from models.ModelUser import ModelUser
from werkzeug.security import generate_password_hash
from flask_mail import Mail, Message

jarritohatsApp = Flask(__name__)
adminUsuarios  = LoginManager(jarritohatsApp)
jarritohatsApp.config.from_object(config['development'])
jarritohatsApp.config.from_object(config['mail'])
db             = MySQL(jarritohatsApp)
mail           =Mail(jarritohatsApp)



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
            try:
                regUsuario.execute("INSERT INTO usuario (nombre, correo, clave) VALUES (%s, %s, %s)", (nombre, correo, claveCifrada))
                db.connection.commit()
            except:
                flash('correo ya registrado')
                return redirect(request.url)
            usuario= User(0, None, correo, clave, None)
            usuarioAutenticado=ModelUser.signin(db,usuario)
            login_user(usuarioAutenticado)
            msg = Message(subject='Bienvenido al mundo de las gorras', recipients=[correo])
            msg.html = render_template('user_mail.html', nombre_cliente=nombre)
            mail.send(msg)
                
            return render_template('home_user.html')

        else:
         return render_template('home.html') 
    
@jarritohatsApp.route('/signin', methods=['GET', 'POST'])
def signin():
    if request.method == 'POST':
        usuario = User(0, None, request.form['correo'], request.form['clave'], None)
        usuarioAutenticado = ModelUser.signin(db, usuario)
        if usuarioAutenticado is not None:
            if usuarioAutenticado.clave:
                login_user(usuarioAutenticado)
                if usuarioAutenticado.perfil == 'A':
                    return render_template('admin.html')
                else:
                    return render_template('user.html')
            else:
                flash('Contraseña incorrecta')
                return render_template('home.html')
        else:
            flash('Usuario inexistente')
            return render_template('home.html')
    else:
        return render_template('home.html')

@jarritohatsApp.route('/signout', methods=['GET', 'POST'])
def signout(): 
    logout_user()
    return redirect(url_for('home'))


@jarritohatsApp.route('/home_admin', methods=['GET', 'POST'])
@login_required
def homee_admin():
    if current_user.perfil == 'A':
        return render_template('home_admin.html')
    else:
        return render_template('home')
     
@jarritohatsApp.route('/home_user', methods=['GET', 'POST'])
@login_required
def homee_user():
    if current_user.perfil == 'U':
        selProducto = db.connection.cursor()
        selProducto.execute('SELECT = FROM prodcuto')
        p = selProducto.fetchall()
        selProducto.close()
        return render_template('user.html', prodcuto=p)
    else:
        return render_template('user.html')

    
    
@jarritohatsApp.route('/sGorra', methods=['GET', 'POST'])
@login_required
def sGorra():
    return render_template('Gorra.html', gorras=g)

@jarritohatsApp.route('/iUsuario', methods=['GET', 'POST'])
def Usuario(): 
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
def uUsuario(id): 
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
        selProducto = db.connection.cursor()
        selProducto.execute('SELECT = FROM prodcuto')
        p = selProducto.fetchall()
        selProducto.close()
        return render_template('producto.html', prodcuto=p)

@jarritohatsApp.route('/carrito_admin')
@login_required
def sCarrito_admin():
    selCarrito = db.connection.cursor()
    selCarrito.execute("SELEC = FROM producto" )
    p = selCarrito.fetchall()
    selCarrito.execute("""SELECT c.idcontiene, c.idproducto, p.nombre,
    c.preciounitario, c.cantidad, c.subtotal FROM contiene AS c JOIN producto AS p
    ON p.idproducto = c.idproducto WHERE c.idusuario = %s AND c.idcontiene IS NULL""",
    (current_user.id))
    c = selCarrito.fetchall()
    selCarrito.execute("SELECT * FROM usuario WHERE perfil = 'U'ORDER BY nombre")
    u = selCarrito.fetchall()
    selCarrito.close()
    return render_template('carrito.html', productos=p, carrito=c, usuarios=u)

@jarritohatsApp.route('/home_admin', methods=['GET', 'POST'])
@login_required
def homee_admin():
    if current_user.perfil == 'A':
        return render_template('home_admin.html')
    else:
        return render_template('home')
    
if __name__ == '__main__':
    jarritohatsApp.run(port=5000)