### ----------------------------------------------------------------------- ###
            ### Importations de modules internes et externes ###
### ----------------------------------------------------------------------- ###

    # Importations de module externe
from flask import Blueprint, request, render_template, jsonify

    # Importations de modules internes
from app.services.gc_to_gl2 import gc_to_gl2
from app.services.gl_to_gc import gl_to_gc
from app.services.docjson import lb, la, lc
from app import rate_limit

### ----------------------------------------------------------------------- ###
                        ###  Routes principales ###
### ----------------------------------------------------------------------- ###

main_bp = Blueprint('__main__', __name__)

@main_bp.route("/GL_GC/captcha")
def captcha1():
    return render_template("captcha.html")

@main_bp.route("/GC_GL2/captcha")
def captcha2():
    return render_template("captcha.html")

@main_bp.route("/GL_GL2_1/captcha")
def captcha3():
    return render_template("captcha.html")

@main_bp.route("/")
def index():
    return render_template("accueil.html")

@main_bp.route("/GC_GL2")
def GC_GL2():
    return render_template("convertisseur_GC_GL2.html")

@main_bp.route("/GL_GC")
def GL_GC():
    return render_template("convertisseur_GL_GC.html") 

@main_bp.route("/GL_GL2_1")
def GL_GL2():
    return render_template("convertisseur_GL_GL2_1.html") 

@main_bp.route("/GC_GL2/convertir-GC-GL2", methods=["POST"])
@rate_limit("7 per minute")
def convertirGCGL2():
    try:
        data = request.get_json()
        lg = data.get('langue', "")

        if not data:
            return jsonify({"status": "error", "error": lb.get(lg, {}).get('code_gc_non_reçu')}), 400

        code_gc = data.get('code_gc', "")

        if not code_gc:
            return jsonify({"status": "error", "error": lb.get(lg, {}).get('code_gc_vide', )}), 400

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
            return jsonify({"status": "error", "error": la.get(lg, {}).get('code_gl_non_reçu')}), 400

        code_gl = data.get('code_gl', "")

        if not code_gl:
            return jsonify({"status": "error", "error": la.get(lg, {}).get('code_gl_vide', )}), 400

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
    
@main_bp.route("/GL_GL2_1/convertir-GL-GL2-1", methods=["POST"])
@rate_limit("7 per minute")
def convertirGLGL2_1():
    try:
        data = request.get_json()
        lg = data.get('langue', "")
        
        if not data:
            return jsonify({"error": la.get(lg, {}).get('code_gl_non_reçu')}), 400

        code_gl = data.get('code_gl', "")

        if not code_gl:
            return jsonify({"error": la.get(lg, {}).get('code_gl_vide', )}), 400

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
            "preset": "1",
            "chin": data_options.get('chin'),
            "shadow": data_options.get('shadow'),
            "hair": data_options.get('hair'),
            "highlight": data_options.get('highlight'),
            "view": data_options.get('view'),
            "pronouns": data_options.get('pronouns'),
            "ears": data_options.get('ears'),
            "custom_pose": data_options.get('custom_pose'),
            "l_forearm": "non", "r_forearm": "non",
            "l_arm": "non", "r_arm": "non",
            "l_thigh": "non", "r_thigh": "non",
            "l_calf": "non", "r_calf": "non",
            "head": "non", "torso": "non",
            "blush": data_options.get('blush')
        }

        try:
            code_gc, rapport1 = gl_to_gc(code_gl, options, lg)
        except Exception as e:
            return jsonify({"status": "error", "error": f"1: {str(e)}"}), 500

        try:
            code_gl2, code_pose, rapport2 = gc_to_gl2(code_gc, options, lg)
        except Exception as e:
            return jsonify({"status": "error", "error": f"2: {str(e)}"}), 500
        
        rapport = f"{lc.get(lg).get("partie1")}\n{rapport1}\n\n{lc.get(lg).get("partie2")}\n{rapport2}"

        return jsonify({
            "status": "success",
            "code_gl2": code_gl2,
            "code_pose": code_pose,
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

    # Envoie le token à Google pour vérification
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

@main_bp.errorhandler(429)
def ratelimit_handler(e):
    return jsonify({
        "status": "error",
        "error": "Too many requests ! Wait for 1 minute.",
        "code": 429
    }), 429
