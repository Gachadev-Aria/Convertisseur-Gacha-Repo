### ----------------------------------------------------------------------- ###
                    ### Point d'entrée du site web ###
### ----------------------------------------------------------------------- ###

### ----------------------------------------------------------------------- ###
            ### Importations de modules internes et externes ###
### ----------------------------------------------------------------------- ###

# Importations de modules externes
from flask import Flask, request, jsonify
import os, json
from pathlib import Path

# Importations de modules internes
from config import Config
from app.routes.main_routes import main_bp
from app import create_app

### ----------------------------------------------------------------------- ###
                                ### Application ###
### ----------------------------------------------------------------------- ###

app = create_app()

# Route de test
@app.route('/api/convert', methods=['POST', 'GET'])
def convert():
    return jsonify({"result": "ok"})

# Route de déboggage
@app.route('/debug-templates')
def debug_templates():
    return f"Template folder: {app.template_folder}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
