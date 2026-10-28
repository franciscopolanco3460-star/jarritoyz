from flask import Flask, render_template, url_for, request, redirect, flash
from flask_mysqldb import MySQL
from flask_login import LoginManager, login_user, logout_user, login_required
from config import config
from models.entities.User import User
from models.ModelUser import ModelUser
from werkzeug.security import generate_password_hash

jarritohatsApp = Flask(__name__)
jarritohatsApp.config.from_object(config['development'])
db             = MySQL(jarritohatsApp)
adminUsuarios  = LoginManager(jarritohatsApp)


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
        regUsuario.execute("INSERT INTO usuario (nombre, correo, clave) VALUES (%s, %s, %s)", (nombre, correo, claveCifrada))
        db.connection.commit()
        return render_template('home.html')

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
@jarritohatsApp.route('/sUsuario', methods=['GET', 'POST'])
def sUsuario():
    selUsuario = db.connection.cursor()
    selUsuario.execute("SELECT * FROM usuario")
    u = selUsuario.fetchall()
    selUsuario.close()
    return render_template('user.html')



if __name__ == '__main__':
    jarritohatsApp.run(port=5000)