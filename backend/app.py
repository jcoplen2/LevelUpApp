from flask import Flask, render_template
from flask_cors import CORS
from db import init_db
from routes import habits, xp

#create app instance
app = Flask(__name__)

#enable CORS
CORS(app, supports_credentials=True)

#register blueprints
app.register_blueprint(habits.bp, url_prefix='/api/v1/habits')

#app configuration
app.config.from_mapping(
    SECRET_KEY='dev',
    SQLALCHEMY_DATABASE_URI='sqlite:///levelup.db',
    SQLALCHEMY_TRACK_MODIFICATIONS=False,  # to suppress a warning
)

#initialize database
init_db(app)

#home route
@app.route("/")
def home():
    return render_template("index.html")

# run app
if __name__ == '__main__':
    app.run(debug=True)