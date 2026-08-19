### ----------------------------------------------------------------------- ###
            ### Stockage des configurations de l'application ###
### ----------------------------------------------------------------------- ###

import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv('SECRET_KEY')
    WTF_CSRF_TIME_LIMIT = 9000
    SESSION_COOKIE_SAMESITE'] = 'Lax'
