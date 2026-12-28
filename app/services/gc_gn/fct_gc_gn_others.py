### ----------------------------------------------------------------------- ###
                    ### Importations de fonctions ###
### ----------------------------------------------------------------------- ###

from app.services import erreur_fct
from app.services.gc_gn.fct_fix import fix_xs_ys

### ----------------------------------------------------------------------- ###
                ### Fonctions de convertion pour "Autres" ###
### ----------------------------------------------------------------------- ###

###     Props
 
def fix_props(type: str, data_gc: dict, lg: str) -> tuple:
    """
    Transcrire l'arme portée à la main de devant/derrière et ses caractéristiques GC/GP dans GN.
    Args:
        type: côté de l'arme; "left", "right".
        data_gc: dictionnaire des éléments du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: caractéristiques de l'arme GN portée à la main 
        gauche/droite du corps.
    """

    if type == "right":
        z = data_gc.get("r_prop")
        x = data_gc.get("x_r_prop")
        y = data_gc.get("y_r_prop")
        rotat = data_gc.get("rotat_r_prop")
        xs = ys = fix_xs_ys(data_gc.get("size_r_prop"), lg)
        main = data_gc.get("main_r_prop")
        sub = data_gc.get("sub_r_prop")
        outline = data_gc.get("outline_r_prop")
    else:
        z = data_gc.get("l_prop")
        x = data_gc.get("x_l_prop")
        y = data_gc.get("y_l_prop")
        rotat = data_gc.get("rotat_l_prop")
        xs = ys = fix_xs_ys(data_gc.get("size_l_prop"), lg)
        main = data_gc.get("main_l_prop")
        sub = data_gc.get("sub_l_prop")
        outline = data_gc.get("outline_l_prop")

    try:
        return z, x, y, xs, ys, rotat, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_props, e))

def fix_shield(data_gc: dict, lg: str) -> tuple:
    """
    Récupere, transcrit le bouclier et ses caractéristiques GC/GP dans GN.
    Args:
        data_gc: dictionnaire des éléments du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur du bouclier GN et ses caractéristiques.
    """
    z = data_gc.get("shield")
    x = data_gc.get("x_shield")
    y = data_gc.get("y_shield")
    rotat = data_gc.get("rotat_shield")
    xs = ys = fix_xs_ys(data_gc.get("size_shield"), lg)
    main = data_gc.get("main_shield")
    sub = data_gc.get("sub_shield")
    outline = data_gc.get("outline_shield")

    try:
        return z, x, y, xs, ys, rotat, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_shield, e))
    
###     Hide

def fix_hide(data_gc: dict, lg: str) -> tuple:
    """
    Récupére la vision des éléments du corps GC/GP dans GN.
    Args:
        data_gc: dictionnaire des éléments du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: caractéristiques de la vision du corps GN.
    """
    outline = data_gc.get("display_outlines")
    head = data_gc.get("display_head")
    face = data_gc.get("display_face")
    hair = data_gc.get("display_hair")
    body = data_gc.get("display_body")
    shoulder = data_gc.get("display_shoulder")
    hand = data_gc.get("display_hand")
    back_shoulder = data_gc.get("display_back_shoulder")
    back_hand = data_gc.get("display_back_hand")
    thigh = data_gc.get("display_thigh")
    foot = data_gc.get("display_foot")
    back_thigh = data_gc.get("display_back_thigh")
    back_foot = data_gc.get("display_back_foot")
    colors = '0'

    try:
        return (outline, head, face, hair, body, shoulder, 
                hand, back_shoulder, back_hand, thigh, foot, 
                back_thigh, back_foot, colors)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_hide, e))

###     Chat

def fix_chat(data_gc: dict, lg: str) -> tuple:
    """
    Récupérer les caractéristiques du chat GC/GP dans GN.
    Args:
        data_gc: dictionnaire des éléments du personnage
        lg: langue du siteweb.
    Returns:
        tuple: caracteristiques du chat GN.
    """
    name_font = data_gc.get("name_font")
    chat_font = data_gc.get("chat_font")
    bubble_type = data_gc.get("bubble_type")
    chat_style = data_gc.get("chat_style")
    emote = str(int(data_gc.get("emote")) - 1)
    name_font_color = data_gc.get("name_font_color")
    main_bubble = data_gc.get("main_bubble")
    chat_font_color = data_gc.get("chat_font_color")
    outline_bubble = data_gc.get("outline_bubble")
    x, y, rotat = '0', '0', '0'
    xs, ys = '1', '1'
    
    try:
        return (name_font, chat_font, bubble_type, emote, chat_style, 
                name_font_color, chat_font_color, main_bubble, outline_bubble,
                x, y, rotat, xs, ys)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_chat, e))

###     Effects

def fix_effect(lg: str) -> tuple:
    """
    Définir l'effet de devant/derrière dans GN.
    Args:
        lg: langue du siteweb.
    Returns:
        tuple: valeur de l'effet de devant/derrière GN et ses 
        caractéristiques.
    """
    effect = '0'
    x, y, rotat = "0", "0", "0"
    xs, ys = "1", "1"
    main = sub = "FFFFFF"
    outline = '020202'

    try:
        return effect, x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_effect, e))

def fix_animations(lg: str) -> tuple:
    """
    Définir les animations GC.
    Args:
        lg: langue du siteweb.
    Returns:
        tuple: valeurs des animations.
    """
    ani_blink = ani_wings = ani_front_hair = ani_back_hair = ani_cape = ani_tail = "0"

    try:
        return ani_blink, ani_wings, ani_front_hair, ani_back_hair, ani_cape, ani_tail
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_animations, e))

###     Pet

def fix_pet(data_gc: dict, lg: str) -> tuple:
    """
    Définir l'animal de compagnie dans GC.
    Args:
        data_gc: dictionnaire des éléments du personnages
        lg: langue du siteweb.
    Returns:
        tuple: caracteristiques de l'animal de compagnie GC.
    """
    pet = data_gc.get("pet_choice")
    x = data_gc.get("x_pet")
    y = data_gc.get("y_pet")
    rotat = data_gc.get("rotat_pet")
    xs = fix_xs_ys(data_gc.get("xs_pet"), lg)
    ys = fix_xs_ys(data_gc.get("ys_pet"), lg)
    position = data_gc.get("pet_position")
    shadow = data_gc.get("pet_shadow")

    try:
        return pet, x, y, rotat, xs, ys, position, shadow
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_pet, e))
