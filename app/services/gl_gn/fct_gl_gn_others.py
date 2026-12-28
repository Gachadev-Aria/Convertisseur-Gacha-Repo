### ----------------------------------------------------------------------- ###
                        ### Importations de fonctions ###
### ----------------------------------------------------------------------- ###

from app.services import erreur_fct
from app.services.gl_gn.fct_fix import fix_color


### ----------------------------------------------------------------------- ###
                ### Fonctions de convertion pour "Autres" ###
### ----------------------------------------------------------------------- ###

###     Props
 
def fix_props(type: str, data_gl: dict, lg: str) -> tuple:
    """
    Transcrit l'arme porté à la main de devant/derrière GL dans GN.
    Args:
        type: côté de l'arme; "left", "right".
        data_gl: dictionnaire des éléments du personnage.
        lg: langue du site web.
    Returns:
        tuple: caractéristiques de l'arme porté à la main 
        gauche/droite du corps.
    """
    x, y, rotat = "0", "0", "0"
    xs, ys = '1', '1'
    outline = "020202"

    if type == "left":
        a = data_gl.get("pweap")
        main = fix_color(data_gl.get("pweapc"), lg)
        sub = fix_color(data_gl.get("pweapa"), lg)

    else:
        a = data_gl.get("pbwep")
        main = fix_color(data_gl.get("pbwepc"), lg)
        sub = fix_color(data_gl.get("pbwepa"), lg)

    z = a
    
    if a == 157:
        main = outline

    try:
        return str(z), x, y, xs, ys, rotat, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_props, e))

def fix_shield(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit le bouclier GL dans GN.
    Args:
        data_gl: dictionnaire des éléments du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur du bouclier et ses caractéristiques.
    """
    x, y, rotat = "0", "0", "0"
    xs, ys = "1", "1"
    outline = "020202"

    a = data_gl.get("pshie")
    main = fix_color(data_gl.get("pshiec"), lg)
    sub = fix_color(data_gl.get("pshiea"), lg)

    z = a

    try:
        return str(z), x, y, xs, ys, rotat, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_shield, e))
    
###     Chat

def fix_chat(lg: str) -> tuple:
    """
    Définit les caractéristiques du chat dans GN.
    Args:
        lg: langue du site web.
    Returns:
        tuple: caracteristiques du chat GN.
    """
    name_font = chat_font = bubble_type = chat_style = "1"
    emote = "0"
    x, y, rotat = '0', '0', '0'
    xs, ys = '1', '1'
    name_font_color = main_bubble = "FFFFFF"
    chat_font_color = outline_bubble = "020202"
    
    try:
        return (name_font, chat_font, bubble_type, emote, x, y, rotat, xs, ys, chat_style, 
                name_font_color, chat_font_color, main_bubble, outline_bubble)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_chat, e))

###     Effects

def fix_effect(lg: str) -> tuple:
    """
    Définit l'effet de devant/derrière dans GN.
    Args:
        lg: langue du site web.
    Returns:
        tuple: valeur de l'effet de devant/derrière et ses caractéristiques.
    """
    effect = 0
    x, y, rotat = "0", "0", "0"
    xs, ys = "1", "1"
    main = sub = "FFFFFF"
    outline = "020202"

    try:
        return str(effect), x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_effect, e))

def fix_tint(lg: str) -> tuple:
    """
    Définit la teinte dans GN.
    Args:
        lg: langue du site web.
    Returns:
        tuple: valeur de la teinte et sa couleur.
    """
    tint = "0"
    main = "020202"

    try:
        return tint, main
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_tint, e))

###     Pet

def fix_pet(lg: str) -> tuple:
    """
    Définit l'animal de compagnie dans GN.
    Args:
        lg: langue du site web.
    Returns:
        tuple: caracteristiques de l'animal de compagnie GN.
    """
    pet = 0
    x, y, rotat = "0", "0", "0"
    xs, ys = "1", "1"
    position = "1"
    shadow = "0"

    try:
        return str(pet), x, y, rotat, xs, ys, position, shadow
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_pet, e))
