### ----------------------------------------------------------------------- ###
            ### Importations de modules internes et externes ###
### ----------------------------------------------------------------------- ###
    # Importations de modules internes
from app.services.gl_gc.fct_gl_gc_profil import fix_profil
from app.services.gl_gc.fct_gl_gc_body import fix_icon, fix_pose, fix_xs_head_size_height
from app.services.gl_gc.fct_gl_gc_head import fix_front_hair, fix_back_hair
from app.services.gl_gc.fct_gl_gc_head import fix_rear_hair, fix_ahoge, fix_ponytail

from app.services.json import la


### ----------------------------------------------------------------------- ###
                        ### Fonctions de convertion ###
### ----------------------------------------------------------------------- ###

def gl_to_gc(code_gl: str, formulaire: dict, lg: str) -> tuple:
    """
    Fonction qui permet de convertir un code GL à GC.
    Args:
        code_gl: code GL du personnage.
        formulaire: réponses au formulaire du siteweb.
        lg: langue du siteweb.
    Return:
        code GC du personnage.
        rapport de conversion.
    """
        # Création du dictionnaire entre le code du perso et sa signification #
    gl = code_gl.strip().rstrip(";").split(";")
    data_gl = {}
    for p in gl:
        cle, valeur = p.split(" = ")
        data_gl[cle] = int(valeur)

    if len(data_gl) < 97:
        return "", f"{la.get(lg).get("code_manquant")}/n{formulaire}"
    
    try: # Profil #
        (name, birthday, age, profil, creator, fav_color, fav_food, location,
            personnality, job, fav_character, club, fav_title) = fix_profil(data_gl, formulaire, lg)
    except Exception as e:
        raise Exception(f"{la.get(lg).get("profil")} {e}")
    
    try: # Body #
        icon = fix_icon(data_gl, lg)
        height, xs_height, head_size, xs_head = fix_xs_head_size_height(data_gl, lg)
        pose, rotat_head, flip, rotat_pose, shadow = fix_pose(data_gl, formulaire, lg)
    except Exception as e:
        raise Exception(f"{la.get(lg).get("body")} {e}")
    
    try: # Head #
        (front_hair, x_front_hair, y_front_hair, rotat_front_hair, xs_front_hair, ys_front_hair,
            main_front_hair, sub_front_hair, outline_front_hair) = fix_front_hair(formulaire, data_gl, lg)
        (back_hair, x_back_hair, y_back_hair, rotat_back_hair, xs_back_hair, ys_back_hair,
            main_back_hair, sub_back_hair, outline_back_hair) = fix_back_hair(formulaire, data_gl, lg)
        (rear_hair, x_rear_hair, y_rear_hair, rotat_rear_hair, xs_rear_hair, ys_rear_hair,
            main_rear_hair, sub_rear_hair, outline_rear_hair) = fix_rear_hair(formulaire, data_gl, lg)
        ahoge, x_ahoge, y_ahoge, rotat_ahoge, xs_ahoge, ys_ahoge, main_ahoge, sub_ahoge, outline_ahoge = (
            fix_rear_hair(formulaire, data_gl, lg))
        (ponytail, x_ponytail, y_ponytail, rotat_ponytail, xs_ponytail, ys_ponytail, main_ponytail, 
            sub_ponytail, outline_ponytail) = fix_ponytail(formulaire, data_gl, lg)
    except Exception as e:
        raise Exception(f"{la.get(lg).get("head")} {e}")
    
    
    