from flask import Flask, render_template, url_for
from flask_mysqldb import MySQL
from config import config

jarritohatsApp = Flask(__name__)
db             = MySQL(jarritohatsApp)
jarritohatsApp.config.from_object(config['development'])

@jarritohatsApp.route('/')
def home():
    return render_template('home.html')

if __name__ == '__main__':
    jarritohatsApp.run(port=2500)