### ----------------------------------------------------------------------- ###
                            ### Importation ###
### ----------------------------------------------------------------------- ###

    # Importation d'un module externe
from typing import Optional

    # Importation de fonctions et dictionnaires
from app.services import erreur_fct, hex_to_rgb, rgb_to_hex
from app.services import COLORS_GL_SKIN, COLORS_GL_SKIN_OUTLINE, RA
from app.services import COLORS_GL, COLORS_GL_OUTLINE

### ----------------------------------------------------------------------- ###
                   ### Fonctions de d'aide à la convertion ###
### ----------------------------------------------------------------------- ###

def fix_xs_ys(a: str, lg: str) -> str:
    """
    Transcrit la valeur de l'échelle x et y GC dans GL2.
    Args:
        a: valeur de l'échelle x ou y GC.
        lg: langue du site web.
    Returns:
        str: valeur de l'échelle x ou y GL2.
    """
    dico_xs_ys = { 
        '12': '11', '13': '12', '14': '13', '15': '14', '16': '15', '17': '16', 
        '18': '17', '19': '18', '20': '19', '1': '20', '2': '21', '3': '22', 
        '4': '23', '5': '24', '6': '25', '7': '26', '8': '27', '9': '28', 
        '10': '29', '11': '30'
    }
    try:
        return str(dico_xs_ys.get(a, 20))
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_xs_ys, e))

def fix_xs_ys_neg(a: str, lg: str) -> str:
    """
    Transcrit la valeur de l'échelle négative x et y GC dans GL2.
    Args:
        a: valeur de l'échelle x ou y GC.
        lg: langue du site web.
    Returns:
        str: valeur de l'échelle x ou y GL2.
    """
    dico_xs_ys_neg = { 
        '1': '-11', '2': '-11', '3': '-12', '4': '-12', '5': '-13', '6': '-13', '7': '-13',
        '8': '-14', '9': '-14', '10': '-15', '11': '-15', '12': '-7', '13': '-8', '14': '-8',
        '15': '-9', '16': '-9', '17': '-9', '18': '-9', '19': '-10', '20': '-10'
    }

    try:
        return str(dico_xs_ys_neg.get(a, 20))
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_xs_ys_neg, e))

def fix_x_y(a: str, type: str, lg: str) -> str:
    """
    Transcrit la valeur des coordonnées x ou y GC dans GL2.
    Args:
        a: valeur de la coordonnée x ou y GC.
        type: type de coordonnée 'x' ou 'y'.
        lg: langue du site web.
    Returns:
        str: valeur de la coordonnées x ou y GL2.
    """
    try:
        if type == 'x':
            x = abs(int(a))
            if x == 0:
                x_new = 0
            elif x <= 44:
                x_new = 55 * x / 44
            elif x <= 80:
                x_new = 55 + 45 * (x - 44) / (80 - 44)
            elif x <= 82:
                x_new = 100 + 5 * (x - 80) / (82 - 80)
            else:
                x_new = 105 + 2.5 * (x - 82)
            return str(round(x_new))
        elif type == 'y':
            y = abs(int(a))
            if y == 0:
                y_new = 0
            elif y <= 22:
                y_new = 27 * (22 - y) / 22
            elif y <= 58:
                y_new = 74 * (y - 22) / (58 - 22)
            else:
                pente = (74 - 0) / (58 - 22)
                y_new = 74 + pente * (y - 58)
            return str(round(y_new))
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_x_y, e))

def fix_x_y_hair_tip(a: str, type: str, lg: str) -> str:
    """
    Transcrit la valeur des coordonnées x ou y de l'ahoge GC dans GL2.
    Args:
        a: valeur de la coordonnée x ou y de l'ahoge GC.
        type: type de coordonnée 'x' ou 'y'.
        lg: langue du site web.
    Returns: 
        str: valeur de la coordonnées x ou y du hair tip GL2.
    """
    try:
        if type == 'x':
            x = abs(int(a))
            if x <= 0:
                x_new = 11
            elif x <= 26:
                x_new = 11 + 33 * x / 26
            elif x <= 44:
                x_new = 44 + 23 * (x - 26) / (44 - 26)
            elif x <= 64:
                x_new = 67 + 26 * (x - 44) / (64 - 44)
            elif x <= 74:
                x_new = 93 + 13 * (x - 64) / (74 - 64)
            else:
                # Extrapolation linéaire au-delà de x=74
                pente = (106 - 93) / (74 - 64)
                x_new = 106 + pente * (x - 74)
            return str(round(x_new))
        elif type == 'y':
            y = abs(int(a))
            if y <= 0:
                y_new = 3
            elif y <= 2:
                y_new = 3 + 3 * y / 2
            elif y <= 36:
                y_new = 6 + 41 * (y - 2) / (36 - 2)
            elif y <= 48:
                y_new = 47 + 16 * (y - 36) / (48 - 36)
            elif y <= 62:
                y_new = 63 + 15 * (y - 48) / (62 - 48)
            else:
                pente = (78 - 63) / (62 - 48)
                y_new = 78 + pente * (y - 62)
            return str(round(y_new))
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_x_y_hair_tip, e))

def fix_xs_head(a: str, lg: str) -> str:
    """
    Adapte la valeur de l'échelle de l'axe de abscisse de la taille (de la tête) GC à celle GL2.
    Args:
        a: valeur de l'échelle x GC.
        lg: langue du site web.
    Returns: 
        str: valeur de l'échelle x GL2.
    """
    dico_xs_head = { 
        25: 6, 24: 7, 23: 8, 22: 9, 21: 10, 20: 19, 19: 18, 18: 17, 17: 16, 16: 15, 
        15: 14, 14: 13, 13: 12, 12: 11, 1: 20, 2: 21, 3: 22, 4: 23, 5: 24, 6: 25, 
        7: 26, 8: 27, 9: 28, 10: 34, 11: 10, 26: 29, 27: 30, 28: 31, 29: 32, 30: 33
    }
    try:
        return str(dico_xs_head.get(int(a)))
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_xs_head, e))

def fix_rotation_skew(a: str, lg: str) -> tuple:
    """
    Adapte la valeur de la rotation GC à celle GL2.
    Args:
        a: valeur du type de rotation GC.
        lg: langue du site web.
    Returns:
        tuple: valeur la rotation GL2, xskew et yskew.
    """
    dico_rotat_skew = {
        2: (0, -2, 0), 3: (0, -6, 0), 4: (0, 12, 0), 5: (20, -4, 0),
        6: (30, -5, 1), 7: (52, 0, 0), 8: (90, 0, 0), 9: (138, 0, 0),
        10: (180, 0, 0), 11: (216, 0, 0), 12: (270, 0, 0), 13: (300, 0, 0),
        14: (328, 0, 0), 15: (328, 2, 0), 16: (328, 2, 0), 17: (328, 2, 0),
        18: (340, 5, 8), 19: (0, 8, 0), 20: (0, 4, 0), 22: (0, -4, 0),
        23: (0, -7, 0), 24: (0, -5, 0), 25: (34, 0, 0), 26: (90, 0, 0),
        28: (90, 0, 0), 29: (0, 8, 0), 30: (0, 4, 0)
    }

    rotation, xskew, yskew = dico_rotat_skew.get(int(a), (0, 0, 0))

    try:
        return str(rotation), str(xskew), str(yskew)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_rotation_skew, e))

def fix_rotation(a: str, lg: str) -> str:
    """
    Adapte la valeur de la rotation sur une base 360.
    Args:
        a: valeur de la rotation.
        lg: langue du site web.
    Returns: valeur la rotation sur une base 360.
    """
    if 0 <= int(a) <= 360:
        rotation = a
    elif -360 <= int(a) < 0:
        rotation = int(a) + 360
    else:
        if int(a) > 0:
            rotation = int(a) % 360
        else:
            rotation = -int(a) % 360 
    
    try:
        return str(rotation)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_rotation, e))

def fix_trim_iris1(a: str, lg: str) -> str:
    """
    Assombrit la couleur de la base de l'iris de l'oeil (droit) 1 avec un facteur fixe de 0,75.
    Args:
        a: code hexadécimal de la couleur à foncer.
        lg: langue du site web.
    Returns:
        str: code hexadécimal de la couleur foncée.
    """
    r, v, b = hex_to_rgb(a, lg)
    r = r * 0.75
    v = v *0.75
    b = b * 0.75
    couleur = rgb_to_hex(round(r), round(v), round(b), lg)

    try:
        return couleur
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_trim_iris1, e))

def fix_scelera(a: str, lg: str) -> str:
    """
    Assombrit la couleur de la peau avec un facteur fixe de 0,7.
    Args:
        a: code hexadécimal de la couleur à foncer.
        lg: langue du site web.
    Returns:
        str: code hexadécimal de la couleur foncée.
    """
    r, v, b = hex_to_rgb(a, lg)
    r = r * 0.78
    v = v *0.78
    b = b * 0.78
    couleur = rgb_to_hex(round(r), round(v), round(b), lg)

    try:
        return couleur
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_scelera, e))

def fix_shade_iris(a: str, lg: str) -> str:
    """
    Eclaircir la couleur de la base de l'iris de l'oeil (droit) avec des facteurs fixes.
    Args:
        a: code hexadécimal de la couleur à éclaircir.
        lg: langue du site web.
    Returns:
        str: code hexadécimal de la couleur éclaircie.
    """
    r, v, b = hex_to_rgb(a, lg)
    r = min(255, r + 37)
    v = min(255, v + 38)
    b = min(255, b + 23)
    couleur = rgb_to_hex(r, v, b, lg)

    try:
        return couleur
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_shade_iris, e))

def fix_base_iris69(main: str, sub: str, lg: str) -> str:
    """
    Détermine la base pour l'oeil (droit) GC 69 version GL2 selon le main et le sub originaux.
    Args:
        main: code héxadécimal de la couleur principale de l'oeil (droit) 69 
        sub: code héxadécimal de la couleur secondaire de l'oeil (droit) 69.
        lg: langue du site web.
    Returns:
        str: code hexadécimal de la base de l'oeil (droit) GC 69 version GL2.
    """
    main_r, main_v, main_b = hex_to_rgb(main, lg)
    sub_r, sub_v, sub_b = hex_to_rgb(sub, lg)

    if main == 'FFFFFF':
        return sub

    luminosite_sub = (sub_r + sub_v + sub_b) / (3*255)

    alpha = 0.1 + (0.4 - 0.1) * (1 - luminosite_sub)

    new_r = int(sub_r + (main_r - sub_r) * alpha * (1 - sub_r / 255))
    new_v = int(sub_v + (main_v - sub_v) * alpha * (1 - sub_v / 255))
    new_b = int(sub_b + (main_b - sub_b) * alpha * (1 - sub_b / 255))

    new_r = max(0, min(255, new_r))
    new_v = max(0, min(255, new_v))
    new_b = max(0, min(255, new_b))

    base = rgb_to_hex(new_r, new_v, new_b, lg)
    try:
        return base
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_base_iris69, e))

def fix_line_iris80(line: str, lg: str) -> str:
    """
    Eclaircir la couleur de la ligne de l'iris de l'oeil (droit) 80 avec des facteurs fixes.
    Args:
        line: code hexadécimal de la couleur du contour à éclaircir.
        lg: langue du site web.
    Returns:
        str: code hexadécimal de la couleur éclaircie.
    """
    r, v, b = hex_to_rgb(line, lg)

    # Rouge
    if r < 50:
        if r < 30:
            new_r = min(255, r + 54)
        else:
            new_r = min(255, r + 50)
    elif 50 <= r < 150:
        new_r = min(255, r + 23)
    else:
        new_r = min(255, r + 6)

    # Vert
    if v == 0:
        new_v = min(255, v + 63)
    elif 0 < v < 50:
        new_v = min(255, v + 52)
    elif 50 <= v < 80:
        new_v = min(255, v + 43)
    elif 80 <= v < 200:
        new_v = min(255, v + 42)
    else:
        new_v = max(0, v - 2)

    # Bleu
    if b == 0:
        new_b = min(255, b + 63)
    elif 0 < b < 50:
        if b < 40:
            new_b = min(255, b + 53)
        else:
            new_b = min(255, b + 63)
    elif 50 <= b < 200:
        new_b = min(255, b + 27)
    else:
        new_b = max(0, b - 2)

    new_line = rgb_to_hex(new_r, new_v, new_b, lg)

    try:
        return new_line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_line_iris80, e))

def fix_shade_mouth72(main: str, lg: str) -> str:
    """
    Assombrit la couleur de la base de la bouche 72 avec un facteur fixe de 0,66.
    Args:
        main: code hexadécimal de la couleur à foncer.
        lg, langue du site web.
    Returns: code hexadécimal de la couleur foncée.
    """
    r_main, g_main, b_main = hex_to_rgb(main, lg)

    r = int(r_main * 0.66)
    g = int(g_main * 0.66)
    b = int(b_main * 0.66)

    shade = rgb_to_hex(r, g, b, lg)

    try:
        return shade
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_shade_mouth72, e))

def fix_shade_mouth102(main: str, lg: str) -> str:
    """
    Assombrit la couleur de la base de la bouche 102 avec des facteurs fixes.
    Args:
        main: code hexadécimal de la couleur à foncer.
        lg: langue du site web.
    Returns:
        str: code hexadécimal de la couleur foncée.
    """
    r_main, g_main, b_main = hex_to_rgb(main, lg)

    r = max(r_main - 0x38, 0)
    g = max(g_main - 0x1D, 0)
    b = max(b_main - 0x1D, 0)

    shade = rgb_to_hex(r, g, b, lg)

    try:
        return shade
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_shade_mouth102, e))

def fix_trim1_jacket61(main: str, lg: str) -> str:
    """
    Assombrit la couleur de la base de la veste 61 avec des facteurs fixes.
    Args:
        main: code hexadécimal de la couleur à foncer.
        lg: langue du site web.
    Returns: 
        str: code hexadécimal de la couleur foncée.
    """
    r_main, g_main, b_main = hex_to_rgb(main, lg)

    r = max(r_main - 0x8D, 0)
    g = max(g_main - 0x8D, 0)
    b = max(b_main - 0x8D, 0)

    trim = rgb_to_hex(r, g, b, lg)

    try:
        return trim
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_trim1_jacket61, e))

def fix_color_effect(color_5: str, effect_tint_color: str, tint: str, lg: str) -> str:
    """
    Fait une interpolation linéaire entre 2 couleurs.
    Args:
        color: code hexadécimal de la couleur à interpoler à 5%.
        effect_tint_color: code hexadécimal de la couleur cible.
        tint: valeur de la teinte.
        lg: langue du site web.
    Returns:
        str: code hexadécimal de la couleur interpolée.
    """
    t = tint / 20

    r5, g5, b5 = hex_to_rgb(color_5, lg)
    re, ge, be = hex_to_rgb(effect_tint_color, lg)

    # Interpolation inversée
    r0 = int((r5 - 0.05 * re) / 0.95)
    g0 = int((g5 - 0.05 * ge) / 0.95)
    b0 = int((b5 - 0.05 * be) / 0.95)

    r0 = max(0, min(255, r0))
    g0 = max(0, min(255, g0))
    b0 = max(0, min(255, b0))

    # Interpolation linéaire
    r = int(r0 + (re - r0) * t)
    g = int(g0 + (ge - g0) * t)
    b = int(b0 + (be - b0) * t)

    r = max(0, min(255, r))
    g = max(0, min(255, g))
    b = max(0, min(255, b))

    color = rgb_to_hex(r, g, b, lg)

    try:
        return color
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_color_effect, e))

def fix_trim_skin(base: str, lg: str) -> str:
    """
    Fait une interpolation linéaire entre une couleur et le noir.
    Args:
        base: code hexadécimal de la couleur à interpoler.
        lg: langue du site web.
    Returns:
        str: code hexadécimal de la couleur interpolée.
    """
    r, g, b = hex_to_rgb(base, lg)
    pourcentage = 5

    r_dark = int(r * (1 - pourcentage / 100))
    g_dark = int(g * (1 - pourcentage / 100))
    b_dark = int(b * (1 - pourcentage / 100))

    trim = rgb_to_hex(r_dark, g_dark, b_dark, lg)

    try:
        return trim
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_trim_skin, e))

def fix_skin_colors(data_gl: dict, lg: str) -> tuple:
    """
    Retourne les couleurs de la peau Gl dans GL2.
    Args:
        data_gl: dictionnaire des données du peronnage.
        lg: langue du site web.
    Returns:
        tuple: codes hexadécimaux des couleurs de la peau.
    """

    base = COLORS_GL_SKIN.get(data_gl.get("pskinc"))
    trim = fix_trim_skin(base, lg)
    line = COLORS_GL_SKIN_OUTLINE.get(data_gl.get("pskinc"))

    try:
        return base, trim, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_skin_colors, e))

def fix_colors(couleur: int, lg: str, couleur_secondaire: Optional[int] = None) -> tuple:
    """
    Retourne les couleurs Gl dans GL2.
    Args:
        couleur: couleur GL.
        lg: langue du site web.
        couleur_secondaire: couleur secondaire GL.
    Returns:
        tuple: codes hexadécimaux des couleurs de la peau.
    """

    base = COLORS_GL.get(couleur)
    line = COLORS_GL_OUTLINE.get(couleur)

    if couleur_secondaire:
        trim = COLORS_GL.get(couleur_secondaire)
    else:
        trim = base

    try:
        return base, trim, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_colors, e))

def fix_crane(a: str, lg: str) -> str:
    """
    Grise une couleur.
    Args:
        a: code hexadécimal de la couleur à transformer.
        lg: langue du site web.
    Returns:
        str: code hexadécimal de la couleur grisée.
    """
    desaturation_factor = 0.5
    brightness_factor = 1.2
    r, g, b = hex_to_rgb(a, lg)

    luminosite = 0.2126 * r + 0.7152 * g + 0.0722 * b

    # Désaturation : mélange entre la couleur originale et le gris
    r = int(r * (1 - desaturation_factor) + luminosite * desaturation_factor)
    g = int(g * (1 - desaturation_factor) + luminosite * desaturation_factor)
    b = int(b * (1 - desaturation_factor) + luminosite * desaturation_factor)

    # Ajustement de la luminosité
    r = min(255, int(r * brightness_factor))
    g = min(255, int(g * brightness_factor))
    b = min(255, int(b * brightness_factor))

    couleur = rgb_to_hex(round(r), round(g), round(b), lg)

    try:
        return couleur
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_crane, e))
    
def create_message(data_gl: dict, formulaire: dict, lg: str) -> str:
    """
    Crée un message d'alerte sur les différences notables lors de la converstion.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        str: message d'alerte.
    """
    absence = ""
    difference = ""
    
    message = ""


    if data_gl.get("pstan") > 3:
        difference += f"{RA.get(lg).get("pose")}"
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
    
    if data_gl.get("peyes") == 26:
        absence += f"{RA.get(lg).get("pupils")}"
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
    