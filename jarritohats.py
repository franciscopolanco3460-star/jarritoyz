from flask import Flask, render_template, url_for

jarritohatsApp = Flask(__name__)

@jarritohatsApp.route('/')
def home():
    return render_template('home.html')

if __name__ == '__main__':
    jarritohatsApp.run(port=2500, debug=True )