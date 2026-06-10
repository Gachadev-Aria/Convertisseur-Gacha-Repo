### ----------------------------------------------------------------------- ###
                                ###  Flask ###
### ----------------------------------------------------------------------- ###
from flask import Flask
from config import Config

def create_app():
    appli = Flask(
        __name__,
        static_folder="app/static",
        static_url_path='/static',
        template_folder="app/templates"
    )

    # Configuration CORS
    # CORS(appli, resources={r"/api/*": {"origins": "*"}})

    from app.routes.main_routes import main_bp

    appli.register_blueprint(main_bp)

    # Configuration de l'application
    appli.config.from_object(Config)

    return appli

