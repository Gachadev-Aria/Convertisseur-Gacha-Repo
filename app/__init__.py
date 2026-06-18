### ----------------------------------------------------------------------- ###
                                ###  Flask ###
### ----------------------------------------------------------------------- ###
from flask import Flask, send_from_directory
from config import Config
import os

def create_app():
    template_folder = os.path.abspath(os.path.join(os.path.dirname(__file__), '.', 'templates'))
    static_folder = os.path.abspath(os.path.join(os.path.dirname(__file__), '.', 'static'))
    
    appli = Flask(
        __name__,
        static_folder=static_folder,
        static_url_path='/static',
        template_folder=template_folder
    )
  
    from app.routes.main_routes import main_bp

    appli.register_blueprint(main_bp)

    # Configuration de l'application
    appli.config.from_object(Config)

    return appli
