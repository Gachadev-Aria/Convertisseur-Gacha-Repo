### ----------------------------------------------------------------------- ###
                            ### Importations ###
### ----------------------------------------------------------------------- ###

    # Importations de dictionnaires et de fonctions
from app.services import COLORS_GL_GC, COLORS_GL_GC_OUTLINE, COLORS_GL_GC_SKIN
from app.services import COLORS_GL_GC_SKIN_OUTLINE, RA
from app.services import erreur_fct, rgb_to_hex

    # Importation de module externe
import colorsys

### ----------------------------------------------------------------------- ###
                ### Fonctions pour faciliter la convertion ###
### ----------------------------------------------------------------------- ###

def fix_color(a: str, lg: str) -> str:
    """
    Transcrit la couleur GL dans GC/GP.
    Args:
        a: numéro de la couleur à transcrire.
        lg: langue du siteweb.
    Returns:
        str: code hexadécimal de la couleur.
    """
    try:
        return COLORS_GL_GC.get(a)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_color, e))
    
def fix_outline(a: str, lg: str) -> str:
    """
    Fonction permettant de transcrire la couleur de contour GL dans GC.
    Args:
        a: numéro de la couleur principale des cheveux à transcrire.
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        str: code hexadécimal de la couleur de contour.
    """
    try:
        return COLORS_GL_GC_OUTLINE.get(a)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_color, e))
    
def fix_sub_hair(formulaire: dict, data_gl: dict, lg: str) -> str:
    """
    Fonction permettant de transcrire la seconde couleur des cheveux 
    GL dans GC/GP.
    Args:
        formulaire: réponses au formulaire du siteweb.
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        str: code hexadécimal de la seconde couleur des cheveux.
    """
    try:
        if formulaire.get("hair") == "oui":
            return fix_color(data_gl.get("fadecolor"), lg)
        else:
            return fix_color(data_gl.get("haircolor"), lg)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_sub_hair, e))
    
def fix_eye_outline_color(eyecolor_hex: str, lg: str) -> str:
    """
    Fonction permettant de passer du code RGB d'une couleur à son code
    héxadécimal.
    Args:
        eyecolor_hex: code hexadécimal de la couleur de l'oeil.
        lg: langue du siteweb.
    Returns:
        str: code hexadécimal de la couleur après transcription.
    """
    r, g, b = rgb_to_hex(eyecolor_hex)

    h, s, v = colorsys.rgb_to_hsv(r, g, b)

    new_s = s * 0.7  # Réduire la saturation de 30%
    new_v = v * 0.6  # Réduire la valeur de 40%

    new_r, new_g, new_b = colorsys.hsv_to_rgb(h, new_s, new_v)

    outline_color = rgb_to_hex(new_r, new_g, new_b)

    try:
        return outline_color
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_eye_outline_color, e))

def fix_skin_color(a: str, lg: str) -> str:
    """
    Fonction permettant de transcrire la couleur de la peau GL dans GC/GP.
    Args:
        a: numéro de la couleur de la peau à transcrire.
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        str: code hexadécimal de la couleur de la peau.
    """

    try:
        return COLORS_GL_GC_SKIN.get(a)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_skin_color, e))
    
def fix_skin_outline(a: str, lg: str) -> str:
    """
    Transcrit la couleur de contour de la peau GL dans GC.
    Args:
        a: numéro de la couleur de la peau à transcrire.
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        str: code hexadécimal de la couleur de contour de la peau.
    """
    try:
        return COLORS_GL_GC_SKIN_OUTLINE.get(a)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_skin_outline, e))

def fix_bg_fg(lg: str) -> tuple:
    """
    Fonction permettant de définir les caractéristiques 
    de l'arrière-plan et du premier plan dans GC/GP.
    Args:
        lg: langue du siteweb.
    Returns:
        tuple: caracteristiques de l'arrière-plan et du 
        premier plan dans GC/GP.
    """
    bg, fg = "1", "1"
    x_bg, y_bg, xs_bg, ys_bg = "0", "0", "1", "1"
    tint_bg = tint_fg = "0"
    bg_tint_color = fg_tint_color = "020202"
    main_bg = sub_bg = "FFFFFF"

    try:
        return (bg, x_bg, y_bg, xs_bg, ys_bg, tint_bg, bg_tint_color, 
                main_bg, sub_bg, fg, tint_fg, fg_tint_color)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_bg_fg, e))
    
def create_message(formulaire: dict, data_gl: dict, lg: str) -> str:
    """
    Fonction permettant de faire un message d'alerte sur les différences notables
    lors de la converstion.
    Args:
        formulaire: réponse au formulaire du siteweb.
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        str: message d'alerte.
    """
    absence = ""
    difference = ""
    
    if (data_gl.get("pstan") in 
        [58, 59, 61, 89, 96, 97, 98, 102, 134, 166, 170, 175, 176, 177, 234, 235, 304, 307, 338, 341, 
            352, 355, 359, 360, 363, 367, 368, 371, 373, 380, 382, 398, 399, 402, 403, 404, 418] 
        or 203 <= data_gl.get("pstan") <= 228):
        absence += f"\n{RA.get(lg).get("pose")}"
    if data_gl.get("ppony") in [67, 68]:
        absence += f"\n{RA.get(lg).get("ponytail")}"
    if data_gl.get("pmout") in [64, 77, 84, 100, 147, 148, 149, 150, 160, 164, 171, 202]:
        absence += f"\n{RA.get(lg).get("mouth")}"
    if data_gl.get("pshir") in [27, 28, 50, 58, 68, 69, 74, 88, 97, 99]:
        absence += f"\n{RA.get(lg).get("shirt")}"
    if data_gl.get("pslee") == 53:
        absence += f"\n{RA.get(lg).get("sleeves")}"
    if data_gl.get("pglov") in [12, 21, 22, 36]:
        absence += f"\n{RA.get(lg).get("gloves")}"
    if data_gl.get("pfron") == 263 and data_gl.get("haircoloralt") != 121:
        absence += f"\n{RA.get(lg).get("hair_highlight")}"

    difference += f"\n{RA.get(lg).get("color")}"
    if data_gl.get("pstan") in [16, 60, 63, 125, 142, 173, 174, 212, 233] or 145 <= data_gl.get("pstan") <= 156:
        difference += f"\n{RA.get(lg).get("pose")}"
    if formulaire.get("headsize") != 5:
        difference += f"\n{RA.get(lg).get("headsize")}"
    if data_gl.get("peyes") in [33, 34, 35, 52, 61, 76, 81]:
        difference += f"\n{RA.get(lg).get("eyes")}"
    if data_gl.get("ppupi") == 1 and data_gl.get("peyes") in [69, 71]:
        difference += f"\n{RA.get(lg).get("pupils")}"
    if data_gl.get("pbrow") in [7, 10, 47, 48, 49, 50, 55]:
        difference += f"\n{RA.get(lg).get("eyebrows")}"
    if formulaire.get("preset") in [3, 4, 5, 8, 9, 10]:
        difference += f"\n{RA.get(lg).get("presets")}"
    if data_gl.get("pmout") in [35, 36, 50, 69, 71, 75, 76, 86, 105, 106, 108, 110, 114, 118, 119, 139, 152, 153, 157, 173, 174, 179]:
        difference += f"\n{RA.get(lg).get("mouth")}"
    if data_gl.get("pacce") == 67:
        difference += f"\n{RA.get(lg).get("nose")}"
    if data_gl.get("pglas") in [27, 28, 29, 30]:
        difference += f"\n{RA.get(lg).get("face_shadow")}"
    if data_gl.get("pglas") not in [0, 15, 17, 18, 21, 25, 26, 27, 28, 29, 30, 32, 33, 45, 51, 52]:
        difference += f"\n{RA.get(lg).get("position_glasses")}"
    if data_gl.get("pglas") in [15, 24]:
        difference += f"\n{RA.get(lg).get("glasses")}"
    if data_gl.get("pacce") in [2, 5, 58, 78, 104]:
        difference += f"\n{RA.get(lg).get("face_acc_middle")}"
    if data_gl.get("phat") in [83, 92, 94, 114]:
        difference += f"\n{RA.get(lg).get("hat")}"
    if data_gl.get("pshir") in [16, 17, 18, 20, 21, 22, 23, 26, 31, 33, 48, 51, 54, 56, 59, 62, 71, 73, 92, 93, 94, 98, 100]:
        difference += f"\n{RA.get(lg).get("shirt")}"
    if data_gl.get("pshir") == 78:
        difference += f"\n{RA.get(lg).get("jacket")}"
    if data_gl.get("pslee") in [41, 48, 57, 62]:
        difference += f"\n{RA.get(lg).get("sleeves")}"
    if data_gl.get("ppant") in [38, 42, 54]:
        difference += f"\n{RA.get(lg).get("pants")}"
    if data_gl.get("ppant") in [17, 35, 36, 37, 40, 41, 44, 45, 53]:
        difference += f"\n{RA.get(lg).get("socks")}"
    if data_gl.get("pshoe") == 43:
        difference += f"\n{RA.get(lg).get("shoes")}"
    if data_gl.get("pbelt") == 58:
        difference += f"\n{RA.get(lg).get("skirt")}"
    if data_gl.get("pglov") in [4, 14, 31]:
        difference += f"\n{RA.get(lg).get("gloves")}"
    if data_gl.get("pscar") in [20, 53]:
        difference += f"\n{RA.get(lg).get("scarf1")}"
    if data_gl.get("ptail") == 16:
        difference += f"\n{RA.get(lg).get("tail")}"    
    if data_gl.get("pshie") in [2, 4]:
        difference += f"\n{RA.get(lg).get("shield")}"
    if data_gl.get("pfron") in [132, 133, 134] and data_gl.get("haircoloralt") != 121:
        difference += f"\n{RA.get(lg).get("hair_highlight")}"
    
    message = ""
    if absence and difference:
        message = f"{RA.get(lg).get("absence")}{absence}\n{RA.get(lg).get("difference")}{difference}"
    elif absence:
        message = f"{RA.get(lg).get("absence")}{absence}"
    elif difference:
        message = f"{RA.get(lg).get("difference")}{difference}"
    else:
        message = ""

    try:
        return message
    except Exception as e:
        raise Exception(erreur_fct(lg, create_message, e))
    