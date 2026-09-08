from flask import Flask, render_template, url_for, request, redirect, flash
from flask_mysqldb import MySQL
from flask_login import LoginManager, login_user, logout_user, login_required
from config import config
from models.entities.User import User
from models.ModelUser import ModelUser
from werkzeug.security import generate_password_hash

jarritohatsApp = Flask(__name__)
db             = MySQL(jarritohatsApp)
adminUsuarios  = LoginManager(sonricksstoreApp)
jarritohatsApp.config.from_object(config['development'])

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

if __name__ == '__main__':
    jarritohatsApp.run(port=2500)