### ----------------------------------------------------------------------- ###
            ### Importations de modules internes et externes ###
### ----------------------------------------------------------------------- ###

    # Importations de modules externes
from flask import Blueprint, request, render_template, jsonify, Response
import requests, os, json
from dotenv import load_dotenv

    # Importations de fonctions et dictionnaires
from app.services.gc_to_gl2 import gc_to_gl2
from app.services.gl_to_gc import gl_to_gc
from app.services.gl_to_gl2 import gl_to_gl2
from app.services.gc_to_gn import gc_to_gn
from app.services.gl_to_gn import gl_to_gn
from app.services import RA, GL_GL2_POSES, GC_GL2_POSES, RE
from app import rate_limit

### ----------------------------------------------------------------------- ###
                        ###  Routes principales ###
### ----------------------------------------------------------------------- ###

main_bp = Blueprint('__main__', __name__)
load_dotenv()

@main_bp.route("/captcha")
def captcha():
    return render_template("captcha.html")

@main_bp.route('/download')
def telecharger():
    name_file = request.get_json()
    if name_file == "gc_gl2_poses":
        contenu = json.dumps(GC_GL2_POSES)
    else:
        contenu = json.dumps(GL_GL2_POSES)

    return Response(
        contenu,
        mimetype="text/plain",
        headers={"Content-Disposition": f"attachment;filename={name_file}.txt"}
    )

@main_bp.route("/")
def index():
    return render_template("accueil.html")

@main_bp.route("/GC_GL2")
def GC_GL2():
    return render_template("convertisseur_GC_GL2.html")

@main_bp.route("/GC_GN")
def GC_GN():
    return render_template("convertisseur_GC_GN.html")

@main_bp.route("/GL_GC")
def GL_GC():
    return render_template("convertisseur_GL_GC.html") 

@main_bp.route("/GL_GN")
def GL_GN():
    return render_template("convertisseur_GL_GN.html") 

@main_bp.route("/GL_GL2")
def GL_GL2_2():
    return render_template("convertisseur_GL_GL2.html")

@main_bp.route("/cgu")
def cgu():
    return render_template("legal/cgu.html")

@main_bp.route("/credits")
def credits():
    return render_template("legal/credits.html")

@main_bp.route("/GC_GL2/convertir-GC-GL2", methods=["POST"])
@rate_limit("7 per minute")
def convertirGCGL2():
    try:
        data = request.get_json()
        lg = data.get('langue', "")

        if not data:
            return jsonify({"status": "error", "error": RA.get(lg, {}).get('code_gc_non_reçu')}), 400

        code_gc = data.get('code_gc', "")

        if not code_gc:
            return jsonify({"status": "error", "error": RA.get(lg, {}).get('code_gc_vide', )}), 400

        data_options = data.get('questions', {})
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
            "status": "success",
            "code_gl2": code_gl2,
            "code_pose": code_pose,
            "rapport": rapport
        })

    except KeyError as e:
        return jsonify({"status": "error", "error": f"Clé manquante : {str(e)}"}), 400
    except ValueError as e:
        return jsonify({"status": "error", "error": f"Valeur invalide : {str(e)}"}), 400
    except Exception as e:
        return jsonify({"status": "error", "error": f"{str(e)}"}), 500
    
@main_bp.route("/GL_GC/convertir-GL-GC", methods=["POST"])
@rate_limit("7 per minute")
def convertirGLGC():
    try:
        data = request.get_json()
        lg = data.get('langue', "")
        
        if not data:
            return jsonify({"status": "error", "error": RA.get(lg, {}).get('code_gl_non_reçu')}), 400

        code_gl = data.get('code_gl', "")

        if not code_gl:
            return jsonify({"status": "error", "error": RA.get(lg, {}).get('code_gl_vide', )}), 400

        data_options = data.get('data', {})
        options = {
            "birthday": data_options.get('birthday'),
            "age": data_options.get('age'),
            "quote": data_options.get('quote'),
            "rarete": data_options.get('rarete'),
            "creator": data_options.get('creator'),
            "favcolor": data_options.get('fav_color'),
            "favfood": data_options.get('favfood'),
            "location": data_options.get('location'),
            "element": data_options.get('element'),
            "preset": data_options.get('preset'),
            "chin": data_options.get('chin'),
            "shadow": data_options.get('shadow'),
            "hair": data_options.get('hair'),
            "highlight": data_options.get('highlight'),
            "view": data_options.get('view'),
            "headsize": data_options.get('headsize')
        }

        code_gc, rapport = gl_to_gc(code_gl, options, lg)

        return jsonify({
            "status": "success",
            "code_gc": code_gc,
            "rapport": rapport
        })

    except Exception as e:
        return jsonify({"status": "error", "error": str(e)}), 500
    
@main_bp.route("/GL_GL2/convertir-GL-GL2", methods=["POST"])
@rate_limit("7 per minute")
def convertirGLGL2():
    try:
        data = request.get_json()
        lg = data.get('langue', "")

        if not data:
            return jsonify({"status": "error", "error": RA.get(lg, {}).get('code_gl_non_reçu')}), 400

        code_gl = data.get('code_gl', "")

        if not code_gl:
            return jsonify({"status": "error", "error": RA.get(lg, {}).get('code_gl_vide', )}), 400

        data_options = data.get('questions', {})
        options = {
            "birthday": data_options.get('birthday'),
            "age": data_options.get('age'),
            "quote": data_options.get('quote'),
            "rarete": data_options.get('rarete'),
            "creator": data_options.get('creator'),
            "favcolor": data_options.get('fav_color'),
            "favfood": data_options.get('favfood'),
            "location": data_options.get('location'),
            "element": data_options.get('element'),
            "hobby": data_options.get('hobby'),
            "goal": data_options.get('goal'),
            "preset": "1",
            "chin": data_options.get('chin'),
            "shadow": data_options.get('shadow'),
            "hair": data_options.get('hair'),
            "highlight": data_options.get('highlight'),
            "view": data_options.get('view'),
            "pronouns": data_options.get('pronouns'),
            "ears": data_options.get('ears'),
            "custom_pose": data_options.get('custom_pose'),
            "blush": data_options.get('blush')
        }

        code_gl2, code_pose, rapport = gl_to_gl2(code_gl, options, lg)

        return jsonify({
            "status": "success",
            "code_gl2": code_gl2,
            "code_pose": code_pose,
            "rapport": rapport
        })

    except KeyError as e:
        return jsonify({"status": "error", "error": f"Clé manquante : {str(e)}"}), 400
    except ValueError as e:
        return jsonify({"status": "error", "error": f"Valeur invalide : {str(e)}"}), 400
    except Exception as e:
        return jsonify({"status": "error", "error": f"{str(e)}"}), 500

@main_bp.route("/GC_GN/convertir-GC-GN", methods=["POST"])
@rate_limit("7 per minute")
def convertirGCGN():
    try:
        data = request.get_json()
        lg = data.get('langue', "")

        if not data:
            return jsonify({"status": "error", "error": RA.get(lg, {}).get('code_gc_non_reçu')}), 400

        code_gc = data.get('code_gc', "")

        if not code_gc:
            return jsonify({"status": "error", "error": RA.get(lg, {}).get('code_gc_vide', )}), 400
        data_options = data.get('options', {})
        options = {
            "pronouns": data_options.get('pronouns', ''),
            "gender": data_options.get('genre', ''),
            "sexuality": data_options.get('sexualité', '')
        }
        code_gn, rapport = gc_to_gn(code_gc, options, lg)

        return jsonify({
            "status": "success",
            "code_gn": code_gn,
            "rapport": rapport
        })

    except KeyError as e:
        return jsonify({"status": "error", "error": f"Clé manquante : {str(e)}"}), 400
    except ValueError as e:
        return jsonify({"status": "error", "error": f"Valeur invalide : {str(e)}"}), 400
    except Exception as e:
        return jsonify({"status": "error", "error": f"{str(e)}"}), 500

@main_bp.route("/GL_GN/convertir-GL-GN", methods=["POST"])
@rate_limit("7 per minute")
def convertirGLGN():
    try:
        data = request.get_json()
        lg = data.get('langue', "")
        
        if not data:
            return jsonify({"error": RA.get(lg, {}).get('code_gl_non_reçu')}), 400

        code_gl = data.get('code_gl', "")

        if not code_gl:
            return jsonify({"error": RA.get(lg, {}).get('code_gl_vide', )}), 400

        data_options = data.get('options', {})
        options = {
            "birthday": data_options.get('birthday'),
            "age": data_options.get('age'),
            "quote": data_options.get('quote'),
            "rarete": data_options.get('rarete'),
            "creator": data_options.get('creator'),
            "favcolor": data_options.get('fav_color'),
            "favfood": data_options.get('favfood'),
            "location": data_options.get('location'),
            "element": data_options.get('element'),
            "preset": data_options.get('preset'),
            "chin": data_options.get('chin'),
            "shadow": data_options.get('shadow'),
            "hair": data_options.get('hair'),
            "highlight": data_options.get('highlight'),
            "view": data_options.get('view'),
            "headsize": data_options.get('headsize'),
            "pronouns": data_options.get('pronoms'),
            "gender": data_options.get('genre'),
            "sexuality": data_options.get('sexualité')
        }

        try:
            code_gn, rapport = gl_to_gn(code_gl, options, lg)
        except Exception as e:
            return jsonify({"status": "error", "error": str(e)}), 500

        return jsonify({
            "status": "success",
            "code_gn": code_gn,
            "rapport": rapport
        })
    
    except Exception as e:
        return jsonify({"status": "error", "error": str(e)}), 500

@main_bp.route('/verify-recaptcha', methods=['POST'])
def verify_recaptcha():
    data = request.get_json()
    token = data.get('token')

    if not token:
        return jsonify({"success": False, "error": "Token manquant"}), 400

    response = requests.post(
        "https://www.google.com/recaptcha/api/siteverify",
        data={
            "secret": os.getenv('RECAPTCHA_SECRET_KEY'),
            "response": token
        }
    )

    result = response.json()

    if result.get("success"):
        return jsonify({"success": True})
    else:
        return jsonify({"success": False, "error": "CAPTCHA invalide"}), 400
    
@main_bp.route("/sitemap.xml")
def sitemap():
    return render_template("sitemap.xml")

@main_bp.route("/robots.txt")
def robots():
    return render_template("robots.txt")

@main_bp.errorhandler(429)
def ratelimit_handler(e):
    return jsonify({
        "status": "error",
        "error": RE.get('en'),
        "code": 429
    }), 429
