from flask import Flask
from flask import abort
from flask import render_template
from auth import auth_bp
from superheroes import superheroes_bp

app = Flask(__name__)
app.register_blueprint(auth_bp)
app.register_blueprint(superheroes_bp)

@app.route('/')
def home():
    return "<a href=\"/superheroes/\">Superheroes</a>"

if __name__ == '__main__':
    app.run(debug=True)