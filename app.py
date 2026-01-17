from flask import Flask
from flask_restful import Api
from flask_migrate import Migrate
from flask_bcrypt import Bcrypt
from flask_jwt_extended import JWTManager
from flask_cors import CORS
from dotenv import load_dotenv
import os

from models import db
from routes.auth import Register, Login
from routes.jobs import JobsResource, JobResource
from routes.applications import ApplyJob, EmployerApplications
from routes.companies import CompaniesResource
from routes.users import UsersResource

load_dotenv()

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///jobconnect.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["JWT_SECRET_KEY"] = os.environ.get("JWT_SECRET_KEY", "super-secret")

db.init_app(app)
Migrate(app, db)
bcrypt = Bcrypt(app)
jwt = JWTManager()  # create instance separately
jwt.init_app(app)   # attach to app
CORS(app)
api = Api(app)

@app.route("/")
def home():
    return {"message": "JobConnect API is running"}, 200

# Routes
api.add_resource(Register, "/register")
api.add_resource(Login, "/login")
api.add_resource(JobsResource, "/jobs")
api.add_resource(JobResource, "/jobs/<int:id>")
api.add_resource(ApplyJob, "/applications")
api.add_resource(EmployerApplications, "/employer/applications")
api.add_resource(CompaniesResource, "/companies")
api.add_resource(UsersResource, "/users")
