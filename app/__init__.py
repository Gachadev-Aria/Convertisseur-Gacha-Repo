### ----------------------------------------------------------------------- ###
                                ###  Flask ###
### ----------------------------------------------------------------------- ###
from flask import Flask, send_from_directory, current_app
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from flask_wtf import CSRFProtect
import os
from flask_cors import CORS
from flask_talisman import Talisman
from functools import wraps
from config import Config
import redis
    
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
    Talisman(
    appli,
    force_https=False,
    strict_transport_security=True,
    strict_transport_security_max_age=31536000,
    strict_transport_security_include_subdomains=True,
    content_security_policy={
        'default-src': "'self'",
        'script-src': [
            "'self'",
            "'unsafe-inline'",  # Nécessaire pour reCAPTCHA (v2)
            "https://cdn.jsdelivr.net",
            "https://www.google.com",
            "https://www.gstatic.com",
            "https://www.recaptcha.net"
        ],
        'frame-src': [
            "'self'",
            "https://www.google.com",
            "https://recaptcha.google.com"  # Pour reCAPTCHA v2 (iframe)
        ],
        'style-src': [
            "'self'",
            "'unsafe-inline'",
            "https://www.google.com",
            "https://fonts.googleapis.com"
        ],
        'connect-src': [
            "'self'",
            "https://www.google.com",
            "https://www.gstatic.com"
        ],
        'img-src': [
            "'self'",
            "data:",
            "https://*.example.com",
            "https://www.gstatic.com"  # Pour les images de reCAPTCHA
        ],
        'font-src': [
            "'self'",
            "https://fonts.gstatic.com"
        ],
        'object-src': "'none'",
        'frame-ancestors': "'none'",
        },
        content_security_policy_nonce_in=[],
        x_content_type_options=True,
        frame_options='DENY',
        referrer_policy='strict-origin-when-cross-origin',
        feature_policy={
            'microphone': "'none'",
            'camera': "'none'",
        }


    )
    
    CORS(appli)  # Active les CORS pour toutes les routes

    appli.add_url_rule('/assets/<path:filename>', 'assets', build_only=True)
    appli.add_url_rule('/assets/<path:filename>', endpoint='assets', view_func=lambda filename: send_from_directory(static_folder, filename))

    from app.routes.main_routes import main_bp
    appli.register_blueprint(main_bp)

    # Configuration de l'application
    appli.config.from_object(Config)

    CSRFProtect(appli)

    try:
        r = redis.Redis.from_url(redis_url)
        if r.ping():
            appli.logger.info("✅ Connexion à Redis réussie !")
        else:
            appli.logger.warning("❌ Redis ne répond pas.")
    except Exception as e:
        appli.logger.error(f"❌ Erreur Redis : {str(e)}")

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
