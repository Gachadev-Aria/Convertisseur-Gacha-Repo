### ----------------------------------------------------------------------- ###
                                ###  Flask ###
### ----------------------------------------------------------------------- ###
from flask import Flask, send_from_directory, current_app
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from flask_wtf import CSRFProtect
from config import Config
import os
from flask_cors import CORS
from functools import wraps
    
def create_app():
    template_folder = os.path.abspath(os.path.join(os.path.dirname(__file__), '.', 'templates'))
    static_folder = os.path.abspath(os.path.join(os.path.dirname(__file__), '.', 'static'))
    redis_url = os.getenv("REDIS_URL", "redis://127.0.0.1:6379")

    appli = Flask(
        __name__,
        static_folder=static_folder,
        static_url_path='/static',
        template_folder=template_folder
    )

    appli.limiter = Limiter(
        get_remote_address,
        app=appli,
        strategy="moving-window",
        storage_uri=redis_url,
        headers_enabled=True
    )

    CORS(appli)  # Active les CORS pour toutes les routes

    appli.add_url_rule('/assets/<path:filename>', 'assets', build_only=True)
    appli.add_url_rule('/assets/<path:filename>', endpoint='assets', view_func=lambda filename: send_from_directory(static_folder, filename))

    from app.routes.main_routes import main_bp
    appli.register_blueprint(main_bp)

    # Configuration de l'application
    appli.config.from_object(Config)

    CSRFProtect(appli)

    return appli

def rate_limit(limit_string):
    def decorator(f):
        @wraps(f)
        def wrapped(*args, **kwargs):
            limiter = current_app.limiter
            limit = limiter.limit(limit_string)
            return limit(f)(*args, **kwargs)
        return wrapped
    return decorator
