### ----------------------------------------------------------------------- ###
            ### Importations de modules internes et externes ###
### ----------------------------------------------------------------------- ###

    # Importations de modules extrnes
from flask import Blueprint, request, render_template, current_app, jsonify
import os

    # Importation de module interne
from app.services.gc_to_gl2 import gc_to_gl2
from app.services.json import lb

### ----------------------------------------------------------------------- ###
                        ###  Routes principales ###
### ----------------------------------------------------------------------- ###

# Création du Blueprint (sans instance Flask ici !)
main_bp = Blueprint(
    'main', __name__,
    static_folder="app/static",
    static_url_path='/static',
    template_folder="app/templates"
    )

@main_bp.route('/debug-static')
def debug_static():
    return f"Static folder: {current_app.static_folder}"

@main_bp.route('/debug-list-static')
def list_static():
    try:
        static_folder = current_app.static_folder
        print(f"[DEBUG] Dossier statique : {static_folder}")
        files = os.listdir(static_folder)
        print(f"[DEBUG] Fichiers : {files}")
        return jsonify({"static_folder": static_folder, "files": files})
    except Exception as e:
        print(f"[ERROR] Erreur : {str(e)}")
        return jsonify({"error": str(e)}), 500

@main_bp.route("/captcha")
def captcha():
    return render_template("captcha.html")

@main_bp.route("/")
def index():
    return render_template("convertisseur_GC_GL2.html")  # Doit être dans templates/

@main_bp.route("/convertir", methods=["POST"])
def convertir():
    try:
        data = request.get_json()
        lg = data.get('langue', "")
        
        if not data:
            return jsonify({"error": lb.get(lg, {}).get('code_gc_non_reçu')}), 400

        code_gc = data.get('code_gc', "")

        if not code_gc:
            return jsonify({"error": lb.get(lg, {}).get('code_gc_vide', )}), 400

        data_options = data.get('data', {})
        options = {
            "pronouns": data_options.get('pronouns'),
            "ears": data_options.get('ears'),
            "custom_pose": data_options.get('custom_pose'),
            "l_forearm": data_options.get('l_forearm'),
            "r_forearm": data_options.get('r_forearm'),
            "l_arm": data_options.get('l_arm'),
            "r_arm": data_options.get('r_arm'),
            "l_thigh": data_options.get('l_thigh'),
            "r_thigh": data_options.get('r_thigh'),
            "l_calf": data_options.get('l_calf'),
            "r_calf": data_options.get('r_calf'),
            "head": data_options.get('head'),
            "torso": data_options.get('torso'),
            "blush": data_options.get('blush')
        }

        code_gl2, code_pose, rapport = gc_to_gl2(code_gc, options, lg)

        return jsonify({
            "code_gl2": code_gl2,
            "code_pose": code_pose,
            "rapport": rapport
        })

    except Exception as e:
        print(f"Main routes - Erreur /convertir: {str(e)}")
        return jsonify({"error": str(e)}), 500