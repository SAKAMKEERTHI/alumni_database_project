from flask import Flask
from extensions import db
import os

app = Flask(__name__)

# Database config
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://root:skeerthisakam987@localhost/alumni_db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Upload folder
app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(__file__), '../uploads/resumes')

# Init DB
db.init_app(app)

# Register routes
from routes.alumni import bp as alumni_bp
app.register_blueprint(alumni_bp)

if __name__ == '__main__':
    app.run(debug=True)
