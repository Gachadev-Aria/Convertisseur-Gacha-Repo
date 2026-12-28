### ----------------------------------------------------------------------- ###
                ### Importations de fonctions et dictionnaire  ###
### ----------------------------------------------------------------------- ###
from app.services import erreur_fct
from app.services.gl_gc.fct_fix import fix_skin_color, fix_skin_outline
from app.services import DICO_POSE_GL_GC

### ----------------------------------------------------------------------- ###
                ### Fonction de convertion pour le corps ###
### ----------------------------------------------------------------------- ###

def fix_icon(data_gl: dict, lg: str) -> str:
    """
    Transcrit l'icône GL dans GC/GP.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        str: icône GC/GP.
    """
    try:
        return str(data_gl.get("pgend"))
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_icon, e))

def fix_skin(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit la couleur de la peau GL dans GC/GP.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: couleurs de la peau.
    """
    main = fix_skin_color(data_gl.get("pskinc"), lg)
    outline = fix_skin_outline(data_gl.get("pskinc"), lg)

    try:
        return main, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_skin, e))

def fix_xs_head_size_height(data_gl: dict, lg: str, formulaire: dict) -> tuple:
    """
    Détermine l'échelle de la taille et de la tête dans GC/GP 
    Transcrit la taille et la tête GL dans GC/GP.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
        formulaire: dictionnaire des données du formulaire.
    Returns:
        tuple: caractéristiques de la tête et de la taille.
    """
    dico_xs_head_height = {
        10: ("11", "19"), 9: ("13", "18"), 8: ("15", "17"), 7: ("17", "17"), 
        6: ("19", "6"), 5: ("1", "4"), 4: ("3", "4"), 3: ("5", "3"),
        2: ("7", "2"), 1: ("9", "2")
    }
    a = dico_xs_head_height.get(data_gl.get("pheig"))
    
    height, head_size = xs_height, xs_head = a
    
    if 240 < data_gl.get("pstan") < 253:
        if int(xs_height) < 11:
            xs_height = int(xs_height) + (11 - int(height))
        else:
            xs_height = int(xs_height) - (int(height) - 11)

    elif 228 < data_gl.get("pstan") < 241:
        if int(xs_height) < 11:
            xs_height = int(xs_height) - int(height) - 2
        else:
            xs_height = int(xs_height) - int(height)
    else:
        dico_headsize_xs = {
            5: (13, 17), 6: (15, 33), 7: (16, 20), 1: (17, 31), 
            2: (18, 31), 3: (1, 4), 4: (3, 8)}
        head_size, xs_head = dico_headsize_xs.get(formulaire.get("headsize"))
        
    try:
        return height, xs_height, head_size, xs_head
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_xs_head_size_height, e))

def fix_pose(data_gl: dict, formulaire: dict, lg: str) -> tuple:
    """
    Transcrit la pose GL dans GC/GP.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: caractéristiques de la pose et de la rotation de la tête.
    """
    a = data_gl.get("pstan")

    pose = DICO_POSE_GL_GC.get(a, 1)

    dico_rotat_head = {
        18: "19", 19: "6", 28: "6", 57: "4", 115: "12", 125: "6", 162: "12", 165: "12",
        168: "12", 230: "6", 231: "20", 238: "6", 242: "6", 243: "20", 250: "6", 362: "13",
        365: "12", 387: "20", 389: "4",
    }
    rotat_head = dico_rotat_head.get(a, "1")

    if a in [115]:
        flip = 2
    else:
        flip = 1
    
    rotat_pose = 0

    if formulaire.get("shadow") == "oui":
        shadow = "1"
    else:
        shadow = "0"
    main_shadow = "020202"

    l_hand, r_hand = "1", "2"

    if (int(pose) in 
        [4, 5, 18, 22, 23, 25, 30, 39, 56, 58, 59, 63, 67, 68, 77, 78, 103, 104, 139, 152, 
            153, 154, 238, 239, 278]):
        l_hand = "2"
    if int(pose) in [317, 529, 530, 531]:
        r_hand = "1"

    try:
        return pose, rotat_head, flip, rotat_pose, shadow, main_shadow, l_hand, r_hand
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_pose, e))

