### ----------------------------------------------------------------------- ###
            ### Stockage des configurations de l'application ###
### ----------------------------------------------------------------------- ###

import os
from dotenv import load_dotenv

# Charge les variables d'environnement depuis le fichier .env
load_dotenv()

class Config:
    SECRET_KEY = os.getenv('SECRET_KEY') # Utilise la clé du fichier .env ou génère une clé aléatoire si elle n'existe pas
    DEBUG = False  # Désactive le mode debug en production