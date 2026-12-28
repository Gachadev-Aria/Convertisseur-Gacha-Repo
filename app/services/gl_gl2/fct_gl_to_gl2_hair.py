### ----------------------------------------------------------------------- ###
                        ### Importations de modules ###
### ----------------------------------------------------------------------- ###

    # Importations de fonctions
from app.services.gl_gl2.fct_fix import fix_xs_ys, fix_x_y, fix_x_y_hair_tip
from app.services.gl_gl2.fct_fix import fix_rotation, fix_colors, fix_crane
from app.services import erreur_fct

    # Importation d'un module externe
from random import choice

### ----------------------------------------------------------------------- ###
                ### Fonctions de convertion des cheveux ###
### ----------------------------------------------------------------------- ###

def fix_rear_hair(formulaire: dict, data_gl: dict, lg: str) -> tuple:
    """
    Trancrit les cheveux du milieu GL dans GL2.
    Args:
        formulaire: réponses aux questions du site web.
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur des cheveux du milieu GL2 et ses caractéristiques.
    """
    x, y, rotation = '0', '0', '0'
    xs, ys = '20', '20'
    opacity = '1'
    xskew, yskew = '0', '0'
    if formulaire.get("hair") == "oui":
        base, trim, line = fix_colors(data_gl.get("haircolor"), lg, data_gl.get("haircoloralt"))
    else:
        base, trim, line = fix_colors(data_gl.get("haircolor"), lg)
    shade = '202020'
    a = data_gl.get("prear")

    if int(a) < 29:
        z = int(a)
    elif 29 <= int(a) <= 68 or 158 <= int(a) <= 182:
        b = {
            frozenset([29, 37, 45, 53, 61]): 21,
            frozenset([30, 38, 46, 54, 62]): 22,
            frozenset([31, 39, 47, 55, 63]): 25,
            frozenset([32, 40, 48, 56, 64]): 27,
            frozenset([33, 41, 49, 57, 65]): 5,
            frozenset([34, 42, 59, 58, 66]): 23,
            frozenset([35, 43, 51, 59, 67]): 19,
            frozenset([36, 44, 52, 60, 68]): 28,
            frozenset([231, 236, 241, 246, 251]): 93,
            frozenset([232, 237, 242, 247, 252]): 82,
            frozenset([233, 238, 243, 248, 253]): 83,
            frozenset([234, 239, 244, 249, 254]): 86,
            frozenset([235, 240, 245, 250, 255]): 106,
        } # frozenset --> coupes de cheveux qui n'existent pas

        for key in b:
            if int(a) in key:
                z = b[key]
                break

    elif int(a) in [70, 72, 73, 114, 117, 127, 263, 264]:
        z = 0
    elif int(a) == 69:
        z = 29
    elif int(a) == 71:
        z = 30
    elif 74 <= int(a) <= 114:
        z = int(a) - 43
    elif int(a) in [115, 116]:
        z = int(a) - 44
    elif 118 <= int(a) <= 126:
        z = int(a) - 45
    elif 201 <= int(a) <= 230 and int(a) != 208:
        z = int(a) - 119
    elif int(a) == 208:
        z = 86
    elif int(a) == 256:
        z = 105
    elif 257 <= int(a) <= 262:
        z = int(a) - 144
    if int(a) == 60:
        line = "020202"
        

    try:
        return str(z), x, y, rotation, xs, ys, opacity, xskew, yskew, base, trim, shade, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_rear_hair, e))

def fix_front_hair(formulaire: dict, data_gl: dict, lg: str) -> tuple:
    """
    Adapte les cheveux de devant GL dans GL2.
    Args:
        formulaire: réponses aux questions du site web.
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur des cheveux de devant GL2 avec caractéristiques.
    """
    z = 0
    xs, ys = '20', '20'
    x, y, rotation = '0', '1', '0'
    xskew, yskew = '0', '0'
    opacity = '2'
    if formulaire.get("hair") == "oui":
        base, trim, line = fix_colors(data_gl.get("haircolor"), lg, data_gl.get("haircoloralt"))
    else:
        base, trim, line = fix_colors(data_gl.get("haircolor"), lg)
    shade = '202020'
    a = data_gl.get("pfron")

    if 1 <= a <= 25:
        z = a + 1
    elif a == 26:
        z = 1
    elif 27 <= a <= 155:
        z = a
    elif 201 <= a <= 303 or 306 <= int(a):
        z = a - 45
    elif 304 <= a <= 305:
        z = 0

    try:
        return str(z), x, y, rotation, xs, ys, opacity, xskew, yskew, base, trim, shade, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_front_hair, e))

def fix_side_hair(formulaire: dict, data_gl: dict, lg: str) -> tuple:
    """
    Donne des valeurs par défault pour les mèches de côté dans GL2.
    Args:
        formulaire: réponses aux questions du site web.
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur des cheveux de côté GL2 avec caractéristiques.
    """
    z = '0'
    x, y, rotation = '0', '0', '0'
    xs, ys, opacity, xskew, yskew = '20', '20', '2', '0', '0'
    if formulaire.get("hair") == "oui":
        base, trim, line = fix_colors(data_gl.get("haircolor"), lg, data_gl.get("haircoloralt"))
    else:
        base, trim, line = fix_colors(data_gl.get("haircolor"), lg)
    shade = '202020'

    try:
        return str(z), x, y, rotation, xs, ys, opacity, xskew, yskew, base, trim, shade, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_side_hair, e))

def fix_hair_tip(formulaire: dict, data_gl: dict, lg: str) -> tuple:
    """
    Adapte la mèche de cheveux exagérée GL dans GL2.
    Args:
        formulaire: réponses aux questions du site web.
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur de la mèche de cheveux exagérée GL2 avec caractéristiques.
    """
    z = a = int(data_gl.get("pahog"))
    x, y , rotat = "12", "0", "0"
    xs, ys = str(int(fix_xs_ys('6', lg)) - 4), str(int(fix_xs_ys('6', lg)) - 4)
    opacity = '2'
    xskew, yskew = '0', '0'
    shade = '202020'
    if formulaire.get("hair") == "oui" and a in [6, 16, 17, 18, 19, 20, 23, 24, 32, 34, 40]:
        base, trim, line = fix_colors(data_gl.get("haircolor"), lg, data_gl.get("haircoloralt"))
    else:
        base, trim, line = fix_colors(data_gl.get("haircolor"), lg)

    if a == 16: 
        x = "14"
    elif a == 17:
        x = "24"
    elif a == 18:
        x, y = "24", "4"
    elif a == 19:
        x = "18"
    elif 19 < a < 28 and a != 23:
        x = "6"
    elif a == 28:
        x, y = "26", "4"    
    elif a == 37:
        x, y = "16", "-2"
    elif a == 44:
        x, y = "8", "-8"
    elif a == 45:
        x = "10"
    elif a == 46:
        y = "-8"
    elif a == 47:
        x, y = "-40", "-2"
    
    x = str(int(fix_x_y_hair_tip(x, 'x', lg)) + int(x))

    try:
        return str(z), x, y, rotat, xs, ys, opacity, xskew, yskew, base, trim, shade, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_hair_tip, e))

def fix_back_hair(formulaire: dict, data_gl: dict, lg: str) -> tuple:
    """
    Adapte les cheveux de derrière GC dans GL2.
    Args:
        formulaire: réponses aux questions du site web.
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur des cheveux de derrière GL2 avec caractéristiques.
    """
    a = data_gl.get("pback")

    if a in [0, 51]:
        z = 0
    elif 1 <= int(a) < 47:
        z = int(a) + 1
    elif int(a) == 47:
        z = 1
    elif 48 <= int(a) <= 50:
        z = a
    elif 52 <= int(a):
        z = int(a) - 1

    x, y , rotat = "0", "-4", "0"
    xs, ys = fix_xs_ys('1', lg), fix_xs_ys('1', lg)
    opacity = '2'
    xskew, yskew = '0', '0'
    if formulaire.get("hair") == "oui":
        base, trim, line = fix_colors(data_gl.get("haircolor"), lg, data_gl.get("haircoloralt"))
    else:
        base, trim, line = fix_colors(data_gl.get("haircolor"), lg)
    shade = '202020'
    if int(a) == 52:
        base = "FFFFF"

    try:
        return str(z), x, y, rotat, xs, ys, opacity, xskew, yskew, base, trim, shade, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_back_hair, e))

def fix_ponytail(formulaire: dict, data_gl: dict, lg: str) -> tuple:
    """
    Adapte la queue de cheval GC dans GL2.
    Args:
        formulaire: réponses aux questions du site web.
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur de la queue de cheval GL2 avec caractéristiques.
    """
    z = 0
    x, y, rotation = int(fix_x_y('0', 'x', lg)), '0', '0'
    xs, ys = fix_xs_ys('1', lg), fix_xs_ys('1', lg)
    opacity = '2'
    xskew, yskew = '0', '0'
    if formulaire.get("hair") == "oui":
        base, trim, line = fix_colors(data_gl.get("haircolor"), lg, data_gl.get("haircoloralt"))
    else:
        base, trim, line = fix_colors(data_gl.get("haircolor"), lg)
    shade = '202020'
    a = data_gl.get("ppony")

    if int(a) == 1:
        z = 7
        x, y = 24, -6
    elif 1 < int(a) < 68:
        z = int(a)
    elif int(a) == 69:
        z = 68
    elif int(a) in [0, 3, 7, 40, 67, 68]:
        z = 0

    elif int(a) in [21, 23, 27, 29]:
        ys = "19"

    if int(a) == 2:
        x, y = 10, -3
    elif int(a) == 4:
        x, y = 20, -7
    elif int(a) == 5:
        y = 30
    elif int(a) == 6:
        x, y = 12, -6
    elif int(a) == 9:
        x, y = 34, -7
        rotation = '15'
    elif int(a) == 10 or int(a) == 11:
        x, y = 17, -2
    elif int(a) == 12:
        x, y = 21, -12
    elif int(a) == 13:
        x, y = 2, -2
    elif int(a) == 14:
        x, y = 20, -4
    elif int(a) == 15:
        x, y = 10, 5
    elif int(a) == 16:
        x = 17
    elif int(a) == 17:
        x, y = -13, 7
    elif int(a) == 18:
        x, y = 15, -14
    elif int(a) == 19:
        x, y = 23, -6
    elif int(a) == 20:
        x, y = -17, 10
    elif int(a) == 21:
        x, y = -3, -3
    elif int(a) == 22:
        x, y = 14, -10
    elif int(a) == 23:
        x, y = 12, -5
    elif int(a) == 24:
        x, y = 18, -14
    elif int(a) == 25:
        x, y = 9, -7
    elif int(a) == 26:
        x, y = 12, -12
    elif int(a) == 27:
        x, y = 9, -4
    elif int(a) == 28:
        x, y = 24, -12
    elif int(a) == 29:
        x, y = 13, -9
    elif int(a) == 30:
        x = 22
    elif int(a) == 31:
        x = 18
    elif int(a) == 32:
        x, y = 7, -8
    elif int(a) == 33:
        x = 12
    elif int(a) == 34:
        x, y = 5, 2
    elif int(a) == 35:
        x, y = 7, -7
    elif int(a) == 36:
        y = 3
    elif int(a) == 37:
        x, y = 10, -5
    elif int(a) == 38:
        x, y = 29, -13
    elif int(a) == 39:
        x, y = 48, -18
    elif int(a) == 41:
        x = 7
    elif int(a) == 42:
        x, y = 10, -8
    elif int(a) == 43:
        x, y = 10, 8
    elif int(a) == 44:
        x, y = 11, 2
    elif int(a) == 45:
        x = -3
    elif int(a) in [46, 62]:
        x, y = 3, 2
    elif int(a) == 47:
        x, y = 5, -2
    elif int(a) == 48:
        x, y = 6, -3
    elif int(a) == 49:
        x, y = 29, -20
    elif int(a) == 50:
        x, y = 17, -4
    elif int(a) == 51:
        x, y = 12, -8
    elif int(a) in [52, 58]:
        x = 10
    elif int(a) == 53:
        x, y = 1, -5
    elif int(a) == 54:
        x, y = 20, -2
    elif int(a) == 55:
        x, y = 3, 5
    elif int(a) == 56:
        x, y = -2, 5
    elif int(a) == 57:
        x, y = 2, -1
    elif int(a) == 59:
        x, y = -8, 10
    elif int(a) == 60:
        x, y = 4, -6
    elif int(a) == 61:
        x, y = 8, -2
    elif int(a) == 63:
        x, y = -6, -9
    elif int(a) == 64:
        x, y = -16, 21
    elif int(a) == 65:
        x, y = 9, 14
    elif int(a) == 66:
        x, y = -2, 14
    elif int(a) == 69:
        x, y = 13, -3
    
    try:
        return str(z), str(x), str(y), rotation, xs, ys, opacity, xskew, yskew, base, trim, shade, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_ponytail, e))

def fix_r_ponytail(formulaire: dict, data_gl: dict, lg: str) -> tuple:
    """
    Adapte la queue de cheval GC dans GL2.
    Args:
        formulaire: réponses aux questions du site web.
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns: 
        tuple: valeur de la queue de cheval droite GL2 avec caractéristiques.
    """
    z = 0
    x, y , rotat = "0", "0", "0"
    xs, ys = '-14', '20'
    opacity = '2'
    xskew, yskew = '0', '0'
    if formulaire.get("hair") == "oui":
        base, trim, line = fix_colors(data_gl.get("haircolor"), lg, data_gl.get("haircoloralt"))
    else:
        base, trim, line = fix_colors(data_gl.get("haircolor"), lg)
    shade = '202020'
    a = data_gl.get("ppony")

    c = [0, 1, 2, 4, 6, 9, 10, 11, 14, 16, 18, 19, 22, 23, 24, 25, 26, 
            28, 29, 30, 31, 33, 39, 63, 64, 65, 67, 68, 69
        ]
    if int(a) in c or 46 <= int(a) <= 55 or int(a) == 69:
        z = 0
    elif 12 < int(a) < 67 and int(a) not in c:
        z = int(a)

    if int(a) in [12, 34, 35, 40, 44, 58, 60, 66]:
        ys = "-18"

    if int(a) == 3:
        z = int(a)
        x, y = 25, 25
        xs = '-20'
    elif int(a) == 5:
        z = int(a)
        x, y = 10, 30
        xs = '-16'
    elif int(a) == 7:
        z = 1
        x, y = 25, 15
        xs = '-20'
    elif int(a) == 8:
        x, y = 5, 1
    elif int(a) == 12:
        x, y = -1, -12
    elif int(a) == 13:
        x, y = 5, -2
    elif int(a) == 15:
        x, y = 8, 5
        xs = "-15"
    elif int(a) == 17:
        x, y = 23, 7
        xs = "-19"
    elif int(a) == 20:
        x, y = 18, 10
        xs = '-19'
    elif int(a) == 21:
        x, y = 7, -3
        xs, ys = "-19", "19"
    elif int(a) == 27:
        x, y = -7, -4
        xs, ys = "-16", "19"
    elif int(a) == 32:
        x, y = 2, -9
        xs = "-16"
    elif int(a) == 34:
        x, y = 8, 5
    elif int(a) == 35:
        x, y = -7, -4
    elif int(a) == 36:
        x, y = 11, 3
        xs = "-15"
    elif int(a) == 37:
        x, y = -2, -5
    elif int(a) == 38:
        x, y = -2, -13
    elif int(a) == 40:
        x = 7, -1
    elif int(a) == 42:
        x, y = -3, -9
        xs, ys = "-17", "16"
    elif int(a) == 43:
        x, y = 5, 7
        xs = "-17"
    elif int(a) == 44:
        x, y = -2, 2
    elif int(a) == 45:
        x = 11
        xs = "-17"
    elif int(a) == 56:
        x, y = -1, 5
    elif int(a) == 58:
        x, y = 8, 9
        xs = "-15"
    elif int(a) == 59:
        x = x + 5
        y = y + 10
    elif int(a) == 60:
        x, y = -4, -6
    elif int(a) == 61:
        x, y = -6, -2
        xs = "-16"
    elif int(a) == 62:
        x, y = -8, 2
        xs = "-16"
    elif int(a) == 66:
        x, y = 7, 14
    
    try:
        return str(z), str(x), str(y), rotat, xs, ys, opacity, xskew, yskew, base, trim, shade, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_r_ponytail, e))

def fix_rear_highlight(data_gl: dict, lg: str) -> tuple:
    """
    Définit le surlignage, la lumière des cheveux par défaut dans GL2.
    Args:
        data_gl: dictionnaire des données du personnages.
        lg: langue du site web.
    Returns: 
        tuple: valeur du surlignage GL2 avec caractéristiques.
    """
    z = 0
    x, y, rotation = '0', '0', '0'
    xs, ys = '20', '20'
    xskew, yskew = '0', '0'
    base, trim, line = fix_colors(data_gl.get('phaira'), lg)

    try:
        return str(z), x, y, rotation, xs, ys, xskew, yskew, base
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_rear_highlight, e))

def fix_front_highlight(data_gl: dict, lg: str) -> tuple:
    """
    Adapte le surlignage, la lumière des cheveux GC dans GL2.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur du surlignage GL2 avec caractéristiques.
    """
    x, y, rotat = '0', '0', '0'
    xskew, yskew = '0', '0'
    xs, ys = '20', '20'
    base, trim, line = fix_colors(data_gl.get('phaira'), lg)

    b = int(data_gl.get('pfron'))
    if b > 155:
        b = b - 45

    z = 0

    if b in [299, 0] or data_gl.get("phaira") == 121:
        try:
            return str(z), str(x), str(y), rotat, xs, ys, xskew, yskew, base
        except Exception as e:
            raise Exception(erreur_fct(lg, fix_front_highlight, e))
    else:    
        m = {
            **{val: 26 for val in [1, 8, 10, 11, 14, 22, 25, 27, 34, 35, 36, 38,
                42, 45, 58, 64, 67, 70, 74, 80, 86, 87, 90, 91, 97, 102, 103,
                106, 110, 115, 116, 117, 129, 130, 131, 138, 142, 150, 153, 154,
                161, 162, 163, 167, 168, 169, 173, 174, 177, 178, 179, 182, 183,
                191, 202, 212, 217, 218, 225, 262, 269, 309]},
            **{val: 32 for val in [2, 3, 7, 13, 15, 17, 19, 23, 24, 39, 44, 55,
                82, 94, 99, 100, 113, 144, 189, 198, 201, 214]},
            **{val: 51 for val in [5, 6, 16, 21, 30, 31, 33, 43, 46, 47, 48, 49,
                52, 53, 54, 57, 60, 61, 63, 65, 68, 69, 72, 73, 76, 79, 81, 92,
                95, 101, 111, 112, 117, 119, 122, 126, 127, 128, 135, 136, 139,
                140, 147, 159, 160, 165, 170, 180, 181, 190, 200, 204, 209, 215,
                219, 221, 228, 229, 231, 233, 234, 235, 236, 238, 256, 257, 258,
                263, 268, 271, 277, 278, 291, 296, 297, 298]},
            **{val: 38 for val in [12, 29, 40, 230]},
            **{val: 21 for val in [20, 75, 216]},
            **{val: 24 for val in [50, 51, 184, 213, 232, 255, 279]},
            **{val: 3 for val in [59, 85, 141, 151, 333]},
            **{val: 34 for val in [62, 275, 323]},
            **{val: 18 for val in [66, 71, 84, 105, 109, 172, 199, 227]},
            **{val: 29 for val in [88, 89, 155, 203, 239, 242, 261, 327]},
            **{val: 2 for val in [132, 133, 134, 143, 145, 220, 264]},
            **{val: 10 for val in[148, 175]}, **{val: 4 for val in [37]},
            **{val: 68 for val in [149]}, **{val: 23 for val in [156]},
            **{val: 39 for val in [193]}, **{val: 70 for val in [198]},
            **{val: 14 for val in [226]}, **{val: 57 for val in [272]},
            **{val: 18 for val in [266]}
        }

        z = m.get(b, 0)   

        if b == 1:
            x, y = int(x) + 14, int(y) + 7
            xs, ys = '4', '12'
        elif b == 2:
            x, y, rotation = int(x) + 29,  int(y) + 11, int(rotation) + 350
            xs, ys = '3', '-9'
        elif b == 3:
            x, y, rotation = int(x) - 57, int(y) + 28, int(rotation) + 40
            xs = '5'
        elif b == 5:
            x, y, rotation = int(x) + 24, int(y) + 32, int(rotation) + 92
            xs, ys = '17', '12'
        elif b == 6:
            x, y, rotation = int(x) - 20, int(y) + 64, int(rotation) + 85
            xs, ys = '25', '-14'
        elif b == 7:
            x, y, rotation = int(x) + 73, int(y) - 3, int(rotation) + 16
        elif b == 8:
            x, y = int(x) + 13, int(y) + 11
            xs, ys = '5', '13'
        elif b == 10:
            x, rotation = int(x) + 27, int(rotation) + 334
            xs, ys = '5', '12'
        elif b == 11:
            x, y, rotation = int(x) + 6, int(y) + 3, int(rotation) + 25
            xs, ys = '4', '10'
        elif b == 12:
            x, y= int(x) - 21, int(y) + 60
            xs = '27'
        elif b == 13:
            x, y, rotation = int(x) - 7, int(y) + 14, int(rotation) + 191
            xs, ys = '3', '10'
        elif b == 14:
            x, y = int(x) - 4, int(y) + 45
            xs, ys = '5',  '19'
        elif b == 15:
            x, y, rotation = int(x) + 38, int(y) + 38, int(rotation) + 170
            xs, ys = '-3',  '13'
        elif b == 16:
            x, y, rotation = int(x) - 2, int(y) - 10, int(rotation) + 40
            xs, ys = '-17', '14'
        elif b == 17:
            x, y, rotation = int(x) + 28, int(y) + 19, int(rotation) + 145
            xs, ys = '-3', '-14'
        elif b == 19:
            x, y, rotation = int(x) + 40, int(y) + 28,  int(rotation) + 158
            xs, ys = '-2', '12'
        elif b == 20:
            x, y = int(x) + 11, int(y) + 51
            xs, ys = '12', '26'
        elif b == 21:
            x, y, rotation = int(x) - 47, int(y) + 52, int(rotation) + 112
            xs, ys = '29', '23'
        elif b == 22:
            x, y, rotation = int(x) + 20, int(y) + 25, int(rotation) + 355
            xs, ys = '4', '13'
        elif b == 23:
            x, y, rotation = int(x) + 54, int(y) + 19, int(rotation) + 344
            xs, ys = '2', '-8'
        elif b == 24:
            x, y, rotation = int(x) + 40, int(y) + 27, int(rotation) + 338
            xs, ys = '3', '-13'
        elif b == 25:
            x, y, rotation = int(x) + 62, int(y) + 46, int(rotation) + 42
            xs, ys = '5', '21'
        elif b == 27:
            x, y, rotation = int(x) + 57, int(y) + 26, int(rotation) + 334
            xs, ys = '6', '16'
        elif b == 29:
            x, y = int(x) + 32, int(y) + 48
        elif b == 30:
            x, y, rotation = int(x) - 39, int(y) + 64, int(rotation) + 86
            xs, ys = '24', '25'
        elif b == 31:
            x, rotation = int(x) + 16, int(rotation) + 294
            xs, ys = '17', '13'
        elif b == 33:
            x, y, rotation = int(x) + 17, int(y) + 77, int(rotation) + 111
            xs, ys = '30', '-24'
        elif b == 34:
            x, y, rotation = int(x) + 44, int(y) + 17, int(rotation) + 353
            xs, ys = '4', '11'
        elif b == 35:
            x, y, rotation = int(x) + 8, int(y) + 60, int(rotation) + 353
            xs, ys = '4', '3'
        elif b == 36:
            x, y, rotation = int(x) + 36, int(y) + 13, int(rotation) + 334
            xs, ys = '6', '11'
        elif b == 37:
            x, y, rotation = int(x) + 23, int(y) - 29, int(rotation) + 254
            xs, ys = '22', '11'
        elif b == 38:
            x, y, rotation = int(x) + 2, int(y) + 14, int(rotation) + 7
            xs, ys = '5', '14'
        elif b == 39:
            x, y, rotation = int(x) + 35, int(y) + 9, int(rotation) + 166
            xs, ys = '-3', '9'
        elif b == 40:
            x, y = int(x) + 6, int(y) + 39
        elif b == 42:
            x, y, rotation = int(x) + 20, int(y) + 11, int(rotation) + 357
            xs, ys = '6', '13'
        elif b == 43:
            x, y, rotation = int(x) + 53, int(y) + 34, int(rotation) + 287
            xs, ys = '-16', '21'
        elif b == 44:
            x, y, rotation = int(x) + 66, int(y) + 15, int(rotation) + 13
            xs, ys = '7', '17'
        elif b == 45:
            x, y, rotation = int(x) + 37, int(y) + 2, int(rotation) + 313
            xs, ys = '7', '12'
        elif b == 46:
            x, y, rotation = int(x) + 23, int(y) + 29, int(rotation) + 298
            xs, ys = '-14', '26'
        elif b == 47:
            x, y, rotation = int(x) + 16, int(y) + 35, int(rotation) + 295
            xs, ys = '-18', '24'
        elif b == 48:
            x, y, rotation = int(x) - 50, int(y) + 9, int(rotation) + 50
            xs, ys = '5', '18'
        elif b == 49:
            x, y, rotation = int(x) + 16, int(y) + 11, int(rotation) + 349
            xs, ys = '5', '13'
        elif b == 50:
            x, y, rotation = int(x) - 45, int(y) + 8, int(rotation) + 21
            xs, ys = '31', '26'
        elif b == 51:
            x, y, rotation = int(x) + 11, int(y) + 14, int(rotation) + 13
            xs, ys = '9', '13'
        elif b == 52:
            x, y, rotation = int(x) + 19, int(y) + 2, int(rotation) + 269
            ys = '21'
        elif b == 53:
            x, y, rotation = int(x) - 10, int(y) + 43, int(rotation) + 82
            ys = '23'
        elif b == 54:
            x, y, rotation = int(x) + 25, int(y) - 12, int(rotation) + 256
            xs, ys = '14', '14'
        elif b == 55:
            x, y, rotation = int(x) + 22, int(y) + 21, int(rotation) + 166
            xs, ys = '-5', '10'
        elif b == 57:
            x, y, rotation = int(x) + 21, int(y) + 10, int(rotation) + 266
            xs, ys = '16', '19'
        elif b == 58:
            x, y, rotation = int(x) + 38, int(y) - 5, int(rotation) + 351
            xs, ys = '5', '8'
        elif b == 59:
            x, y, rotation = int(x) + 19, int(x) - 39, int(rotation) + 262
            xs, ys = '22', '35'
        elif b == 60:
            x, y, rotation = int(x) + 50, int(y) + 11, int(rotation) + 271
            xs, ys = '18', '18'
        elif b == 61:
            x, y, rotation = int(x) + 82, int(y) + 72, int(rotation) + 96
            xs, ys = '21', '-24'
        elif b == 62:
            x, y, rotation = int(x) + 60, int(y) - 44, int(rotation) + 91
            xs, ys = '16', '17'
        elif b == 63:
            x, y, rotation = int(x) + 40, int(y) - 12, int(rotation) + 254
            xs, ys ='14', '15'
        elif b == 64:
            x, y, rotation = int(x) + 39, int(y) + 4, int(rotation) + 341
            xs, ys = '6', '12'
        elif b == 65:
            x, y, rotation = int(x) + 24, int(y) + 9, int(rotation) + 299
            xs, ys = '-10', '26'
        elif b == 66:
            x, y, rotation = int(x) + 1, int(y) + 30, int(rotation) + 80
            xs, ys = '22', '26'
        elif b == 67:
            x, y, rotation = int(x) + 57, int(y) + 34, int(rotation) + 353
            xs, ys = '7', '17'
        elif b == 68:
            x, y, rotation = int(x) + 50, int(y) - 2 , int(rotation) + 250
            xs, ys = '18', '24'
        elif b == 69:
            x, y, rotation = int(x) + 30, int(y) - 1, int(rotation) + 237
            xs = '21'
        elif b == 70:
            x, y, rotation = int(x) + 15, int(y) - 10, int(rotation) + 335
            xs, ys = '7', '6'
        elif b == 71:
            x, y, rotation = int(x) + 10, int(y) + 7, int(rotation) + 101
            xs, ys = '15', '12'
        elif b == 72:
            x, y, rotation = int(x) + 20, int(y) + 19, int(rotation) + 286
            xs, ys = '-13', '17'
        elif b == 73:
            x, y, rotation = int(x) + 17, int(y) + 31, int(rotation) + 279
            xs, ys = '-15', '17'
        elif b == 74:
            x, y, rotation = int(x) + 16, int(y) + 20, int(rotation) + 338
            xs, ys = '6', '15'
        elif b == 75:
            x, y, rotation = int(x) - 29, int(y) + 41, int(rotation) + 20
            xs, ys = '30', '29'
        elif b == 76:
            x, y, rotation = int(x) + 26, int(y) + 7, int(rotation) + 356
            xs, ys = '26', '12'
        elif b == 79:
            x, y, rotation = int(x) - 28, int(y) + 44, int(rotation) + 67
            xs, ys = '18', '24'
        elif b == 80:
            x, y, rotation = int(x) + 26, int(y) + 7, int(rotation) + 348
            xs, ys = '5', '12'
        elif b == 81:
            x, y, rotation = int(x) + 15, int(y) - 4, int(rotation) + 270
            xs, ys = '17', '30'
        elif b == 82:
            x, y, rotation = int(x) + 48, int(y) + 11, int(rotation) + 341
            xs, ys = '4', '9'
        elif b == 84:
            x, y, rotation = int(x) - 10, int(y) + 6, int(rotation) + 113
            xs, ys = '16', '16'
        elif b == 85:
            x, y, rotation = int(x) + 2, int(y) + 100, int(rotation) + 314
            xs, ys = '37', '38'
        elif b == 86:
            x, y, rotation = int(x) + 18, int(y) + 9, int(rotation) + 355
            xs, ys = '6', '13'
        elif b == 87:
            x, y, rotation = int(x) + 54, int(y) + 8, int(rotation) + 317
            xs, ys = '6', '14'
        elif b == 88:
            y =  int(y) + 19
        elif b == 89:
            x, y = int(x) + 12, int(y) + 50
        elif b == 90:
            x, y, rotation = int(x) - 36, int(y) + 5, int(rotation) + 57
            xs, ys = '5', '12'
        elif b == 91:
            x, y, rotation = int(x) - 22, int(y) + 11, int(rotation) + 5
            xs, ys = '4', '12'
        elif b == 92:
            x, rotation = int(x) + 24, int(rotation) + 269
            xs, ys = '14', '14'
        elif b == 94:
            x, y, rotation = int(x) + 23, int(y) + 18, int(rotation) + 301
            xs, ys = '12', '-12'
        elif b == 95:
            x, y, rotation = int(x) - 5, int(y) - 20, int(rotation) + 163
            xs, ys = '-17', '25'
        elif b == 97:
            x, y, rotation = int(x) + 13, int(y) + 12, int(rotation) + 16
            xs, ys = '4', '12'
        elif b == 99:
            x, rotation = int(x) + 78, int(rotation) + 12
        elif b == 100:
            x, y, rotation = int(x) + 40, int(y) + 23, int(rotation) + 133
            xs, ys = '-4', '14'
        elif b == 101:
            x, y, rotation = int(x) + 60, int(y) + 38, int(rotation) + 229
            xs, ys = '-27', '26'
        elif b == 102:
            x, y, rotation = int(x) + 34, int(y) + 3, int(rotation) + 128
            xs, ys = '4', '12'
        elif b == 103:
            x, y, rotation = int(x) + 52, int(y) + 24, int(rotation) + 354
            xs, ys = '4', '11'
        elif b == 105:
            x, y, rotation = int(x) + 12, int(y) + 43, int(rotation) + 327
            xs, ys = '26', '16'
        elif b == 106:
            x, y, rotation = int(x) - 23, int(y) + 60, int(rotation) + 24
            xs, ys = '7', '31'
        elif b == 107:
            x, y = int(x) - 6, int(y) + 59
            ys = '23'
        elif b == 109:
            x, y = int(x) + 13, int(y) + 36
            xs, ys = '17', '12'
        elif b == 110:
            x, y, rotation = int(x) + 58, int(y) + 20, int(rotation) + 351
            xs, ys = '4', '14'
        elif b == 111:
            x, y, rotation = int(x) - 33, int(y) + 52, int(rotation) + 120
            xs, ys = '32', '19'
        elif b == 112:
            x, y, rotation = int(x) + 25, int(y) - 1, int(rotation) + 286
            xs, ys = '23', '23'
        elif b == 113:
            x, y, rotation = int(x) + 74, int(y) - 6, int(rotation) + 16
            xs, ys = '12', '10'
        elif b == 115:
            x, y, rotation = int(x) + 62, int(y) + 27, int(rotation) + 2
            xs, ys = '5', '13'
        elif b == 116:
            x, y = int(x) - 48, int(y) + 63
            xs, ys = '5', '25'
        elif b == 117:
            x, y, rotation = int(x) + 33, int(y) + 8, int(rotation) + 307
            xs, ys = '-10', '12'
        elif b == 118:
            x, y, rotation = int(x) - 42, int(y) + 14, int(rotation) + 45
            xs, ys = '4', '14'
        elif b == 119:
            x, y, rotation = int(x) + 57, int(y) + 50, int(rotation) + 278
            xs, ys = '-20', '19'
        elif b == 121:
            x, y, rotation = int(x) + 9, int(y) + 55
            xs = '26'
        elif b == 122:
            x, y, rotation = int(x) + 43, int(y) + 74, int(rotation) + 268
            xs, ys = '-31', '22'
        elif b == 123:
            y = int(y) + 11
        elif b == 126:
            x, y, rotation = int(x) + 54, int(y) + 41, int(rotation) + 265
            xs, ys = '-17', '17'
        elif b == 127:
            x, y, rotation = int(x) + 50, int(y) + 26, int(rotation) + 265
            xs, ys = '-14', '13'
        elif b == 128:
            x, y, rotation = int(x) + 47, int(y) + 13, int(rotation) + 227
            xs, ys = '-9', '14'
        elif b == 129:
            x, y, rotation = int(x) + 28, int(y) + 8, int(rotation) + 343
            xs, ys = '7', '9'
        elif b == 130:
            x, y, rotation = int(x) - 6, int(y) + 22, int(rotation) + 9
            xs, ys = '4', '14'
        elif b == 131:
            x, y, rotation = int(x) - 3, int(y) + 14, int(rotation) + 11
            xs, ys = '4', '14'
        elif b == 132:
            x, y = int(x) + 6, int(y) - 11
            xs, ys = '-20', '-20'
        elif b == 133:
            x, y = int(x) + 6, int(y) - 2
            xs, ys = '-20', '-20'
        elif b == 134:
            y, rotation = int(y) - 2, int(rotation) + 6
            xs, ys = '12', '12'
        elif b == 135:
            x, y, rotation = int(x) + 56, int(y) - 10, int(rotation) + 248
            xs, ys = '11', '16'
        elif b == 136:
            x, y, rotation = int(x) + 5, int(y) - 5, int(rotation) + 267
            xs, ys = '15', '18'
        elif b == 138:
            x, y, rotation = int(x) + 44, int(y) + 13, int(rotation) + 348
            xs, ys = '3', '11'
        elif b == 139:
            x, y, rotation = int(x) + 62, int(y) + 53, int(rotation) + 273
            xs, ys = '-20', '28'
        elif b == 140:
            x, y, rotation = int(x) + 55, int(y) + 32, int(rotation) + 282
            xs, ys = '-13', '18'
        elif b == 141:
            x, y = int(x) + 4, int(y) - 4
            xs = '18'
        elif b == 142:
            x, y, rotation = int(x) + 44, int(y) + 8, int(rotation) + 351
            xs, ys = '4', '9'
        elif b == 143:
            x = int(x) + 9
        elif b == 144:
            x, y, rotation = int(x) + 47, int(y) + 15, int(rotation) + 355
            xs, ys = '2', '-7'
        elif b == 145:
            x, y = int(x) + 7, int(y) + 7
        elif b == 147:
            x, y, rotation = int(x) + 63, int(y) + 44, int(rotation) + 259
            xs, ys = '-18', '15'
        elif b == 148:
            x, y, rotation = int(x) + 7, int(y) - 6, int(rotation) + 350
        elif b == 149:
            x, y = int(x) + 11, int(y) + 6
        elif b == 150:
            x, y, rotation = int(x) + 20, int(y) + 12, int(rotation) + 180
            xs, ys = '4', '11'
        elif b == 151:
            x, y, rotation = int(x) - 25, int(y) - 22, int(rotation) + 12
            xs, ys = '25', '13'
        elif b == 153:
            x, y, rotation = int(x) + 48, int(y) - 8, int(rotation) + 325
            xs, ys = '5', '7'
        elif b == 154:
            x, y, rotation = int(x) + 46, int(y) + 12, int(rotation) + 329
            xs, ys = '8', '16'
        elif b == 155:
            x = int(x) - 6
        elif b == 157:
            x, y, rotation = int(x) + 6, int(y) - 14, int(rotation) + 33
            xs, ys = '7', '19'
        elif b == 159:
            x, y, rotation = int(x) + 44, int(y) + 35, int(rotation) + 275
            xs = '-18'
        elif b == 160:
            x, y, rotation = int(x) + 45, int(y) + 36, int(rotation) + 274
            xs, ys = '-17', '24'
        elif b == 161:
            x, y, rotation = int(x) + 31, int(y) + 31, int(rotation) + 352
            xs, ys = '4', '15'
        elif b == 162:
            x, y, rotation = int(x) + 28, int(y) + 24, int(rotation) + 349
            xs, ys = '5', '16'
        elif b == 163:
            x, y, rotation = int(x) + 31, int(y) + 21, int(rotation) + 330
            xs, ys = '5', '21'
        elif b == 165:
            x, y, rotation = int(x) - 17, int(y) + 60, int(rotation) + 84
            xs, ys = '23', '19'
        elif b == 167:
            x, y, rotation = int(x) + 18, int(y) + 16, int(rotation) + 324
            xs, ys = '3', '11'
        elif b == 168:
            l = [
            (lambda xc, yc, rotat: (int(x) + 50, int(y) + 6, int(rotation) + 241), '19', '16'),
            (lambda xc, yc, rotat: (int(x) + 18, int(y) + 32, int(rotation) + 289), '-15', '14')
            ]
            xyrotat, xs_mod, ys_mod = choice(l)
            x, y, rotation = xyrotat
            xs, ys = xs_mod, ys_mod
        elif b == 169:
            x, y, rotation = int(x) + 5, int(y) + 35, int(rotation) + 15
            xs, ys = '4', '17'
        elif b == 170:
            l = [
            (lambda xc, yc, rotat: (int(x) + 46, int(y) + 57, int(rotation) + 286)),
            (lambda xc, yc, rotat: (int(x) + 34, int(y) + 40, int(rotation) + 265))
            ]
            xyrotat = choice(l)
            x, y, rotation = xyrotat
            xs, ys = '-20', '-20'
        elif b == 171:
            x, y = int(x) + 13, int(y) + 18
            xs, ys = '3', '13'
        elif b == 172:
            x, y, rotation = int(x) + 30, int(y) - 16, int(rotation) + 264
            xs, ys = '21', '2'
        elif b == 173:
            x, y = int(x) + 21, int(y) + 8
            xs, ys = '4', '11'
        elif b == 174:
            x, y, rotation = int(x) + 9, int(y) + 28, int(rotation) + 8
            xs, ys = '3', '16'
        elif b == 175:
            x, y, rotation = int(x) + 11, int(y) - 12, int(rotation) + 92
            xs, ys = '32', '17'
        elif b == 176:
            x, y, rotation = int(x) + 5, int(y) + 35, int(rotation) + 15
        elif b == 177:
            x, y, rotation = int(x) + 79, int(y) + 5, int(rotation) + 329
            xs = '19'
        elif b == 178:
            x, y, rotation = int(x) + 9, int(y) + 7, int(rotation) + 17
            xs, ys = '4', '14'
        elif b == 179:
            x, y, rotation = int(x) + 19, int(y) + 33, int(rotation) + 212
            xs, ys = '5', '11'
        elif b == 180:
            x, y, rotation = int(x) + 48, int(y) + 29, int(rotation) + 45
            xs, ys = '15', '12'
        elif b == 181:
            x, y, rotation = int(x) - 50, int(y) + 38, int(rotation) + 89
            xs, ys = '18', '24'
        elif b == 182:
            x, y, rotation = int(x) + 57, int(y) + 30, int(rotation) + 6
            xs, ys = '8', '11'
        elif b == 183:
            l = [
            (lambda xc, yc, rotat: (int(x) + 58, int(y) + 16, int(rotation) + 349), '4', '12'),
            (lambda xc, yc, rotat: (int(x) + 8, int(y) + 11, int(rotation) + 9), '4', '11'),
            (lambda xc, yc, rotat: (int(x) - 48, int(y) + 35, int(rotation) + 15), '4', '18')
            ]
            xyrotat, xs, ys = choice(l)
            x, y, rotation = xyrotat
        elif b == 184:
            x, y, rotation = int(x) + 13, int(y) + 5, int(rotation) + 356
            xs, ys = '11', '16'
        elif b == 188:
            x, y, rotation = int(x) + 26, int(y) + 3, int(rotation) + 343
            xs, ys = '5', '11'
        elif b == 189:
            x, y, rotation = int(x) - 63, int(y) - 3, int(rotation) + 23
            xs, ys = '12', '-20'
        elif b == 190:
            x, y, rotation = int(x) - 34, int(y) + 19, int(rotation) + 115
        elif b == 191:
            x, y, rotation = int(x) - 56, int(y) + 28, int(rotation) + 230
            xs = '5'
        elif b == 193:
            x, y, rotation = int(x) + 54, int(y) + 55, int(rotation) + 1
            ys ='26'
        elif b == 194:
            x, y, rotation = int(x) - 49, int(y) + 40, int(rotation) + 100
            ys = '14'
        elif b == 195:
            x, y, rotation = int(x) + 18, int(y) + 31, int(rotation) + 299
            xs, ys = '-17', '13'
        elif b == 196:
            x, y, rotation = int(x) + 5, int(y) - 36, int(rotation) + 356
            xs, ys = '19', '6'
            xskew, yskew = str(int(xskew)-19), str(int(yskew)+3)
        elif b == 198:
            x, y, rotation = int(x) + 63, int(y) - 1, int(rotation) + 13
            xs, ys = '12', '15'
        elif b == 199:
            x, y, rotation = int(x) + 39, int(y) + 5, int(rotation) + 39
            xs, ys = '23', '30'
        elif b == 200:
            x, y, rotation = int(x) + 47, int(y) + 57, int(rotation) + 289
            xs = '-18'
        elif b == 201:
            x, y, rotation = int(x) + 35, int(y) + 13, int(rotation) + 169
            xs, ys = '-6', '10'
        elif b == 202:
            x, y, rotation = int(x) + 15, int(y) + 43, int(rotation) + 145
            xs = '-16'
        elif b == 203:
            x, y, rotation = int(x) + 48, int(y) - 2, int(rotation) + 351
            xs, ys = '6', '15'
        elif b == 204:
            x, y, rotation = int(x) + 30, int(y) + 43, int(rotation) + 256
            xs, ys = '-23', '16'
        elif b == 208:
            x, y, rotation = int(x) + 99, int(y) - 22, int(rotation) + 333
        elif b == 209:
            x, y, rotation = int(x) + 53, int(y) + 43, int(rotation) + 255
            xs = '-24'
        elif b == 212:
            x, y, rotation = int(x) + 35, int(y) - 67, int(rotation) + 68
            xs, ys = '11', '18'
        elif b == 213:
            x, y = int(x) + 42, int(y) + 37
        elif b == 214:
            x, y, rotation = int(x) + 65, int(y) - 2, int(rotation) + 87
            xs, ys = '5', '8'
        elif b == 215:
            x, y, rotation = int(x) + 22, int(y) - 8, int(rotation) + 264
            xs, ys = '32', '21'
        elif b == 216:
            x, y, rotation = int(x) + 11, int(y) + 83, int(rotation) + 2
            xs, ys = '17', '40'
        elif b == 217:
            x, y, rotation = int(x) + 48, int(y) + 79, int(rotation) + 352
            xs, ys = '9', '37'
        elif b == 218:
            x, y, rotation = int(x) + 45, int(y) + 80, int(rotation) + 353
            xs, ys = '8', '37'
        elif b == 219:
            x, y, rotation = int(x) - 16, int(y) + 9, int(rotation) + 93
            xs, ys = '22', '31'
        elif b == 220:
            y, rotation = int(y) - 12
        elif b == 221:
            l = [
            (lambda xc, yc, rotat: (int(x) - 41, int(y) + 39, int(rotation) + 86), '15', '6'),
            (lambda xc, yc, rotat: (int(x) + 10, int(y) + 29, int(rotation) + 314), '-12', '17'),
            (lambda xc, yc, rotat: (int(x) + 49, int(y) + 31, int(rotation) + 274), '-14', '9')
            ]
            xyrotat, xs, ys = choice(l)
            x, y, rotation = xyrotat
        elif b == 225:
            x, y, rotation = int(x) - 49, int(y) + 18, int(rotation) + 32
            xs, ys = '4', '14'
        elif b == 226:
            x, y, rotation = int(x) + 58, int(y) - 75
            xs, ys = '18', '18'
        elif b == 227:
            x, y = int(x) + 17, int(y) + 38
            xs, ys = '27', '16'
        elif b == 228:
            x, y, rotation = int(x) + 17, int(y) + 28, int(rotation) + 280
            xs = '-20'
        elif b == 229:
            x, y, rotation = int(x) - 12, int(y) + 24, int(rotation) + 105
            xs, ys = '15', '13'
        elif b == 230:
            x, y = int(x) - 21, int(y) + 21
            ys = '14'
        elif b == 231:
            x, y, rotation = int(x) + 70, int(y) + 22, int(rotation) + 271
            xs, ys = '-17', '23'
        elif b == 232:
            x, y, rotation = int(x) + 17, int(y) + 34, int(rotation) + 15
            xs, ys = '15', '19'
        elif b == 233:
            x, y, rotation = int(x) - 69, int(y) + 40, int(rotation) + 104
            xs, ys = '24', '18'
        elif b == 234:
            x, y, rotation = int(x) + 24, int(y) + 41, int(rotation) + 279
            xs, ys = '-20', '18'
        elif b == 235:
            x, y, rotation = int(x) + 9, int(y) + 28, int(rotation) + 280
            xs, ys = '-29', '20'
        elif b == 236:
            x, y, rotation = int(x) + 37, int(y) + 77, int(rotation) + 302
            xs, ys = '-29', '20'
        elif b == 238:
            x, y, rotation = int(x) + 56, int(y) + 37, int(rotation) + 297
            xs, ys = '-12', '17'
        elif b == 239:
            x, y = int(x) + 35, int(y) + 29
            xs = '19'
        elif b == 240:
            x, y, rotation = int(x) - 49, int(y) + 18, int(rotation) + 32
            xs, ys = '4', '14'
        elif b == 242:
            x, y, rotation = int(x) + 27, int(y) + 26, int(rotation) + 8
            xs = '15'
        elif b == 255:
            x, y, rotation = int(x) + 28, int(y) + 63, int(rotation) + 90
            xs, ys = '12', '40'
        elif b == 256:
            x, y, rotation = int(x) + 43, int(y) + 61, int(rotation) + 297
            xs, ys = '-27', '40'
        elif b == 257:
            x, y, rotation = int(x) + 17, int(y) + 24, int(rotation) + 293
            xs, ys = '-16', '12'
        elif b == 258:
            x, y, rotation = int(x) + 4, int(y) + 48, int(rotation) + 308
            xs, ys = '-22', '18'
        elif b == 261:
            x, y, rotation = int(x) - 14, int(y) + 20, int(rotation) + 360
            xs = '27'
        elif b == 262:
            x, y, rotation = int(x) + 38, int(y) + 15, int(rotation) + 310
            xs, ys = '5', '15'
        elif b == 263:
            l = [
            (lambda xc, yc, rotat: (int(x) - 42, int(y) + 22, int(rotation) + 67), '19', '22'),
            (lambda xc, yc, rotat: (int(x) - 32, int(y) + 20, int(rotation) + 106), '13', '10'),
            (lambda xc, yc, rotat: (int(x) + 4, int(y) + 36, int(rotation) + 312), '-16', '12'),
            (lambda xc, yc, rotat: (int(x) + 54, int(y) + 52, int(rotation) + 293), '-16', '17')
            ]
            xyrotat, xs, ys = choice(l)
            x, y, rotation = xyrotat
        elif b == 264:
            x, y = int(x) - 6, int(y) - 13

        rotat = fix_rotation(rotation, lg)

        try:
            return str(z), str(x), str(y), rotat, xs, ys, xskew, yskew, base
        except Exception as e:
            raise Exception(erreur_fct(lg, fix_front_highlight, e))

def fix_acc_color(formulaire: dict, data_gl: dict, lg: str) -> str:
    """
    Transcrit la couleur de l'accessoire dans les cheveux.
    Args:
        formulaire: réponses aux questions du site web.
        data_gl: dictionnaire des données du personnages.
        lg: langue du site web.
    Returns: 
        tuple: valeur du surlignage GL2 avec caractéristiques.
    """
    (_, _, _, _, _, _, _, _, _, _, trim, _, _) = fix_side_hair(formulaire, data_gl, lg)
    if data_gl.get("pfron") == 26 or data_gl.get("prear") == 105:
        acc_color = "FFFFFF"
    elif data_gl.get("prear") == 125:
        acc_color = "4A374A"
    elif data_gl.get("prear") in [225, 226, 235, 240, 245, 250, 255]:
        base, _, _ = fix_colors(data_gl.get("haircolor"), lg)
        acc_color = fix_crane(base, lg)
    elif data_gl.get("pback") == 63 and data_gl.get("prear") != 125:
        acc_color = "020202"
    elif data_gl.get("pback") == 83:
        acc_color = trim
    else:
        acc_color, _, _ = fix_colors(data_gl.get('acccolor'), lg)

    try:
        return acc_color
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_acc_color, e))
