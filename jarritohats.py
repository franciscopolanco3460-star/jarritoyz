from flask import Flask 

jarritohatsApp = Flask(__name__)

@jarritohatsApp.route('/')
def home():
    return  '<h1>jarritohats</h1>'

if __name__ == '__main__':
    jarritohatsApp.run(port=2500, debug=True )