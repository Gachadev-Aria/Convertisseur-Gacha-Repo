### ----------------------------------------------------------------------- ###
                            ### Importations ###
### ----------------------------------------------------------------------- ###

    # Importations de modules internes
from app.services.docjson import la
from app.services.gl_gc.fct_fix import fix_color

    # Importation de module externe


### ----------------------------------------------------------------------- ###
                ### Fonctions de convertion pour "Autres" ###
### ----------------------------------------------------------------------- ###

###     Props
 
def fix_props(type: str, data_gl: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire l'arme porté à la main de 
    devant/derrière GL dans GC.
    Args:
        type: côté de l'arme; "left", "right".
        data_gl: dictionnaire des éléments du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: caractéristiques de l'arme porté à la main 
        gauche/droite du corps.
    """
    x, y, rotat = "0", "0", "0"
    size = "1"
    outline = "020202"

    if type == "left":
        a = data_gl.get("pweap")
        main = fix_color(data_gl.get("pweapc"), data_gl, lg)
        sub = fix_color(data_gl.get("pweapa"), data_gl, lg)

    else:
        a = data_gl.get("pbwep")
        main = fix_color(data_gl.get("pbwepc"), data_gl, lg)
        sub = fix_color(data_gl.get("pbwepa"), data_gl, lg)

    z = a

    if a == 157:
        main = outline

    try:
        return str(z), x, y, size, rotat, main, sub, outline
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_props")} {e}")

def fix_shield(data_gl: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire le bouclier GL dans GC.
    Args:
        data_gl: dictionnaire des éléments du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur du bouclier et ses caractéristiques.
    """
    x, y, rotat = "0", "0", "0"
    size = "1"
    outline = "020202"

    a = data_gl.get("pshie")
    main = fix_color(data_gl.get("pshiec"), data_gl, lg)
    sub = fix_color(data_gl.get("pshiea"), data_gl, lg)

    z = a

    try:
        return str(z), x, y, size, rotat, main, sub, outline
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_shield")} {e}")
    
###     Hide

def fix_hide(lg: str) -> tuple:
    """
    Fonction permettant de transcrire la vison du corps GL dans GC.
    Args:
        lg: langue du siteweb.
    Returns:
        tuple: caractéristiques de la vision du corps.
    """
    display = "1"
    face_layer = "1"

    try:
        return display, face_layer
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_hide")} {e}")

###     Chat

def fix_chat(lg: str) -> tuple:
    """
    Fonction permettant de définir les caractéristiques 
    du chat dans GC.
    Args:
        lg: langue du siteweb.
    Returns:
        tuple: caracteristiques du chat GC.
    """
    name_font = chat_font = bubble_type = chat_style = "1"
    emote = "0"
    name_font_color = main_bubble = "FFFFFF"
    chat_font_color = outline_bubble = "020202"
    
    try:
        return (name_font, chat_font, bubble_type, emote, chat_style, 
                name_font_color, chat_font_color, main_bubble, outline_bubble)
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_chat")} {e}")

###     Effects

def fix_effect(lg: str) -> tuple:
    """
    Fonction permettant de définir l'effet de devant/derrière 
    dans GC.
    Args:
        lg: langue du siteweb.
    Returns:
        tuple: valeur de l'effet de devant/derrière et ses 
        caractéristiques.
    """
    effect = 0
    x, y, rotat = "0", "0", "0"
    xs, ys = "1", "1"
    main = "020202"
    tint = "1"

    try:
        return str(effect), x, y, rotat, xs, ys, tint, main
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_effect")} {e}")

def fix_tint(lg: str) -> tuple:
    """
    Fonction permettant de définir la teinte dans GC.
    Args:
        lg: langue du siteweb.
    Returns:
        tuple: valeur de la teinte et sa couleur.
    """
    tint = "0"
    main = "020202"

    try:
        return tint, main
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_tint")} {e}")

def fix_animations(lg: str) -> tuple:
    """
    Fonction permettant de définir les animations GC.
    Args:
        lg: langue du siteweb.
    Returns:
        tuple: valeurs des animations.
    """
    ani_blink = ani_wings = ani_front_hair = ani_back_hair = ani_cape = ani_tail = "0"

    try:
        return ani_blink, ani_wings, ani_front_hair, ani_back_hair, ani_cape, ani_tail
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_animations")} {e}")

###     Pet

def fix_pet(lg: str) -> tuple:
    """
    Fonction permettant de définir l'animal de compagnie dans GC.
    Args:
        lg: langue du siteweb.
    Returns:
        tuple: caracteristiques de l'animal de compagnie GC.
    """
    pet = 0
    x, y, rotat = "0", "0", "0"
    xs, ys = "1", "1"
    position = "1"
    shadow = "0"

    try:
        return str(pet), x, y, rotat, xs, ys, position, shadow
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_pet")} {e}")

