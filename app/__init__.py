### ----------------------------------------------------------------------- ###
                                ###  Flask ###
### ----------------------------------------------------------------------- ###
from flask import Flask
from config import Config
import os

def create_app():
  static_folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), '.', 'static')
  template_folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), '.', 'templates')
    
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

