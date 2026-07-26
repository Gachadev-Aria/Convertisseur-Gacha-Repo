### ----------------------------------------------------------------------- ###
                            ### Importation ###
### ----------------------------------------------------------------------- ###

    # Importation de module externe
import math, json

    # Importation de module interne
from app.services.docjson import lb

### ----------------------------------------------------------------------- ###
                   ### Fonctions de d'aide à la convertion ###
### ----------------------------------------------------------------------- ###

def fix_xs_ys(a: str, lg: str) -> str:
    """
    Fonction permettant de transcrire la valeur de l'échelle x et y GC dans GL2.
    Args:
        a: valeur de l'échelle x ou y GC.
        lg: langue du siteweb.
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
        raise Exception(f"{lb.get(lg).get("fix_xs_ys")} {e}")

def fix_xs_ys_neg(a: str, lg: str) -> str:
    """
    Fonction permettant de transcrire la valeur de l'échelle négative x et y GC dans GL2.
    Args:
        a: valeur de l'échelle x ou y GC.
        lg: langue du siteweb.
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
        raise Exception(f"{lb.get(lg).get("fix_xs_ys_neg")} {e}")

def fix_x_y(a: str, type: str, lg: str) -> str:
    """
    Fonction permettant de transcrire la valeur des coordonnées x ou y GC dans GL2.
    Args:
        a: valeur de la coordonnée x ou y GC.
        type: type de coordonnée 'x' ou 'y'.
        lg: langue du siteweb.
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
        raise Exception(f"{lb.get(lg).get("fix_x_y").get(type)} {e}")

def fix_x_y_hair_tip(a: str, type: str, lg: str) -> str:
    """
    Fonction permettant de transcrire la valeur des coordonnées x ou y de l'ahoge 
    GC dans GL2.
    Args:
        a: valeur de la coordonnée x ou y de l'ahoge GC.
        type: type de coordonnée 'x' ou 'y'.
        lg: langue du siteweb.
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
        raise Exception(f"{lb.get(lg).get("fix_x_y_hair_tip").get(type)}: {e}")

def fix_xs_head(a: str, lg: str) -> str:
    """
    Fonction permettant d'adapter la valeur de l'échelle de l'axe de abscisse
    de la taille (de la tête) GC à celle GL2.
    L'ordre de l'échelle x GC est assez différente de celle GL2.
    Args:
        a: valeur de l'échelle x GC.
        lg: langue du siteweb.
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
        raise Exception(f"{lb.get(lg).get("fix_xs_head")} {e}")

def fix_head_rotation(a: str, data_gc: dict, lg: str) -> str:
    """
    Fonction permettant de transcrire la valeur de la rotation de la tête GC
    dans GL2.
    Args:
        a: valeur de l'échelle x ou y de la tête GC.
        data_gc: dictionnaire des éléments du personnage.
    Returns: 
        str: valeur de l'échelle x ou y GL2.
    """
    dico_head_rotation = {
        2: 5, 3: 10, 4: 15, 5: 20, 6: 25, 7: 335, 8: 340, 9: 345, 10: 350, 
        11: 355, 13: 5, 14: 10, 15: 15, 16: 20, 17: 25, 18: 335, 19: 340, 
        20: 345, 21: 350, 22: 355
    }

    rotation = str(dico_head_rotation.get(int(a), 0))
    
    try:
        return rotation
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_head_rotation")} {e}")

def fix_rotation_skew(a: str, lg: str) -> tuple:
    """
    Fonction permettant d'adapter la valeur de la rotation GC à celle GL2.
    En effet, il n'y a que 30 types de rotation possibles pour certains éléments.
    Args:
        a: valeur du type de rotation GC.
        lg: langue du siteweb.
    Returns:
        tuple: valeur la rotation GL2, xskew et yskew.
    """
    if int(a) == 1 or int(a) == 21 or int(a) == 27:
        rotation, xskew, yskew = '0', '0', '0'
    elif int(a) == 2:
        rotation, xskew, yskew = '0', '-2', '0'
    elif int(a) == 3:
        rotation, xskew, yskew = '0', '-6', '0'
    elif int(a) == 4:
        rotation, xskew, yskew = '0', '-12', '0'
    elif int(a) == 5:
        rotation, xskew, yskew = '20', '-4', '0'
    elif int(a) == 6:
        rotation, xskew, yskew = '30', '-5', '1'
    elif int(a) == 7:
        rotation, xskew, yskew = '52', '0', '0'
    elif int(a) == 8 or int(a) == 26 or int(a) == 28:
        rotation, xskew, yskew = '90', '0', '0'
    elif int(a) == 9:
        rotation, xskew, yskew = '138', '0', '0'
    elif int(a) == 10:
        rotation, xskew, yskew = '180', '0', '0'
    elif int(a) == 11:
        rotation, xskew, yskew = '216', '0', '0'
    elif int(a) == 12:
        rotation, xskew, yskew = '270', '0', '0'
    elif int(a) == 13:
        rotation, xskew, yskew = '300', '0', '0'
    elif int(a) == 14:
        rotation, xskew, yskew = '328', '0', '0'
    elif int(a) in [15, 16, 17]:
        rotation, xskew, yskew = '328', '2', '0'
    elif int(a) == 18:
        rotation, xskew, yskew = '340', '5', '8'
    elif int(a) in [19, 29]:
        rotation, xskew, yskew = '0', '8', '0'
    elif int(a) in [20, 30]:
        rotation, xskew, yskew = '0', '4', '0'
    elif int(a) == 22:
        rotation, xskew, yskew = '0', '-4', '0'
    elif int(a) == 23:
        rotation, xskew, yskew = '0', '-7', '0'
    elif int(a) == 24:
        rotation, xskew, yskew = '0', '-5', '0'
    elif int(a) == 25:
        rotation, xskew, yskew = '34', '0', '0'
    else:
        rotation, xskew, yskew = '0', '0', '0'

    try:
        return rotation, xskew, yskew
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_rotation_skew")} {e}")

def fix_rotation(a: str, lg: str) -> str:
    """
    Fonction permettant d'adapter la valeur de la rotation sur une base 360.
    Parfois la valeur de la rotation dépasse 360, donc on détermine le reste de
    la division euclidienne par 360.
    Args:
        a: valeur de la rotation.
        lg: langue du siteweb.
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
        raise Exception(f"{lb.get(lg).get("fix_rotation")}: {e}")

def hex_to_rgb(hex_code: str, lg: str) -> tuple:
    """
    Fonction permettant de passer du code héxadécimale d'une couleur à son code
    RGB.
    Args:
        hex_code: code hexadécimal de la couleur.
        lg: langue du siteweb.
    Returns:
        tuple: code RGB de la couleur.
    """
    rvb = tuple(int(hex_code[i:i+2], 16) for i in (0, 2, 4))
    r, v, b = rvb

    try:
        return r, v, b
    except Exception as e:
        raise Exception(f" {lb.get(lg).get("hex_to_rbg")} {e}")

def rgb_to_hex(r: str, v: str, b: str, lg: str) -> str:
    """
    Fonction permettant de passer du code RGB d'une couleur à son code
    héxadécimal.
    Args:
        r: partie rouge du code RGB de la couleur
        v: partie verte du code RGB de la couleur 
        b: partie bleue du code RGB de la couleur.
        lg: langue du siteweb.
    Returns: 
        str: code hexadécimal de la couleur.
    """
    code_hex = "#{:02x}{:02x}{:02x}".format(r, v, b)
    couleur = code_hex.lstrip('#')

    try:
        return couleur.upper()
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("rgb_to_hex")} {e}")

def fix_trim_iris1(a: str, lg: str) -> str:
    """
    Fonction permettant de foncer la couleur de la base de l'iris de l'oeil
    (droit) 1 avec un facteur fixe de 0,75.
    Args:
        a: code hexadécimal de la couleur à foncer.
        lg: langue du siteweb.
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
        raise Exception(f"{lb.get(lg).get("fix_trim_iris1")} {e}")

def fix_shade_iris(a: str, lg: str) -> str:
    """
    Fonction permettant d'éclaircir la couleur de la base de l'iris de l'oeil
    (droit) avec des facteurs fixes.
    Args:
        a: code hexadécimal de la couleur à éclaircir.
        lg: langue du siteweb.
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
        raise Exception(f"{lb.get(lg).get("fix_shade_iris")} {e}")

def fix_base_iris69(main: str, sub: str, lg: str) -> str:
    """
    Fonction permettant de déterminer la base pour l'oeil (droit) GC 69 version
    GL2 selon le main et le sub originaux.
    Args:
        main: code héxadécimal de la couleur principale de l'oeil (droit) 69 
        sub: code héxadécimal de la couleur secondaire de l'oeil (droit) 69.
        lg: langue du siteweb.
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
        raise Exception(f"{lb.get(lg).get("fix_base_iris_69")} {e}")

def fix_line_iris80(line: str, lg: str) -> str:
    """
    Fonction permettant d'éclaircir la couleur de la ligne de l'iris de l'oeil
    (droit) 80 avec des facteurs fixes.
    Args:
        line: code hexadécimal de la couleur du contour à éclaircir.
        lg: langue du siteweb.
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
        raise Exception(f"{lb.get(lg).get("fix_line_iris80")} {e}")

def fix_base_iris93(trim: str, lg: str) -> str:
    """
    Fonction permettant d'éclaircir la couleur du trim de l'iris de l'oeil
    (droit) 93 avec des facteurs fixes.
    Args:
        trim: code hexadécimal de la couleur à éclaircir.
        lg: langue du siteweb.
    Returns:
        str: code hexadécimal de la couleur éclaircie.
    """
    r_trim, g_trim, b_trim = hex_to_rgb(trim, lg)

    def adjust_component(c):
        """
        Sous-fonction permettant de modifier une partie du code RGB avec des
        facteurs fixes.
        Args:c, partie du code RGB
        """
        if c < 0x3F:
            return min(c + 0x3D, 0xFF)
        else:
            return max(c - 0x02, 0x00)

    r_base = adjust_component(r_trim)
    g_base = adjust_component(g_trim)
    b_base = adjust_component(b_trim)

    base = rgb_to_hex(r_base, g_base, b_base, lg)

    try:
        return base
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_base_iris93")}: {e}")

def fix_trim_iris123(base: str, lg: str) -> str:
    """
    Fonction permettant de foncer la couleur de la base de l'iris de l'oeil
    (droit) 123 avec des facteurs fixes.
    Args:
        base: code hexadécimal de la couleur à foncer.
        lg: langue du siteweb.
    Returns:
        str: code hexadécimal de la couleur foncée.
    """
    r_base, g_base, b_base = hex_to_rgb(base, lg)

    def adjust_component(c):
        """
        Sous-fonction permettant de déterminer le quotient de la division
        euclidienne d'une partie du code RGB par 5.
        Args:c, partie du code RGB
        """
        return max(c // 5, 0)

    r_trim = adjust_component(r_base)
    g_trim = adjust_component(g_base)
    b_trim = adjust_component(b_base)

    trim_hex = rgb_to_hex(r_trim, g_trim, b_trim, lg)

    try:
        return trim_hex
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_trim_iris123")} {e}")

def fix_shade_mouth72(main: str, lg: str) -> str:
    """
    Fonction permettant de foncer la couleur de la base de la bouche 72 avec un
    facteur fixe de 0,66.
    Args:
        main: code hexadécimal de la couleur à foncer.
        lg, langue du siteweb.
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
        raise Exception(f"{lb.get(lg).get("fix_shade_mouth72")} {e}")

def fix_shade_mouth102(main: str, lg: str) -> str:
    """
    Fonction permettant de foncer la couleur de la base de la bouche 102 avec
    des facteurs fixes.
    Args:
        main: code hexadécimal de la couleur à foncer.
        lg: langue du siteweb.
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
        raise Exception(f"{lb.get(lg).get("fix_shade_mouth102")} {e}")

def fix_trim1_jacket61(main: str, lg: str) -> str:
    """
    Fonction permettant de foncer la couleur de la base de la veste 61 avec des
    facteurs fixes.
    Args:
        main: code hexadécimal de la couleur à foncer.
        lg: langue du siteweb.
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
        raise Exception(f"{lb.get(lg).get("fix_trim1_jacket61")} {e}")

def fix_x_y_l_prop(x_gc: str, y_gc: str, lg: str) -> tuple:
    """
    Fonction permettant d'adapter les coordoonées x et y GC à celles GL2 pour
    l'accessoire gauche.
    Args:
        x: coordonnée x de l'accessoire gauche GC.
        y: coordonnée y de l'accessoire gauche GC.
        lg: langue du siteweb.
    Returns: 
        tuple: coordonnées de l'accessoire gauche GL2.
    """
    x_gc, y_gc = int(x_gc), int(y_gc)

    theta_rad = math.radians(127)

    cos_theta = math.cos(theta_rad)
    sin_theta = math.sin(theta_rad)

    x_gl2 = x_gc * cos_theta + y_gc * sin_theta
    y_gl2 = -x_gc * sin_theta + y_gc * cos_theta

    try:
        return round(x_gl2), round(y_gl2)
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_x_y_l_prop")} {e}")

def fix_x_y_r_prop(x_gc: str, y_gc: str, lg: str) -> tuple:
    """
    Fonction permettant d'adapter les coordoonées x et y GC à celles GL2 pour
    l'accessoire droit.
    Args:
        x: coordonnée x de l'accessoire droit GC.
        y: coordonnée y de l'accessoire droit GC.
        lg: langue du siteweb.
    Returns:
        tuple: coordonnées de l'accessoire droit GL2.
    """
    x_gc, y_gc = int(x_gc), int(y_gc)

    theta_rad = math.radians(258)

    cos_theta = math.cos(theta_rad)
    sin_theta = math.sin(theta_rad)

    x_gl2 = round(x_gc * cos_theta + y_gc * sin_theta)
    y_gl2 = round(-x_gc * sin_theta + y_gc * cos_theta)

    try:
        return str(x_gl2), str(y_gl2)
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_x_y_r_prop")} {e}")

def fix_color_effect(color_5: str, effect_tint_color: str, tint: str, lg: str) -> str:
    """
    Fonction permettant de faire une interpolation linéaire entre 2 couleurs.
    Args:
        color: code hexadécimal de la couleur à interpoler à 5%.
        effect_tint_color: code hexadécimal de la couleur cible.
        tint: valeur de la teinte.
        lg: langue du siteweb.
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
        raise Exception(f"{lb.get(lg).get("fix_color_effect")} {e}")

def fix_trim_skin(base: str, lg: str) -> str:
    """
    Fonction permettant de faire une interpolation linéaire entre une couleur
    et le noir.
    Args:
        base: code hexadécimal de la couleur à interpoler.
        lg: langue du siteweb.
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
        raise Exception(f"{lb.get(lg).get("fix_trim_skin")} {e}")

def create_message(data_gc: dict, lg: str) -> str:
    """
    Fonction permettant de faire un message d'alerte sur les différences notables
    lors de la converstion.
    Args:
        data_gc: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        str: message d'alerte.
    """
    absence = ""
    difference = ""
    
    if int(data_gc.get("eyes")) in [13, 23] or int(data_gc.get("r_eye")) in [13, 23]:
        absence += f"\n{lb.get(lg).get("blush")}\n{lb.get(lg).get("faceshadow")}"
    if int(data_gc.get("eyes")) in [16, 28, 29, 30, 47, 60, 95, 98, 102, 106]:
        absence += f"\n{lb.get(lg).get("l_eye")}"
    if int(data_gc.get("r_eye")) in [16, 28, 29, 30, 47, 60, 95, 98, 102, 106]:
        absence += f"\n{lb.get(lg).get("r_eye")}"
    if int(data_gc.get("pupils")) == 42:
        absence += f"\n{lb.get(lg).get("line_l_pupil")}"
    if int(data_gc.get("r_pupil")) == 42:
        absence += f"\n{lb.get(lg).get("line_r_pupil")}"
    if int(data_gc.get("mouth")) in [217, 218, 219] + list(range(222, 240)):
        absence += f"\n{lb.get(lg).get("mouth")}"
    if int(data_gc.get("rotat_front_hair")) in [16, 17]:
        absence += f"\n{lb.get(lg).get("rotat_front_hair")}"
    if int(data_gc.get("front_hair")) in [259, 260, 321]:
        absence += f"\n{lb.get(lg).get("front_hair")}"
    if int(data_gc.get("front_hair")) in [93, 154, 224, 125, 253]:
        absence += f"\n{lb.get(lg).get("acc_color")}"
    if int(data_gc.get("rear_hair")) in [70, 72, 73, 114, 117, 127, 190, 191, 208, 212, 218, 227, 228]:
        absence += f"\n{lb.get(lg).get("rear_hair")}"
    if int(data_gc.get("back_hair")) == 51:
        absence += f"\n{lb.get(lg).get("back_hair")}"
    if int(data_gc.get("ponytail")) == 67:
        absence += f"\n{lb.get(lg).get("ponytail")}"
    if (
        int(data_gc.get("highlight")) == 1 
        and int(data_gc.get("front_hair")) != 0 
        and int(data_gc.get("front_hair")) in {
            265, 267, 270, 273, 274, 276, 280, 281, 282, 283, 284, 285, 286, 289, 290, 293, 294, 295
        }
    ):
        absence += f"\n{lb.get(lg).get("hair_highlight")}"
    if (int(data_gc.get("highlight")) == 2 and int(data_gc.get("front_hair")) not in 
        [265, 267, 270, 273, 274, 276, 280, 281, 282, 283, 284, 285, 286, 289, 290, 293, 294, 295, 299, 0]):
        absence += f"\n{lb.get(lg).get("hair_highlight")}"
    if (int(data_gc.get("highlight")) != 0 and int(data_gc.get("front_hair")) != 0 
        and int(data_gc.get("front_hair")) == 299):
        absence += f"\n{lb.get(lg).get("hair_highlight")}"
    if (int(data_gc.get("highlight")) == 3 and int(data_gc.get("front_hair")) != 0 
        and int(data_gc.get("front_hair")) in [265, 267, 270, 273, 274, 276, 280, 281, 282, 283, 284, 285, 
                                               286, 289, 290, 293, 294, 295, 313, 317, 322, 328]):
        absence += f"\n{lb.get(lg).get("hair_highlight")}"
    if (int(data_gc.get("highlight")) == 4 and int(data_gc.get("front_hair")) != 0 
        and int(data_gc.get("front_hair")) 
        in [4, 9, 18, 26, 28, 32, 41, 56, 77, 78, 83, 96, 98, 108, 120, 124, 137, 146, 152, 158, 
            164, 166, 185, 186, 187, 192, 196, 205, 207, 210, 210, 222, 223, 237, 240, 241, 243, 
            245, 246, 247, 248, 249, 250, 251, 254, 265, 267, 270, 273, 274, 276, 280, 281, 282, 
            283, 284, 285, 286, 289, 290, 293, 294, 295, 300, 301, 302, 303, 304, 305, 306, 307, 
            308, 310, 311, 312, 313, 314, 315, 316, 317, 318, 319, 320, 322, 324, 325, 326, 330, 
            335, 336, 299]):
        absence += f"\n{lb.get(lg).get("hair_highlight")}"
    if (int(data_gc.get("highlight")) == 5 and int(data_gc.get("front_hair")) != 0 
        and int(data_gc.get("front_hair")) in [224, 237, 240, 265, 267, 270, 273, 274, 276, 280, 
                                               281, 282, 283, 284, 285, 286, 289, 293, 294, 295, 
                                               299, 326, 330, 334, 335, 336, 337]):
        absence += f"\n{lb.get(lg).get("hair_highlight")}"
    if int(data_gc.get("chin")) in [5, 6, 7, 8, 9]:
        absence += f"\n{lb.get(lg).get("chin")}"
    if int(data_gc.get("hat")) in [55, 56, 57, 58, 60, 61, 64, 113, 114, 119, 126, 127]:
        absence += f"\n{lb.get(lg).get("hat")}"
    if int(data_gc.get("acc_top")) in [162, 190, 193, 211, 214, 216, 217, 225, 226, 227, 228, 233]:
        absence += f"\n-{lb.get(lg).get("acc_top")}"
    if int(data_gc.get("acc_middle1")) in [162, 190, 193, 211, 214, 216, 217, 225, 226, 227, 228, 233]:
        absence += f"\n{lb.get(lg).get("acc_middle1")}"
    if int(data_gc.get("acc_middle2")) in [162, 190, 193, 211, 214, 216, 217, 225, 226, 227, 228, 233]:
        absence += f"\n{lb.get(lg).get("acc_middle2")}"
    if int(data_gc.get("acc_bottom")) in [162, 190, 193, 211, 214, 216, 217, 225, 226, 227, 228, 233]:
        absence += f"\n-{lb.get(lg).get("acc_bottom")}"
    if int(data_gc.get("glasses")) == 53:
        absence += f"\n{lb.get(lg).get("glasses")}"
    if int(data_gc.get("scarf1")) == 29:
        absence += f"\n-{lb.get(lg).get("scarf1")}"
    if int(data_gc.get("scarf2")) == 29:
        absence += f"\n{lb.get(lg).get("scarf2")}"
    if int(data_gc.get("shirt")) == 62:
        absence += f"\n{lb.get(lg).get("shirt")}"    
    if int(data_gc.get("gloves")) in [7, 8, 9, 10, 11, 13, 15]:
        absence += f"\n{lb.get(lg).get("gloves")}"
    if int(data_gc.get("r_glove")) in [7, 8, 9, 10, 11, 13, 15]:
        absence += f"\n{lb.get(lg).get("r_glove")}"
    if int(data_gc.get("r_prop")) == 288:
        absence += f"\n{lb.get(lg).get("r_prop")}"
    if int(data_gc.get("l_prop")) == 288:
        absence += f"\n{lb.get(lg).get("l_prop")}"
    if int(data_gc.get("tail")) in [72, 73, 77, 86]:
        absence += f"\n{lb.get(lg).get("tail")}"
    if int(data_gc.get("front_effect")) != 0:
        absence += f"\n{lb.get(lg).get("front_effect")}"
    if int(data_gc.get("behind_effect")) != 0:
        absence += f"\n{lb.get(lg).get("behind_effect")}"
    if int(data_gc.get("shield")) != 0:
        absence += f"\n{lb.get(lg).get("shield")}"
    if int(data_gc.get("pet_choice")) != 0:
        absence += f"\n{lb.get(lg).get("pet")}"

    if int(data_gc.get("pose")) > 30:
        difference += f"\n-{lb.get(lg).get("not_pose")}"
    if int(data_gc.get("pose")) in [24, 26]:
            difference += f"\n-{lb.get(lg).get("pose")}"
    if int(data_gc.get("blush")) == 6:
        difference += f"\n{lb.get(lg).get("blush")}"
    if int(data_gc.get("ponytail")) in [6, 35, 42, 46, 68, 83]:
        difference += f"\n{lb.get(lg).get("ponytail")}"
    if int(data_gc.get("highlight")) == 1:
        difference += f"\n{lb.get(lg).get("hair_highlight")}"
    if int(data_gc.get("highlight")) == 3 and int(data_gc.get("front_hair")) in [3, 62, 158, 176, 204, 318, 319, 326, 338]:
        difference += f"\n{lb.get(lg).get("hair_highlight")}"
    if (int(data_gc.get("highlight")) == 4 and int(data_gc.get("front_hair")) 
        in [75, 155, 157, 202, 203, 208, 221, 230, 236, 239, 242, 255, 261, 272, 331, 333, 337]):
        difference += f"\n{lb.get(lg).get("hair_highlight")}"
    if (int(data_gc.get("highlight")) == 5 and int(data_gc.get("front_hair")) 
        in [10, 24, 43, 53, 62, 93, 107, 123, 125, 129, 138, 147, 148, 162, 167, 174, 179, 180, 
            185, 197, 204, 208, 210, 229, 245, 246, 249, 262, 302, 312, 315, 318, 322, 325, 327, 331]):
        difference += f"\n{lb.get(lg).get("hair_highlight")}"
    if int(data_gc.get("preset")) != 1:
        difference += f"\n{lb.get(lg).get("presets")}"
    if int(data_gc.get("eyes")) in [9, 75, 76, 80, 84, 86, 87, 88, 126, 111]:
        difference += f"\n{lb.get(lg).get("iris")}"
    if int(data_gc.get("r_eye")) in [9, 75, 76, 80, 84, 86, 87, 88, 126, 111]:
        difference += f"\n{lb.get(lg).get("r_iris")}"
    if int(data_gc.get("eyes")) in [66, 69, 70, 97, 100, 111, 119, 124]:
        difference += f"\n{lb.get(lg).get("l_eye")}"
    if int(data_gc.get("r_eye")) in [66, 69, 70, 97, 100, 111, 119, 124]:
        difference += f"\n{lb.get(lg).get("r_eye")}"
    if (int(data_gc.get("xs_pupils")) != 1 or int(data_gc.get("ys_pupils")) != 1 or 
        (int(data_gc.get("xs_pupils")) == 1 and int(data_gc.get("xs_eyes")) != 1) or 
        (int(data_gc.get("ys_pupils")) != 1 and int(data_gc.get("ys_eyes")) == 1)):
        difference += f"\n{lb.get(lg).get("l_pupil")}"
    if (int(data_gc.get("xs_r_pupil")) != 1 or int(data_gc.get("ys_r_pupil")) != 1 or 
        (int(data_gc.get("xs_r_pupil")) == 1 and int(data_gc.get("xs_r_eye")) != 1) or 
        (int(data_gc.get("ys_r_pupil")) != 1 and int(data_gc.get("ys_r_eye")) == 1)):
        difference += f"\n{lb.get(lg).get("r_pupil")}"  
    if int(data_gc.get("mouth")) in [85, 116]:
        difference += f"\n{lb.get(lg).get("mouth")}"
    if int(data_gc.get("hat")) in [28, 54, 63, 70, 71, 72, 73, 75, 81, 84, 85, 86, 88, 91, 95, 104, 111, 112, 120]:
        difference += f"\n{lb.get(lg).get("hat")}"
    if int(data_gc.get("acc_top")) in [36, 101, 90, 97, 98, 105, 115, 200]:
        difference += f"\n{lb.get(lg).get("acc_top")}"
    if int(data_gc.get("acc_middle1")) in [36, 101, 90, 97, 98, 105, 115, 200]:
        difference += f"\n{lb.get(lg).get("acc_middle1")}"
    if int(data_gc.get("acc_middle2")) in [36, 101, 90, 97, 98, 105, 115, 200]:
        difference += f"\n{lb.get(lg).get("acc_middle2")}"
    if int(data_gc.get("acc_bottom")) in [36, 101, 90, 97, 98, 105, 115, 200]:
        difference += f"\n{lb.get(lg).get("acc_bottom")}"
    if int(data_gc.get("glasses")) == 24:
        difference += f"\n{lb.get(lg).get("glasses")}"
    if int(data_gc.get("face_acc_top")) in [36, 39, 99, 103, 127, 135, 137]:
        difference += f"\n{lb.get(lg).get("face_acc_top")}"
    if int(data_gc.get("face_acc_middle")) in [36, 39, 99, 103, 127, 135, 137]:
        difference += f"\n{lb.get(lg).get("face_acc_middle")}"
    if int(data_gc.get("face_acc_bottom")) in [36, 39, 99, 103, 127, 135, 137]:
        difference += f"\n{lb.get(lg).get("face_acc_bottom")}"
    if int(data_gc.get("scarf1")) in [3, 24, 34, 35, 58, 59]:
        difference += f"\n{lb.get(lg).get("scarf1")}"
    if int(data_gc.get("scarf2")) in [3, 24, 34, 35, 58, 59]:
        difference += f"\n{lb.get(lg).get("scarf2")}"
    if int(data_gc.get("shirt")) in [35, 55, 61]:
        difference += f"\n{lb.get(lg).get("shirt")}"
    if int(data_gc.get("sleeves")) in [32, 34, 36, 37, 54, 56, 76]:
        difference += f"\n{lb.get(lg).get("sleeves")}"
    if int(data_gc.get("r_sleeve")) in [32, 34, 36, 37, 54, 56, 76]:
        difference += f"\n{lb.get(lg).get("r_sleeve")}"
    if int(data_gc.get("gloves")) == 14:
        difference += f"\n{lb.get(lg).get("gloves")}"
    if int(data_gc.get("r_glove")) == 14:
        difference += f"\n{lb.get(lg).get("r_glove")}"
    if int(data_gc.get("pants")) in [14, 29]:
        difference += f"\n{lb.get(lg).get("pants")}"
    if int(data_gc.get("r_pants")) in [14, 29]:
        difference += f"\n{lb.get(lg).get("r_pant")}"
    if int(data_gc.get("socks")) in [78, 79, 80, 123]:
        difference += f"\n{lb.get(lg).get("socks")}"
    if int(data_gc.get("r_sock")) in [78, 79, 80, 123]:
        difference += f"\n{lb.get(lg).get("r_sock")}"
    if int(data_gc.get("shoes")) in [38, 41]:
        difference += f"\n{lb.get(lg).get("shoes")}"
    if int(data_gc.get("r_shoe")) in [38, 41]:
        difference += f"\n{lb.get(lg).get("r_shoe")}"
    if int(data_gc.get("belt_skirt1")) == 63:
        difference += f"\n{lb.get(lg).get("belt_skirt1")}"
    if int(data_gc.get("belt_skirt2")) == 63:
        difference += f"\n{lb.get(lg).get("belt/skirt2")}"
    if int(data_gc.get("r_prop")) in [121, 205]:
        difference += f"\n{lb.get(lg).get("r_prop")}"
    if int(data_gc.get("l_prop")) in [121, 205]:
        difference += f"\n{lb.get(lg).get("l_prop")}"
    if int(data_gc.get("tail")) in [66, 99, 101]:
        difference += f"\n{lb.get(lg).get("tail")}"

    message = ""
    if absence and difference:
        message = f"{lb.get(lg).get("absence")}{absence}\n{lb.get(lg).get("difference")}{difference}"
    elif absence:
        message = f"{lb.get(lg).get("absence")}{absence}"
    elif difference:
        message = f"{lb.get(lg).get("difference")}{difference}"
    else:
        message = ""

    try:
        return message
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("create_message")} {e}")
    
