### ----------------------------------------------------------------------- ###
                    ### Importations de modules internes ###
### ----------------------------------------------------------------------- ###

from app.services.gc_gl2.fct_fix import fix_xs_ys, fix_x_y, fix_x_y_hair_tip
from app.services.gc_gl2.fct_fix import fix_rotation_skew, fix_rotation
from app.services import erreur_fct

### ----------------------------------------------------------------------- ###
                ### Fonctions de convertion des cheveux ###
### ----------------------------------------------------------------------- ###

def fix_rear_hair(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Trancrire les cheveux du milieu GC dans GL2.
    Args:
        a: valeur des cheveux du milieu GC.
        data_gc: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur des cheveux du milieu GL2 et ses caractéristiques.
    """
    x, y, rotation = '0', '0', '0'
    xs, ys = '20', '20'
    opacity = '1'
    xskew, yskew = '0', '0'
    base = data_gc.get('main_rear_hair')
    trim = data_gc.get('sub_rear_hair')
    line = data_gc.get('outline_rear_hair')
    shade = '202020'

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
            frozenset([158, 163, 168, 173, 178]): 93,
            frozenset([159, 164, 169, 174, 179]): 82,
            frozenset([160, 165, 170, 175, 180]): 83,
            frozenset([161, 166, 171, 176, 181]): 86,
            frozenset([162, 167, 172, 177, 182]): 106,
        }

        for key in b:
            if int(a) in key:
                z = b[key]
                break

    if int(a) in [70, 72, 73, 117, 127, 190, 191, 208, 212, 218, 227, 228]:
        z = 0
    elif int(a) == 69 or int(a) == 71:
        b = {69: 29, 71: 30}
        z = b.get(int(a), 0)
    elif 74 <= int(a) <= 116:
        z = int(a) - 43
    elif 118 <= int(a) <= 126:
        z = int(a) - 45
    elif 128 <= int(a) <= 157:
        z = int(a) - 46
    elif int(a) == 183:
        z = 105
    elif 184 <= int(a) <= 189:
        z = int(a) - 71
    elif 192 <= int(a) <= 207:
        z = int(a) - 73
    elif 209 <= int(a) <= 211:
        z = int(a) - 74
    elif 213 <= int(a) <= 217:
        z = int(a) - 75
    elif 219 <= int(a) <= 226:
        z = int(a) - 76
    elif 229 <= int(a):
        z = int(a) - 78

    try:
        return str(z), x, y, rotation, xs, ys, opacity, xskew, yskew, base, trim, shade, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_rear_hair, e))

def fix_front_hair(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Adapte les cheveux de devant GC dans GL2.
    Args:
        a: valeur des cheveux de devant GC.
        data_gc: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur des cheveux de devant GL2 avec caractéristiques.
    """
    z = 0
    xs = fix_xs_ys(data_gc.get('xs_front_hair'), lg)
    ys = fix_xs_ys(data_gc.get('ys_front_hair'), lg)
    x = int(data_gc.get('x_front_hair'))
    y = int(data_gc.get('y_front_hair')) - 1
    rotat = int(data_gc.get('rotat_front_hair'))

    if 5 <= rotat <= 28:
        if rotat == 5:
            x, y = x - 9, y - 7
        elif rotat == 6:
            x, y = x - 20 , y - 18
        elif rotat == 7:
            x, y = x - 16, y - 15
        elif rotat == 8:
            x, y = x - 16, y - 31
        elif rotat == 9:
            y = y - 40
        elif rotat == 10:
            x, y = x + 15, y - 41
        elif rotat == 11:
            x, y = x + 23, y - 30
        elif rotat == 12:
            x, y = x + 29, y - 20
        elif rotat == 13:
            x, y = x + 16, y - 10
        elif rotat in [14, 15, 16, 17]:
            x, y = x + 10, y - 2
        elif rotat == 18:
            x = x + 2
        elif rotat == 19:
            x = x + 11
        elif rotat in [21, 22, 29, 30]:
            x = x + 14
            xs = -int(xs)
        elif rotat == 23:
            x, y = x - 9, y + 1
            xs = -int(xs)
        elif rotat == 24:
            x = x + 7
            xs = -int(xs)
        elif rotat == 25:
            x = x - 4
            xs = -int(xs)
        elif rotat == 26:
            x, y = x - 12, y - 20
            xs = -int(xs)
        elif rotat == 27:
            x, y = x + 6, y - 38
            ys = -int(ys)
        elif rotat == 28:
            x, y = x + 28, y - 27
            ys = -int(ys)

    rotation, xskew, yskew = fix_rotation_skew(str(rotat), lg)

    opacity = '2'
    base = data_gc.get('main_front_hair')
    trim = data_gc.get('sub_front_hair')
    line = data_gc.get('outline_front_hair')
    shade = '202020'

    if 1 <= int(a) <= 25:
        z = int(a) + 1
    elif int(a) == 26:
        z = 1
    elif 27 <= int(a) <= 258:
        z = int(a)
    elif 259 <= int(a) <= 260 or int(a) == 321:
        z = 0
    elif 261 <= int(a) <= 320:
        z = int(a) - 2
    elif 322 <= int(a):
        z = int(a) - 3

    if int(a) == 104 or int(a) == 125 or int(a) == 244:
        opacity = '20'
        shade = data_gc.get('high_color')

    try:
        return str(z), str(x), str(y), rotation, xs, ys, opacity, xskew, yskew, base, trim, shade, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_front_hair, e))

def fix_side_hair(data_gc: dict, lg: str) -> tuple:
    """
    Donne une valeur de référence GL2.
    Args:
        data_gc: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur des cheveux de côté GL2 avec caractéristiques.
    """
    z = '0'
    x, y, rotation = '0', '0', '0'
    xs, ys, opacity, xskew, yskew = '20', '20', '2', '0', '0'
    base = data_gc.get('main_rear_hair')
    trim = data_gc.get('sub_rear_hair')
    line = data_gc.get('outline_rear_hair')
    shade = '202020'

    try:
        return str(z), x, y, rotation, xs, ys, opacity, xskew, yskew, base, trim, shade, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_side_hair, e))

def fix_hair_tip(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Adapte la mèche de cheveux rebelle GC dans GL2.
    Args:
        a: valeur de la mèche de cheveux exagérée GC.
        data_gc: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de la mèche de cheveux exagérée GL2 avec caractéristiques.
    """
    z = a
    #print("Coordonnées du ahoge GC:", data_gc.get('x_ahoge'), data_gc.get('y_ahoge'))
    x = int(fix_x_y_hair_tip(data_gc.get('x_ahoge'), 'x', lg))
    #y = int(fix_x_y_hair_tip(data_gc.get('y_ahoge'), 'y', lg)) + int(data_gc.get('y_ahoge'))
    y = data_gc.get('y_ahoge')
    
    #print("Coordonnées du ahoge GL2:", x, y)
    rotation = data_gc.get('rotat_ahoge')
    xs = str(int(fix_xs_ys(data_gc.get('xs_ahoge'), lg)) - 4)
    ys = str(int(fix_xs_ys(data_gc.get('ys_ahoge'), lg)) - 4)
    opacity = '2'
    xskew, yskew = '0', '0'
    base = data_gc.get('main_ahoge')
    trim = data_gc.get('sub_ahoge')
    line = data_gc.get('outline_ahoge')
    shade = '202020'

    try:
        return str(z), str(x), str(y), rotation, xs, ys, opacity, xskew, yskew, base, trim, shade, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_hair_tip, e))

def fix_back_hair(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Adapte les cheveux de derrière GC dans GL2.
    Args:
        a: valeur des cheveux de derrière GC.
        data_gc: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur des cheveux de derrière GL2 avec caractéristiques.
    """
    if int(a) == 0:
        z = 0
    elif 1 <= int(a) < 47:
        z = int(a) + 1
    elif int(a) == 47:
        z = 1
    elif 48 <= int(a) <= 50:
        z = a
    elif int(a) == 51:
        z = 0
    elif 52 <= int(a):
        z = int(a) - 1

    #print("Coordonnées du back hair GC:", data_gc.get('x_back_hair'), data_gc.get('y_back_hair'))
    x = data_gc.get('x_back_hair')
    #y = fix_x_y(data_gc.get('y_back_hair'), 'y', lg)
    y = data_gc.get('y_back_hair')
    #print("Coordonnées du back hair GL2:", x, y)
    rotation = data_gc.get('rotat_back_hair')
    xs = fix_xs_ys(data_gc.get('xs_back_hair'), lg)
    ys = fix_xs_ys(data_gc.get('ys_back_hair'), lg)
    opacity = '2'
    xskew, yskew = '0', '0'
    base = data_gc.get('main_back_hair')
    trim = data_gc.get('sub_back_hair')
    line = data_gc.get('outline_back_hair')
    shade = '202020'

    try:
        return str(z), str(x), str(y), rotation, xs, ys, opacity, xskew, yskew, base, trim, shade, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_back_hair, e))

def fix_ponytail(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Adapte la queue de cheval GC dans GL2.
    Args:
        a: valeur de la queue de cheval GC.
        data_gc: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de la queue de cheval GL2 avec caractéristiques.
    """
    z = 0
    #print("Coordonnées du ponytail GC:", data_gc.get('x_ponytail'), data_gc.get('y_ponytail'))
    x = int(fix_x_y(data_gc.get('x_ponytail'), 'x', lg))
    y = int(data_gc.get('y_ponytail'))
    #print("Coordonnées du ponytail GL2 initiales:", x, y)
    rotation = data_gc.get('rotat_ponytail')
    xs = fix_xs_ys(data_gc.get('xs_ponytail'), lg)
    ys = fix_xs_ys(data_gc.get('ys_ponytail'), lg)
    opacity = '2'
    xskew, yskew = '0', '0'
    base = data_gc.get('main_ponytail')
    trim = data_gc.get('sub_ponytail')
    line = data_gc.get('outline_ponytail')
    shade = '202020'

    if int(a) == 1:
        z = 7
        x = x + 24
        y = y + 10
    elif 1 < int(a) < 68:
        z = a
    elif 67 < int(a):
        z = int(a) - 1

    if int(a) == 2:
        x = x + 10
        y = y - 6
    elif int(a) == 4:
        x = x + 21
        y = y - 11
    elif int(a) == 5:
        y = y - 22
    elif int(a) == 6:
        x = x + 12
        y = y - 11
    elif int(a) == 8:
        y = y - 10
    elif int(a) == 9:
        x = x + 35
        y = y - 17
        rotation = str(int(data_gc.get('rotat_ponytail')) + 15)
    elif int(a) == 10 or int(a) == 11:
        if int(a) == 10:
            x = x + 19
        else:
            x = x + 17
            y = y - 10
            rotation = str(int(data_gc.get('rotat_ponytail')) + 1)
    elif int(a) == 12:
        x = x + 22
        y = y - 18
    elif int(a) == 13:
        x = x + 5
        y = y - 11
    elif int(a) == 14:
        x = x + 22
        y = y - 10
    elif int(a) == 15:
        x = x + 12
        y = y - 3
    elif int(a) == 16:
        x = x + 18
        y = y - 12
    elif int(a) == 17:
        x = x - 13
    elif int(a) == 18:
        x = x + 16
        y = y - 20
    elif int(a) == 19:
        x = x + 26
        y = y - 10
    elif int(a) == 20:
        x = x - 20
        y = y + 2
    elif int(a) == 21:
        y = y - 10
    elif int(a) == 22:
        x = x + 14
        y = y - 14
    elif int(a) == 23:
        x = x + 10
        y = y - 10
    elif int(a) == 24:
        x = x + 17
        y = y - 10
    elif int(a) == 25:
        x = x + 13
        y = y - 10
    elif int(a) == 26:
        x = x + 13
        y = y - 14
    elif int(a) == 27:
        x = x + 12
        y = y - 9
    elif int(a) == 28:
        x = x + 23
        y = y - 17
    elif int(a) == 29:
        x = x + 15
        y = y - 16
    elif int(a) == 30:
        x = x + 20
        y = y - 6
    elif int(a) == 31:
        x = x + 18
        y = y - 5
    elif int(a) == 32:
        x = x + 7
        y = y - 13
    elif int(a) == 33:
        x = x + 12
        y = y - 3
    elif int(a) == 34:
        x = x + 4
        y = y + 6
    elif int(a) == 35:
        x = x + 8
        y = y - 10
    elif int(a) == 36:
        y = y + 3
    elif int(a) == 37:
        x = x + 10
        y = y - 5
    elif int(a) == 38:
        x = x + 25
        y = y - 15
    elif int(a) == 39:
        x = x + 50
        y = y - 19
    elif int(a) == 41:
        x = x + 10
        y = y - 2
    elif int(a) == 42:
        x = x + 17
        y = y - 12
    elif int(a) == 43:
        x = x + 10
        y = y + 10
    elif int(a) == 44:
        x = x + 11
    elif int(a) == 45:
        x = x - 3
    elif int(a) == 47:
        x = x + 4
        y = y - 3
    elif int(a) == 48:
        x = x + 7
        y = y - 7
    elif int(a) == 49:
        x = x + 28
        y = y - 21
    elif int(a) == 50:
        x = x + 17
        y = y - 6
    elif int(a) == 51:
        x = x + 15
        y = y - 7
    elif int(a) == 52:
        x = x + 11
        y = y - 1
    elif int(a) == 53:
        x = x + 1
        y = y - 6
    elif int(a) == 54:
        x = x + 20
        y = y - 8
    elif int(a) == 55:
        x = x + 20
    elif int(a) == 56:
        y = y + 2
    elif int(a) == 57:
        x = x + 3
        y = y - 3
    elif int(a) == 58:
        x = x + 11
        y = y - 4
    elif int(a) == 59:
        x = x - 7
        y = y + 11
    elif int(a) == 60:
        x = x + 2
        y = y - 10
    elif int(a) == 61:
        x = x + 12
        y = y - 6
    elif int(a) == 62:
        x = x + 3
        y = y + 1
    elif int(a) == 63:
        x = x - 5
        y = y - 9
    elif int(a) == 64:
        x = x - 14
        y = y + 18
    elif int(a) == 65:
        x = x + 10
        y = y - 16
    elif int(a) == 66:
        x = x - 3
        y = y + 14
    elif int(a) == 68:
        x = x - 1
        y = y - 9
    elif int(a) == 69:
        x = x + 11
        y = y - 1
    elif int(a) == 70:
        x = x + 21
        y = y - 18
    elif int(a) == 71:
        x = x + 6
        y = y - 21
    elif int(a) == 72:
        x = x + 9
        y = y - 11
    elif int(a) == 73:
        x = x + 5
        y = y - 14
    elif int(a) == 74:
        x = x + 9
        y = y - 9
    elif int(a) == 75:
        x = x + 6
        y = y + 8
    elif int(a) == 76:
        x = x + 8
        y = y - 2
    elif int(a) == 77:
        x = x + 5
        y = y - 2
    elif int(a) == 78:
        x = x + 4
        y = y - 23
    elif int(a) == 79:
        x = x - 4
        y = y - 8
    elif int(a) == 80:
        x = x + 10
        y = y - 16
    elif int(a) == 81:
        x = x + 8
        y = y - 18
    elif int(a) == 81:
        x = x + 7
        y = y - 11
    elif int(a) == 82:
        x = x - 5
        y = y - 6
    elif int(a) == 84:
        x = x + 4
        y = y - 14
    elif int(a) == 85:
        x = x + 3
        y = y - 7
    #print("Coordonnées du ponytail GL2 finales:", x, y)

    try:
        return str(z), str(x), str(y), rotation, xs, ys, opacity, xskew, yskew, base, trim, shade, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_ponytail, e))

def fix_r_ponytail(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Adapte la queue de cheval GC dans GL2.
    Args:
        a: valeur de la queue de cheval GC.
        data_gc: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns: 
        tuple: valeur de la queue de cheval droite GL2 avec caractéristiques.
    """
    z = 0
    x = int(fix_x_y(data_gc.get('x_ponytail'), 'x', lg))
    y = int(fix_x_y(data_gc.get('y_ponytail'), 'y', lg))
    rotation, xs, ys = '0', '-14', '20'
    opacity = '2'
    xskew, yskew = '0', '0'
    base = data_gc.get('main_ponytail')
    trim = data_gc.get('sub_ponytail')
    line = data_gc.get('outline_ponytail')
    shade = '202020'

    #print("valeur de la queue de cheval droite GC:", a)
    c = [
        0, 1, 2, 4, 6, 9, 10, 11, 14, 16, 18, 19, 22, 23, 24, 25, 
        26, 28, 29, 30, 31, 33, 39, 63, 64, 65
        ]
    if int(a) in c or 46 <= int(a) <= 55 or 69 <= int(a) <= 74:
        z = 0
    elif int(a) in [78, 80, 81, 82]:
        z = 0
    elif 12 < int(a) < 68 and int(a) not in c:
        z = int(a)
    elif 67 < int(a):
        z = int(a) - 1

    #print("valeur de la queue de cheval droite GL2:", z)

    if int(a) == 3 or int(a) == 7:
        if int(a) == 3:
            z = int(a)
        else:
            z = 7
        x = x + 20
        y = y + 20
    elif int(a) == 5:
        z = int(a)
        y = y - 22
    elif int(a) == 8:
        y = y - 10
    elif int(a) == 12:
        x = x - 3
        y = y - 11
    elif int(a) == 13:
        x = x + 2
        y = y - 8
    elif int(a) == 15:
        y = y + 6
    elif int(a) == 17:
        x = x + 21
        y = y + 8
    elif int(a) == 20:
        x = x + 22
        y = y + 5
    elif int(a) == 21:
        x = x - 12
        y = y - 10
    elif int(a) == 27:
        x = x - 9
        y = y - 9
    elif int(a) == 32:
        x = x - 2
        y = y - 13
    elif int(a) == 34:
        x = x - 12
        y = y - 9
    elif int(a) == 35:
        x = x + 1
        y = y - 4
    elif int(a) == 36:
        x = x + 12
        y = y + 3
    elif int(a) == 37:
        x = x + 2
        y = y - 4
    elif int(a) == 38:
        x = x - 2
        y = y - 14
    elif int(a) == 40:
        x = x + 9
        y = y - 2
    elif int(a) == 39:
        x = x - 2
        y = y - 3
    elif int(a) == 42:
        x = x - 9
        y = y - 9
    elif int(a) == 43:
        x = x + 14
        y = y + 19
    elif int(a) == 44:
        x = x + 8
    elif int(a) == 58:
        x = x - 14
        y = y - 3
    elif int(a) == 59:
        x = x + 5
        y = y + 10
    elif int(a) == 60:
        x = x - 5
        y = y - 10
    elif int(a) == 61:
        x = x - 7
        y = y - 7
    elif int(a) == 62:
        x = x - 10
        y = y + 2
    elif int(a) == 66:
        x = x + 13
        y = y + 12
    elif int(a) == 68:
        x = x - 4
        y = y - 9
    elif int(a) == 75:
        x = x + 3
        y = y + 8
    elif int(a) == 76:
        y = y - 2
    elif int(a) == 77:
        x = x - 11
        y = y - 2
    elif int(a) == 78:
        x = x - 4
        y = y - 10
    elif int(a) == 82:
        x = x - 10
        y = y - 7
    elif int(a) == 84:
        x = x - 10
        y = y - 14
    elif int(a) == 85:
        x = x - 6
        y = y - 9

    try:
        return str(z), str(x), str(y), rotation, xs, ys, opacity, xskew, yskew, base, trim, shade, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_r_ponytail, e))

def fix_rear_highlight(data_gc: dict, lg: str) -> tuple:
    """
    Donne le surlignage des cheveux par défaut dans GL2.
    Args:
        data_gc: dictionnaire des données du personnages.
        lg: langue du siteweb.
    Returns: 
        tuple: valeur du surlignage GL2 avec caractéristiques.
    """
    z = 0
    x, y, rotation = '0', '0', '0'
    xs, ys = '20', '20'
    xskew, yskew = '0', '0'
    base = data_gc.get('high_color')

    try:
        return str(z), x, y, rotation, xs, ys, xskew, yskew, base
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_rear_highlight, e))

def fix_front_highlight(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Adapte le surlignage, la lumière des cheveux GC dans GL2.
    Args:
        a: valeur du surlignage GC.
        data_gc: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur du surlignage GL2 avec caractéristiques.
    """
    x = data_gc.get('x_front_hair')
    y = data_gc.get('y_front_hair')
    rotation, xskew, yskew = fix_rotation_skew(data_gc.get('rotat_front_hair'), lg)
    xs, ys = '20', '20'
    base = data_gc.get('high_color')

    b = int(data_gc.get('front_hair'))

    z = 0

    if b == 299 and int(a) != 0 or b == 0:
        z = 0

    elif int(a) == 1:
        z = 2
        if b in [3, 7, 16, 26, 94, 113, 211, 213, 215, 216, 250]:
            z = 1
        elif b in [268, 271, 277, 278, 291]:
            z = 51

        if b in [1, 65]:
            x, y = int(x) - 1, int(y) - 7
        elif b == 2:
            x, xs = int(x) - 5, '23'
        elif b == 3:
            x, y, rotation = int(x) + 6, int(y) - 22, int(rotation) + 2
        elif b == 5:
            x, y = int(x) - 8, int(y) - 8
        elif b == 6:
            x, y = int(x) + 11, int(y) + 3
        elif b in [8, 21]:
            x = int(x) + 6
        elif b == 9:
            x, y, xs, ys = int(x) + 11, int(y) + 4, '16', '19'
        elif b == 10:
            x, y = int(x) - 7, int(y) - 6
        elif b == 11:
            x, y, xs = int(x) + 8, int(y) - 3, '18'
        elif b in [3, 228, 319]:
            x = int(x) + 13
        elif b == 14:
            x, y = int(x) + 11, int(y) + 6
        elif b in [15, 28]:
            x = int(x) + 4
        elif b in [17, 96, 109, 121]:
            x = int(x) + 14
        elif b in [18, 78, 338]:
            y = int(y) - 6
        elif b == 19:
            x = int(x) - 6
        elif b in [20, 41, 86, 87, 141, 145, 177, 305, 312, 314, 317, 320, 323, 324]:
            x = int(x) + 8
        elif b in [22, 124, 190]:
            x = int(x) + 9
        elif b == 23:
            x, y = int(x) + 18, int(y) - 1
        elif b == 25:
            x, y = int(x) + 21, int(y) + 1
        elif b == 26:
            x, y = int(x) + 8, int(y) - 18
        elif b in [27, 30, 214]:
            x, y = int(x) + 20, int(y) - 3
        elif b == 29:
            x, xs, ys = int(x) - 4, '10', '10'
        elif b == 32:
            x, y, xs = int(x) + 4, int(y) - 15, '18'
        elif b == 33:
            x, y, rotation = int(x) + 7,  int(y) - 4, int(rotation) + 351
        elif b == 34:
            x, y = int(x) + 9, int(y) + 4
        elif b in [37, 113]:
            x, y = int(x) + 13, int(y) - 10
        elif b in [38, 204, 248, 315]:
            x, y = int(x) + 10, int(y) - 8
        elif b in [39, 138, 296]:
            x, y = int(x) + 9, int(y) - 12
        elif b in [40, 70, 107]:
            x, y = int(x) + 6, int(y) - 17
        elif b in [42, 125]:
            x, y = int(x) + 5, int(y) - 18
        elif b in [43, 180]:
            x, y = int(x) + 3, int(y) - 10
        elif b in [44, 46, 49, 51, 53, 61, 159, 175, 194]:
            x, y = int(x) + 8, int(y) - 8
        elif b in [45, 156, 157]:
            x, y = int(x) + 3, int(y) - 8
        elif b in [47, 60]:
            x, y = int(x) - 4, int(y) - 10
        elif b in [48, 92, 181]:
            x, y = int(x) + 8, int(y) - 10
        elif b == 50:
            x, y = int(x) + 14, int(y) - 20
        elif b == 52:
            x, y = int(x) + 15, int(y) - 8
        elif b in [54, 110]:
            x, y = int(x) + 4, int(y) - 8
        elif b == 55:
            x, y = int(x) + 4, int(y) - 1
        elif b in [56, 57, 64]:
            x, y = int(x) + 5, int(y) - 11
        elif b in [58, 330]:
            x, y = int(x) + 5, int(y) - 6
        elif b == 59:
            y = int(y) - 9
        elif b == 62:
            x, y = int(x) - 6, int(y) - 11
        elif b == 63:
            x, y = int(x) + 9, int(y) - 11
        elif b in [65, 230]:
            x, y = int(x) + 9, int(y) - 6
        elif b == 66:
            x, y = int(x) - 2, int(y) - 11
        elif b in [67, 328]:
            x, y = int(x) + 4, int(y) - 14
        elif b in [68, 69, 74, 75, 82, 88, 103, 127, 132, 133, 140, 142, 146, 150, 161, 202, 216]:
            x = int(x) + 11
        elif b == 70:
            x, y = int(x) + 15, int(y) - 11
        elif b in [72, 80, 118, 130, 188, 189, 303]:
            x, y = int(x) + 6, int(y) - 6
        elif b == 73:
            x, y = int(x) + 10, int(y) - 6
        elif b == 76:
            x, y, xs, ys = int(x) + 10, int(y) - 3, '15', '15'
        elif b in [77, 166, 200, 297]:
            x = int(x) + 7
        elif b == 79:
            x = int(x) + 2
        elif b == 81:
            x, y = int(x) + 9, int(y) - 8
        elif b in [83, 104]:
            x = int(x) + 10
        elif b == 84:
            x, rotation = int(x) + 6, int(rotation) - 4
        elif b in [85, 98, 237]:
            x, y = int(x) + 9, int(y) - 9
        elif b == 89:
            x, xs = int(x) + 14, '19'
        elif b == 90:
            x, y = int(x) + 18, int(y) - 4
        elif b == 91:
            x, y = int(x) - 20, int(y) - 10
        elif b == 93:
            x, y, rotation = int(x) + 6, int(y) - 6, int(rotation) + 346
        elif b in [95, 207]:
            x, y = int(x) + 16, int(y) - 7
        elif b in [97, 98, 135, 192, 205, 229]:
            x, y = int(x) + 11, int(y) - 6
        elif b in [99, 232, 298]:
            x, y = int(x) + 10, int(y) - 10
        elif b in [101, 256]:
            x, y = int(x) + 14, int(y) - 23
        elif b in [102, 119]:
            x, y = int(x) + 6, int(y) - 11
        elif b in [105, 106, 179]:
            x, y = int(x) + 11, int(y) - 19
        elif b == 108:
            x, y = int(x) + 22, int(y) - 25
        elif b in [111, 337]:
            x, y = int(x) + 17, int(y) - 8
        elif b in [122, 147, 148]:
            x, y = int(x) + 12, int(y) - 8
        elif b in [114, 250]:
            x, y = int(x) + 15, int(y) - 3
        elif b == 115:
            x, y = int(x) + 30, int(y) - 17
        elif b == 116:
            x, y = int(x) + 11, int(y) - 16
        elif b in [117, 251]:
            x, y = int(x) - 16, int(y) - 16
        elif b in [120, 186]:
            x, y = int(x) + 14, int(y) - 10
        elif b == 122:
            x, y = int(x) + 23, int(y) - 23
        elif b == 123:
            x, y = int(x) + 8, int(y) - 23
        elif b in [126, 128, 129]:
            x = int(x) + 20
        elif b in [134, 151, 164, 313, 318, 327]:
            x = int(x) + 15
        elif b == 137:
            x, y = int(x) + 22, int(y) - 4
        elif b == 139:
            x = int(x) + 22
        elif b == 143:
            x = int(x) - 23
        elif b in [144, 154]:
            x = int(x) + 12
        elif b == 152:
            y = int(y) - 10
        elif b == 153:
            x, y = int(x) + 12, int(y) - 14
        elif b == 158:
            x, y = int(x) + 6, int(y) - 8
        elif b == 160:
            y = int(y) - 17
        elif b in [162, 165]:
            x = int(x) + 5
        elif b in [163, 209]:
            x, y = int(x) + 14, int(y) - 8
        elif b in [167, 168, 308]:
            x, y = int(x) + 3, int(y) - 3
        elif b in [169, 263]:
            x, y = int(x) + 6, int(y) - 13
        elif b == 170:
            x, y = int(x) + 8, int(y) - 13
        elif b == 171:
            x, y = int(x) + 1, int(y) - 4
        elif b in [172, 182]:
            x, y = int(x) + 2, int(y) - 9
        elif b in [173, 206]:
            x, y = int(x) + 8, int(y) - 6
        elif b == 174:
            y = int(y) - 11
        elif b == 176:
            x, y = int(x) + 12, int(y) + 6
        elif b in [178, 199, 213, 333]:
            x, y = int(x) + 11, int(y) - 11
        elif b in [183, 235, 332]:
            y = int(y) - 15
        elif b in [184, 185]:
            x, y = int(x) + 6, int(y) - 10
        elif b == 187:
            x, y = int(x) + 20, int(y) - 11
        elif b == 191:
            x, y = int(x) + 14, int(y) + 2
        elif b == 193:
            x, y = int(x) - 5, int(y) - 13
        elif b in [198, 316]:
            x, y = int(x) + 13, int(y) - 7
        elif b == 196:
            x, y = int(x) + 5, int(y) - 24
        elif b == 197:
            y = int(y) - 14
        elif b == 198:
            x, y = int(x) + 7, int(y) - 11
        elif b == 201:
            x = int(x) + 17
        elif b == 204:
            x, y = int(x) + 3, int(y) - 14
        elif b == 208:
            x, y = int(x) + 27, int(y) - 10
        elif b == 210:
            x, y = int(x) + 12, int(y) - 3
        elif b == 211:
            x, y = int(x) + 2, int(y) - 32
        elif b == 212:
            x, y = int(x) + 39, int(y) - 36
        elif b == 215:
            x, y = int(x) + 20, int(y) - 15
        elif b in [217, 218]:
            y = int(y) - 20
        elif b in [219, 220]:
            x, y = int(x) + 4, int(y) - 9
        elif b == 221:
            x, y = int(x) + 10, int(y) - 4
        elif b == 222:
            x, y = int(x) + 18, int(y) - 35
        elif b == 223:
            x, xs = int(x) + 6, '26'
        elif b == 224:
            x, y = int(x) - 13, int(y) - 14
        elif b == 225:
            x, y = int(x) + 12, int(y) - 11
        elif b == 226:
            x, y = int(x) + 16, int(y) - 18
        elif b == 227:
            x, y, xs, ys = int(x) + 17, int(y) - 7, '11', '14'
        elif b == 231:
            x, y = int(x) + 20, int(y) - 9
        elif b in [233, 234]:
            x, y = int(x) - 3, int(y) - 15
        elif b == 236:
            x, y = int(x) + 11, int(y) - 7
        elif b in [238, 242]:
            x, y = int(x) + 15, int(y) - 9
        elif b == 239:
            x, y = int(x) + 17, int(y) - 9
        elif b in [240, 241, 249]:
            x, y = int(x) + 10, int(y) - 23
        elif b in [243, 244]:
            x, y = int(x) + 21, int(y) - 25
        elif b == 245:
            x, y = int(x) + 26, int(y) - 6
        elif b == 246:
            x, y = int(x) + 24, int(y) - 29
        elif b == 247:
            x, y = int(x) + 17, int(y) - 14
        elif b == 252:
            x, y = int(x) + 9, int(y) - 28
        elif b == 253:
            x, y = int(x) + 14, int(y) - 19
        elif b == 254:
            x, y = int(x) + 11, int(y) - 9
        elif b == 255:
            x, y = int(x) + 14, int(y) + 6
        elif b == 257:
            x, y = int(x) + 7, int(y) - 10
        elif b == 258:
            x, y = int(x) + 1, int(y) - 10
        elif b == 261:
            x = int(x) + 16
        elif b == 262:
            x, y = int(x) - 3, int(y) + 1
        elif b == 264:
            x, y = int(x) + 7, int(y) - 3
        elif b in [265, 267, 270, 273, 274, 276, 280, 281, 282, 283, 284, 285, 286, 287, 289, 290, 293, 294, 295, 299]:
            z = 0
        elif b == 266:
            z = 18
            x, y, rotation = int(x) + 32, int(y) + 32, int(rotation) + 77
            xs, ys = '16', '13'
        elif b == 268:
            x, y, rotation = int(x) - 9, int(y) + 32, int(rotation) + 334
            xs, ys = '-15', '18'
        elif b == 269:
            z = 26
            x, y, rotation = int(x) + 50, int(y) - 43, int(rotation) + 219
            xs, ys = '5', '13'
        elif b == 271:
            x, y, rotation = int(x) + 37, int(y) + 26, int(rotation) + 273
            xs, ys = '-18', '18'
        elif b == 272:
            z = 57
        elif b == 275:
            z = 34
            x, y, rotation = int(x) - 50, int(y) + 1, int(rotation) + 16
            xs, ys = '14', '11'
        elif b == 277:
            x, y, rotation = int(x) + 19, int(y) + 16, int(rotation) + 274
            xs, ys = '-14', '7'
        elif b == 278:
            x, y, rotation = int(x) + 39, int(y) + 14, int(rotation) + 31
            xs, ys = '16', '14'
        elif b == 279:
            z = 24
            x, y, rotation = int(x) + 11, int(y) + 38, int(rotation) + 19
            xs, ys = '18', '18'
        elif b == 291:
            x, y, rotation = int(x) + 60, int(y) + 15, int(rotation) + 244
            xs, ys = '-18', '18'
        elif b in [300, 301, 302]:
            x, y = int(x) + 5, int(y) + 3
        elif b == 304:
            x = int(x) + 3
        elif b == 306:
            x, y = int(x) + 2, int(y) - 1
        elif b == 307:
            x, y = int(x) + 6, int(y) - 2
        elif b == 309:
            x, y = int(x) + 26, int(y) - 28
        elif b == 325:
            z, x = 6, int(x) + 14
        elif b == 329:
            x, y = int(x) + 11, int(y) - 3
        elif b == 331:
            x, y = int(x) - 2, int(y) - 4
        elif b in [334, 335]:
            x, y = int(x) + 5, int(y) - 5
        elif b == 336:
            x, y = int(x) + 9, int(y) - 5

    elif int(a) == 2:
        z = 0
        if b == 266:
            z = 18
            x, y, rotation = int(x) + 32, int(y) + 32, int(rotation) + 77
            xs, ys = '16', '13'
        elif b == 268:
            z = 51
            x, y, rotation = int(x) - 9, int(y) + 32, int(rotation) + 334
            xs, ys = '-15', '18'
        elif b == 269:
            z = 26
            x, y, rotation = int(x) + 46, int(y) - 43, int(rotation) + 43
            xs, ys = '5', '10'
        elif b == 271:
            z = 51
            x, y, rotation = int(x) + 37, int(y) + 26, int(rotation) + 273
            xs, ys = '-18', '18'
        elif b == 272:
            z = 57
        elif b == 275:
            z = 34
            x, y, rotation = int(x) - 50, int(y) + 1, int(rotation) + 16
            xs, ys = '14', '11'
        elif b == 277:
            z = 51
            x, y, rotation = int(x) + 19, int(y) + 16, int(rotation) + 274
            xs, ys = '-14', '7'
        elif b == 278:
            z = 51
            x, y, rotation = int(x) + 39, int(y) + 14, int(rotation) + 31
            xs, ys = '16', '14'
        elif b == 279:
            z = 24
            x, y, rotation = int(x) + 11, int(y) + 38, int(rotation) + 19
            xs, ys = '18', '18'
        elif b == 291:
            z = 51
            x, y, rotation = int(x) + 60, int(y) + 15, int(rotation) + 244
            xs, ys = '-18', '18'

    elif int(a) == 3:
        z = 3
        xs = '40'

        if b == 1:
            x, xs = int(x) - 89, '40'
        elif b == 2:
            x, y, rotation = int(x) - 45, int(y) - 3, int(rotation) + 8
            xs = '29'
        elif b == 3:
            x, y = int(x) - 66,  int(y) + 13
            xs = '-40'
        elif b == 4:
            z = 3
        elif b == 5:
            x, rotation = int(x) - 85, int(rotation) + 3
        elif b == 6:
            x, y = int(x) - 72, int(y) + 16
        elif b in [7, 8]:
            x, y, rotation = int(x) - 60, int(y) + 13, int(rotation) + 356
            xs = '-40'
        elif b == 9:
            x, y = int(x) - 65, int(y) + 4
            xs = '-40'
        elif b == 10:
            x, y, rotation = int(x) - 58, int(y) - 2, int(rotation) + 4
            xs = '31'
        elif b in [11, 12]:
            x, y, rotation = int(x) - 76, int(y) + 4, int(rotation) + 4
        elif b == 13:
            x, y = int(x) - 76, int(y) + 15
        elif b == 14:
            x, y, rotation = int(x) - 71, int(y) + 30, int(rotation) + 2
        elif b == 15:
            x, rotation = int(x) - 64, int(rotation) + 2
        elif b == 16:
            x, y, rotation = int(x) - 83, int(y) - 2, int(rotation) + 2
            xs = '37'
        elif b == 17:
            x, y, rotation = int(x) - 81, int(y) - 2, int(rotation) + 2
        elif b == 18:
            x, y, rotation = int(x) - 54, int(y) + 14, int(rotation) + 3
            xs = '-35'
        elif b == 19:
            x, y, rotation = int(x) - 62, int(y) + 1, int(rotation) + 3
            xs = '-33'
        elif b == 20:
            x, y, rotation = int(x) - 53, int(y) + 1, int(rotation) + 3
            xs = '-33'
        elif b == 21:
            x, y, rotation = int(x) - 55, int(y) + 3, int(rotation) + 359
            xs = '-34'
        elif b == 22:
            x, y, rotation = int(x) - 55, int(y) - 2, int(rotation) + 359
            xs = '-34'
        elif b == 23:
            x, y = int(x) - 53, int(y) + 2
            xs = '-34'
        elif b == 24:
            x, y, rotation = int(x) - 50, int(y) + 16, int(rotation) + 3
            xs = '-34'
        elif b == 25:
            x, y, rotation = int(x) - 55, int(y) + 6, int(rotation) + 3
            xs = '-34'
        elif b == 26:
            x, xs = int(x) - 66, '-40'
        elif b in [27, 28]:
            x, y, rotation = int(x) - 81, int(y) - 8, int(rotation) + 4
            xs = '38'
        elif b == 29:
            x, y = int(x) - 33, int(y) - 5
            xs = '15'
        elif b == 30:
            x, y = int(x) - 81, int(y) - 9
        elif b in [31, 190]:
            x, y = int(x) - 82, int(y) + 8
        elif b == 32:
            x, y = int(x) - 90, int(y) - 6
        elif b == 33:
            x, xs = int(x) - 67, '-40'
        elif b == 34:
            x, y = int(x) - 76, int(y) + 9
        elif b == 35:
            x, y = int(x) - 86, int(y) + 4
        elif b == 36:
            x, y, rotation = int(x) - 83, int(y) - 2, int(rotation) + 3
        elif b == 37:
            x, y, rotation = int(x) - 86, int(y) - 11, int(rotation) + 3
        elif b == 38:
            x, y, rotation = int(x) - 65, int(y) + 4, int(rotation) + 3
            xs = '-38'
        elif b == 39:
            x, y= int(x) - 88, int(y) - 7
        elif b == 40:
            x, y, rotation = int(x) - 80, int(y) - 10, int(rotation) + 3
        elif b == 41:
            x, y, rotation = int(x) - 80, int(y) - 4, int(rotation) + 3
        elif b == 42:
            x, y, rotation = int(x) - 83, int(y) - 11, int(rotation) + 3
        elif b in [43, 44]:
            x, y, rotation = int(x) - 83, int(y) - 14, int(rotation) + 3
        elif b == 45:
            x, y, rotation = int(x) - 82, int(y) - 2, int(rotation) + 3
        elif b == 46:
            x, y, rotation = int(x) - 68, int(y) - 2, int(rotation) + 3
            xs = '-40'
        elif b == 47:
            x, y = int(x) - 79, int(y) + 2
        elif b == 48:
            x, y = int(x) - 75, int(y) + 4
        elif b == 49:
            x, y = int(x) - 85, int(y) - 8
        elif b in [50, 51]:
            x, y = int(x) - 71, int(y) - 2
        elif b == 52:
            x, xs = int(x) - 71, '40'
        elif b == 53:
            x, y = int(x) - 83, int(y) - 3
        elif b == 54:
            x, y, rotation = int(x) - 85, int(y) - 20, int(rotation) + 6
        elif b == 55:
            x, y, rotation = int(x) - 74, int(y) - 8, int(rotation) + 6
            xs = '38'
        elif b in [56, 57]:
            x, y = int(x) - 75, int(y) - 2
            xs = '38'
        elif b == 58:
            x, xs = int(x) - 75, '38'
        elif b == 59:
            x, y = int(x) - 67, int(y) - 2
            xs = '-37'
        elif b in [60, 61]:
            x, y = int(x) - 67, int(y) - 9
            xs = '-37'
        elif b == 62:
            x, rotation = int(x) - 79, int(rotation) + 2
            xs = '37'
        elif b in [63, 64]:
            x, y, rotation = int(x) - 80, int(y) - 11, int(rotation) + 2
        elif b == 65:
            x, y, rotation = int(x) - 81, int(y) + 5, int(rotation) + 2
        elif b in [66, 67]:
            x, y, rotation = int(x) - 81, int(y) - 9, int(rotation) + 2
        elif b == 68:
            x, y, rotation = int(x) - 81, int(y) - 6, int(rotation) + 2
        elif b == 69:
            x, y = int(x) - 74, int(y) - 2
        elif b == 70:
            x, y, rotation = int(x) - 85, int(y) - 10, int(rotation) + 4
        elif b == 71:
            x, y, rotation = int(x) - 74, int(y) - 10, int(rotation) + 4
        elif b == 72:
            x, y, rotation = int(x) - 79, int(y) - 4, int(rotation) + 4
        elif b in [73, 74]:
            x, y, rotation = int(x) - 76, int(y) - 4, int(rotation) + 4
        elif b == 75:
            x, y, rotation = int(x) - 76, int(y) - 5, int(rotation) + 4
        elif b == 76:
            x, y, rotation = int(x) - 69, int(y) - 5, int(rotation) + 1
        elif b == 77:
            x, rotation = int(x) - 77, int(rotation) + 1
        elif b == 78:
            x, y, rotation = int(x) - 77, int(y) - 4, int(rotation) + 1
        elif b == 79:
            x, y = int(x) - 70, int(y) + 13
            xs = '-40'
        elif b in [80, 81]:
            x, y = int(x) - 81, int(y) - 1
        elif b == 82:
            x, y = int(x) - 81, int(y) + 1
        elif b == 83:
            x, y, rotation = int(x) - 78, int(y) - 12, int(rotation) + 3
        elif b == 84:
            x, y, rotation = int(x) - 73, int(y) - 3, int(rotation) + 3
        elif b == 85:
            x, y, rotation = int(x) - 72, int(y) - 9, int(rotation) + 3
        elif b == 86:
            x, y = int(x) - 72, int(y) - 3
            xs = '-40'
        elif b == 87:
            x, y, rotation = int(x) - 83, int(y) - 1, int(rotation) + 2
        elif b == 88:
            x, y = int(x) - 77, int(y) - 5
        elif b == 89:
            x, y = int(x) - 77, int(y) - 1
        elif b == 90:
            x, y = int(x) - 82, int(y) + 2
        elif b == 91:
            x, y, rotation = int(x) - 79, int(y) + 1, int(rotation) + 2
        elif b == 92:
            x, y = int(x) - 63, int(y) + 1
            xs = '-40'
        elif b == 93:
            x, y = int(x) - 58, int(y) - 8
            xs = '28'
        elif b == 94:
            x, y = int(x) - 74, int(y) + 1
            xs = '-40'
        elif b == 95:
            x = int(x) - 86
        elif b in [96, 97]:
            x, y, rotation = int(x) - 66, int(y) - 7, int(rotation) + 3
        elif b == 98:
            x, y, rotation = int(x) - 68, int(y) - 2, int(rotation) + 3
        elif b == 99:
            x, y, rotation = int(x) - 78, int(y) - 19, int(rotation) + 3
        elif b == 100:
            x, y, rotation = int(x) - 83, int(y) - 1, int(rotation) + 3
        elif b == 101:
            x, y, rotation = int(x) - 75, int(y) - 18, int(rotation) + 1
        elif b in [102, 103, 104]:
            x, rotation = int(x) - 75, int(rotation) + 1
        elif b == 105:
            x, y, rotation = int(x) - 76, int(y) - 14, int(rotation) + 1
        elif b == 106:
            x, y, rotation = int(x) - 79, int(y) - 6, int(rotation) + 1
        elif b == 107:
            x, y, rotation = int(x) - 78, int(y) - 6, int(rotation) + 1
        elif b == 108:
            x, y, rotation = int(x) - 55, int(y) - 15, int(rotation) + 1
        elif b == 109:
            x, y, rotation = int(x) - 68, int(y) - 4, int(rotation) + 1
        elif b == 110:
            x, y, rotation = int(x) - 76, int(y) - 10, int(rotation) + 2
        elif b == 111:
            x, y, rotation = int(x) - 73, int(y) - 7, int(rotation) + 2
        elif b == 112:
            x, y, rotation = int(x) - 79, int(y) - 12, int(rotation) + 2
        elif b == 113:
            x, y, rotation = int(x) - 66, int(y) - 6, int(rotation) + 2
        elif b == 114:
            x, y, rotation = int(x) - 77, int(y) - 8, int(rotation) + 2
        elif b == 115:
            x, y, rotation = int(x) - 72, int(y) - 8, int(rotation) + 2
        elif b == 116:
            x, y, rotation = int(x) - 72, int(y) - 15, int(rotation) + 4
        elif b == 117:
            x, y = int(x) - 77, int(y) - 2
        elif b == 118:
            x, y, rotation = int(x) - 74, int(y) + 1, int(rotation) + 2
        elif b == 119:
            x, y, rotation = int(x) - 59, int(y) - 18, int(rotation) + 1
            xs = '32'
        elif b == 120:
            x, y, rotation = int(x) - 52, int(y) - 10, int(rotation) + 1
        elif b == 121:
            x, y, rotation = int(x) - 76, int(rotation) + 1
        elif b in [122, 123]:
            x, y, rotation = int(x) - 60, int(y) - 18, int(rotation) + 1
        elif b == 124:
            x, y, rotation = int(x) - 78, int(y) - 2, int(rotation) + 1
        elif b == 125:
            x, y, rotation = int(x) - 77, int(y) - 24, int(rotation) + 1
        elif b == 126:
            x, y, rotation = int(x) - 74, int(y) - 2, int(rotation) + 1
            xs = '30'
        elif b == 127:
            x, y, rotation = int(x) - 41, int(y) - 9, int(rotation) + 1
        elif b == 128:
            x, y = int(x) - 80, int(y) - 8
        elif b == 129:
            x, y, rotation = int(x) - 80, int(y) + 6, int(rotation) + 4
        elif b == 130:
            x, y, rotation = int(x) - 72, int(y) - 12, int(rotation) + 4
        elif b == 131:
            x, y, rotation = int(x) - 77, int(y) + 8, int(rotation) + 2
        elif b == 132:
            x, y, rotation = int(x) - 73, int(y) + 3, int(rotation) + 2
        elif b == 133:
            x, y, rotation = int(x) - 70, int(y) + 3, int(rotation) + 4
        elif b == 134:
            x, rotation = int(x) - 73, int(rotation) + 4
        elif b == 135:
            x, y, rotation = int(x) - 63, int(y) - 3, int(rotation) + 358
        elif b == 136:
            x, y, rotation = int(x) - 20, int(y) + 1, int(rotation) + 3
            xs = '20'
        elif b == 137:
            x, y, rotation = int(x) - 74, int(y) - 14, int(rotation) + 3
        elif b == 138:
            x, y, rotation = int(x) - 70, int(y) - 2, int(rotation) + 3
        elif b == 139:
            x, y, rotation = int(x) - 54, int(y) + 4, int(rotation) + 3
            xs = '-40'
        elif b == 140:
            x, y, rotation = int(x) - 72, int(y) + 5, int(rotation) + 3
        elif b == 141:
            x, y = int(x) - 63, int(y) + 5
        elif b == 142:
            x, y, rotation = int(x) - 68, int(y) + 1, int(rotation) + 357
        elif b == 143:
            x, y = int(x) - 66, int(y) + 14
        elif b == 144:
            x, y, rotation = int(x) - 64, int(y) - 3, int(rotation) + 4
        elif b == 145:
            x, y, rotation = int(x) - 72, int(y) + 5, int(rotation) + 6
        elif b == 146:
            x, y, rotation = int(x) - 66, int(y) + 9, int(rotation) + 3
            xs = '-40'
        elif b == 147:
            x, y, rotation = int(x) - 51, int(y) - 4, int(rotation) + 3
        elif b == 148:
            x, y, rotation = int(x) - 61, int(y) - 16, int(rotation) + 3
        elif b == 149:
            x, y, rotation = int(x) - 72, int(y) + 11, int(rotation) + 3
        elif b == 150:
            x, y, rotation = int(x) - 65, int(y) + 12, int(rotation) + 4
        elif b == 151:
            x = int(x) - 62
        elif b == 152:
            x, y = int(x) - 45, int(y) - 6
        elif b == 153:
            x, y = int(x) - 52, int(y) - 16
        elif b == 154:
            x, y, rotation = int(x) - 76, int(y) - 5, int(rotation) + 6
        elif b == 155:
            x, y = int(x) - 93, int(y) - 2
        elif b == 156:
            x, y, rotation = int(x) - 78, int(y) - 1, int(rotation) + 10
        elif b == 157:
            x, y, rotation = int(x) - 84, int(y) - 3, int(rotation) + 2
        elif b == 158:
            x, y, rotation = int(x) - 83, int(y) + 10, int(rotation) + 2
        elif b == 159:
            x, y, rotation = int(x) - 79, int(y) - 2, int(rotation) + 2
        elif b == 160:
            x, y, rotation = int(x) - 73, int(y) + 7, int(rotation) + 7
        elif b == 161:
            x, y, rotation = int(x) - 66, int(y) + 36, int(rotation) + 3
        elif b == 162:
            x, y, rotation = int(x) - 72, int(y) - 2, int(rotation) + 3
        elif b == 163:
            x, y, rotation = int(x) - 70, int(y) - 9, int(rotation) + 2
        elif b == 164:
            x, y, rotation = int(x) - 71, int(y) + 2, int(rotation) + 2
            xs = '-40'
        elif b == 165:
            x, y, rotation = int(x) - 73, int(y) + 13, int(rotation) + 2
        elif b == 166:
            x, y, rotation = int(x) - 76, int(y) + 6, int(rotation) + 2
            xs = '-40'
        elif b in [167, 168]:
            x, y, rotation = int(x) - 79, int(y) + 7, int(rotation) + 2
        elif b == 169:
            x, y, rotation = int(x) - 82, int(y) - 10, int(rotation) + 2
        elif b == 170:
            x, y, rotation = int(x) - 72, int(y) - 8, int(rotation) + 2
        elif b == 171:
            x, y, rotation = int(x) - 80, int(y) + 8, int(rotation) + 2
        elif b == 172:
            x, y, rotation = int(x) - 78, int(y) + 3, int(rotation) + 2
        elif b == 173:
            x, y, rotation = int(x) - 77, int(y) + 5, int(rotation) + 2
        elif b == 174:
            x, y, rotation = int(x) - 89, int(y) - 9, int(rotation) + 2
        elif b == 175:
            x, y, rotation = int(x) - 68, int(y) + 10, int(rotation) + 2
            xs = '-40'
        elif b == 176:
            x, y = int(x) + 9, int(y) + 17
            xs = '24'
        elif b == 177:
            x = int(x) - 72
        elif b == 178:
            x, y = int(x) - 81, int(y) - 15
        elif b == 179:
            x, y = int(x) - 72, int(y) + 3
        elif b == 180:
            x, y = int(x) - 82, int(y) + 1
        elif b in [181, 182, 183]:
            x, y = int(x) - 78, int(y) + 1
        elif b == 184:
            x, y = int(x) - 86, int(y) - 3
        elif b == 185:
            x, y = int(x) - 83, int(y) - 1
        elif b == 186:
            x, y = int(x) - 74, int(y) - 7
        elif b in [187, 201, 202]:
            x = int(x) - 75
        elif b == 188:
            x, y = int(x) - 71, int(y) - 1
            xs = '-40'
        elif b == 189:
            x, y, rotation = int(x) - 72, int(y) + 11
        elif b == 191:
            x, y, rotation = int(x) - 59, int(y) - 9, int(rotation) + 9
        elif b == 192:
            x, y = int(x) - 77, int(y) - 2
        elif b == 193:
            x, y, rotation = int(x) - 83, int(y) - 12, int(rotation) + 4
        elif b == 194:
            x, y, rotation = int(x) - 82, int(y) - 5, int(rotation) + 4
        elif b == 195:
            x, y, rotation = int(x) - 75, int(y) - 8, int(rotation) + 4
        elif b == 196:
            x, y, rotation = int(x) - 76, int(y) - 25, int(rotation) + 4
        elif b == 197:
            x, y, rotation = int(x) - 88, int(y) - 8, int(rotation) + 4
        elif b == 198:
            x, y, rotation = int(x) - 80, int(y) - 10, int(rotation) + 4
        elif b == 199:
            x, y = int(x) - 78, int(y) - 12
        elif b == 200:
            x, y = int(x) - 80, int(y) - 3
        elif b == 203:
            x, y, rotation = int(x) - 80, int(y) - 6, int(rotation) + 5
        elif b == 204:
            x, y, rotation = int(x) - 68, int(y) - 5, int(rotation) + 3
        elif b == 205:
            x, y, rotation = int(x) - 73, int(y) - 3, int(rotation) + 3
        elif b == 206:
            x, y, rotation = int(x) - 71, int(y) + 9
        elif b == 207:
            x, y = int(x) - 75, int(y) - 6
        elif b == 208:
            x, y = int(x) - 51, int(y) - 9
            xs = '-40'
        elif b == 209:
            x, y, rotation = int(x) - 78, int(y) - 12, int(rotation) + 2
        elif b == 210:
            x, y, rotation = int(x) - 74, int(y) + 2, int(rotation) + 2
        elif b == 211:
            x, y, rotation = int(x) - 53, int(y) - 42, int(rotation) + 8
        elif b == 212:
            x, y, rotation = int(x) - 16, int(y) - 36, int(rotation) + 352
            xs = '-40'
        elif b == 213:
            x, y = int(x) - 82, int(y) - 10
        elif b == 214:
            x, y = int(x) - 62, int(y) - 6
        elif b == 215:
            x, y, rotation = int(x) + 9, int(y) - 20, int(rotation) + 25
            xs = '6'
        elif b == 216:
            x, y, rotation = int(x) - 66, int(y) - 8, int(rotation) + 4
            xs = '-40'
        elif b in [217, 218]:
            x, y, rotation = int(x) - 83, int(y) - 20, int(rotation) + 4
            xs = '-40'
        elif b == 219:
            x, y, rotation = int(x) - 76, int(y) - 1, int(rotation) + 4
            xs = '-40'
        elif b == 220:
            x, y = int(x) - 3, int(y) - 78
            xs = '-40'
        elif b == 221:
            x, y, rotation = int(x) - 78, int(y) + 1
            xs = '-40'
        elif b == 222:
            x, y, rotation = int(x) - 52, int(y) - 18, int(rotation) + 354
            xs = '-40'
        elif b == 223:
            x, y, rotation = int(x) - 70, int(y) - 8
            xs = '-40'
        elif b == 224:
            x, y, rotation = int(x) - 42, int(y) - 20, int(rotation) + 354
        elif b == 225:
            x, y, rotation = int(x) - 76, int(y) - 23, int(rotation) + 5
        elif b == 226:
            x, y = int(x) - 93, int(y) - 34
        elif b == 227:
            x, y, rotation = int(x) - 77, int(y) + 4, int(rotation) + 358
        elif b == 228:
            x = int(x) - 73
            xs = '-40'
        elif b in [229, 230]:
            x, y = int(x) - 80, int(y) - 13
        elif b == 231:
            x, y = int(x) - 70, int(y) - 7
        elif b == 232:
            x, y = int(x) - 83, int(y) - 16
        elif b == 233:
            x, y, rotation = int(x) - 100, int(y) - 27, int(rotation) + 4
        elif b == 234:
            x, y = int(x) - 56, int(y) - 19
        elif b == 235:
            x, y = int(x) - 23, int(y) - 1
        elif b == 236:
            x, y = int(x) - 81, int(y) - 4
        elif b == 237:
            x, y, rotation = int(x) - 70, int(y) + 3, int(rotation) + 6
            xs = '-40'
        elif b == 238:
            x, y, rotation = int(x) - 70, int(y) - 7, int(rotation) + 3
        elif b == 239:
            x, y, rotation = int(x) - 70, int(y) - 3, int(rotation) + 3
        elif b == 240:
            x, y = int(x) - 59, int(y) - 7
        elif b == 241:
            x, y = int(x) - 83, int(y) - 13
        elif b == 242:
            x, y = int(x) - 83, int(y) - 8
        elif b == 243:
            x, y, rotation = int(x) - 56, int(y) - 57, int(rotation) + 26
        elif b == 244:
            x, y, rotation = int(x) - 66, int(y) - 25, int(rotation) + 8
        elif b == 245:
            x, y, rotation = int(x) - 76, int(y) - 12, int(rotation) + 3
        elif b == 246:
            x, y, rotation = int(x) - 30, int(y) - 34, int(rotation) + 7
            xs, ys = '20', '12'
        elif b == 247:
            x, y, rotation = int(x) - 70, int(y) - 14, int(rotation) + 3
        elif b == 248:
            x, rotat, xs = int(x) - 68, int(rotation) + 3, '-40'
        elif b == 249:
            x, y, rotation = int(x) - 53, int(y) - 12, int(rotation) + 359
            xs = '-40'
        elif b == 250:
            x, y, rotation = int(x) - 65, int(y) - 6, int(rotation) + 359
            xs = '-40'
        elif b == 251:
            x, y, rotation = int(x) - 69, int(y) - 19, int(rotation) + 1
        elif b == 252:
            x, y, rotation = int(x) - 81, int(y) - 26, int(rotation) + 2
        elif b == 253:
            x, y, rotation = int(x) - 68, int(y) - 10, int(rotation) + 2
            xs = '-40'
        elif b == 254:
            x, y, rotation = int(x) - 66, int(y) - 11, int(rotation) + 357
            xs = '-40'
        elif b == 255:
            x, y, rotation = int(x) - 65, int(y) + 9, int(rotation) + 5
            xs = '-40'
        elif b == 256:
            x, y, rotation = int(x) - 70, int(y) - 20, int(rotation) + 5
            xs = '-40'
        elif b == 257:
            x, y, rotation = int(x) - 72, int(y) - 4, int(rotation) + 5
            xs = '-40'
        elif b == 258:
            x, y, rotation = int(x) - 68, int(y) + 5, int(rotation) + 6
            xs = '-40'
        elif b == 261:
            x, y = int(x) - 66, int(y) + 3
        elif b == 262:
            x, y, rotation = int(x) - 990, int(y) - 5, int(rotation) + 2
        elif b == 263:
            x, y, rotation = int(x) - 79, int(y) - 7, int(rotation) + 2
        elif b == 264:
            x, y, rotation = int(x) - 81, int(y) - 3, int(rotation) + 2
        elif b in [265, 267, 270, 273, 274, 276, 280, 281, 282, 283, 284, 285, 286,
            287, 288, 289, 290, 292, 293, 294, 295, 313, 317, 322, 328]:
            z = 0
        elif b == 266:
            z = 18
            x, y, rotation = int(x) + 32, int(y) + 32, int(rotation) + 77
            xs, ys = '16', '13'
        elif b == 268:
            z = 51
            x, y, rotation = int(x) - 9, int(y) + 32, int(rotation) + 334
            xs, ys = '-15', '18'
        elif b == 269:
            z = 26
            x, y, rotation = int(x) + 46, int(y) - 43, int(rotation) + 43
            xs, ys = '5', '10'
        elif b == 271:
            z = 51
            x, y, rotation = int(x) + 37, int(y) + 26, int(rotation) + 273
            xs, ys = '-18', '18'
        elif b == 272:
            z = 57
        elif b == 275:
            z = 34
            x, y, rotation = int(x) - 50, int(y) + 1, int(rotation) + 16
            xs, ys = '14', '11'
        elif b == 277:
            z = 51
            x, y, rotation = int(x) + 19, int(y) + 16, int(rotation) + 274
            xs, ys = '-14', '7'
        elif b == 278:
            z = 51
            x, y, rotation = int(x) + 39, int(y) + 14, int(rotation) + 31
            xs, ys = '16', '14'
        elif b == 279:
            z = 24
            x, y, rotation = int(x) + 11, int(y) + 38, int(rotation) + 19
            xs, ys = '18', '18'
        elif b == 291:
            z = 51
            x, y, rotation = int(x) + 60, int(y) + 15, int(rotation) + 244
            xs, ys = '-18', '18'
        elif b == 296:
            x, y, rotation = int(x) - 72, int(y) - 16, int(rotation) + 2
        elif b == 297:
            x, y, rotation = int(x) - 83, int(y) + 3, int(rotation) + 2
        elif b == 298:
            x, y, rotation = int(x) - 72, int(y) - 5, int(rotation) + 2
        elif b == 300:
            x, y, rotation = int(x) - 80, int(y) + 9, int(rotation) + 2
        elif b in [301, 302, 303]:
            x, y, rotation = int(x) - 76, int(y) + 4, int(rotation) + 2
        elif b == 304:
            x, y, rotation = int(x) - 76, int(y) + 9, int(rotation) + 349
        elif b == 305:
            x, y = int(x) - 84, int(y) + 2
        elif b == 306:
            x, y, rotation = int(x) - 79, int(y) - 9, int(rotation) + 8
        elif b == 307:
            x, y = int(x) - 94, int(y) - 3
        elif b == 308:
            x, rotation = int(x) - 88, int(rotation) + 3
        elif b == 309:
            x, y, rotation = int(x) + 13, int(y) + 3, int(rotation) + 318
            xs = '20'
        elif b == 310:
            x, y, rotation = int(x) - 82, int(y) - 3, int(rotation) + 5
        elif b == 311:
            x, y = int(x) - 82, int(y) - 5
        elif b == 312:
            x, y, rotation = int(x) - 82, int(y) - 6, int(rotation) + 6
        elif b == 314:
            x = int(x) - 81
        elif b == 315:
            x, y = int(x) - 65, int(y) + 11
        elif b == 316:
            x, y, rotation = int(x) - 58, int(y) + 7, int(rotation) + 3
        elif b in [318, 319, 323, 321]:
            x, y, rotation = int(x) - 74, int(y) + 1, int(rotation) + 5
        elif b == 320:
            x, y, rotation = int(x) - 82, int(y) - 11, int(rotation) + 5
        elif b == 323:
            x, y, rotation = int(x) - 76, int(y) - 4, int(rotation) + 5
        elif b in [324, 325]:
            x, y = int(x) - 70, int(y) + 6
        elif b == 326:
            x, y, rotation = int(x) - 45, int(y) - 11, int(rotation) + 10
        elif b == 327:
            x, y, rotation = int(x) - 55, int(y) - 5, int(rotation) + 3
        elif b == 329:
            x, y = int(x) - 86, int(y) - 6
        elif b == 330:
            x, xs = int(x) - 67, '-40'
        elif b == 331:
            x, y = int(x) - 80, int(y) + 8
        elif b == 332:
            x = int(x) - 77
        elif b == 333:
            x, y, rotation = int(x) - 73, int(y) - 1, int(rotation) + 4
        elif b == 334:
            x, y, rotation = int(x) - 67, int(y) - 3, int(rotation) + 4
        elif b in [335, 336]:
            x, y, rotation = int(x) - 76, int(y) + 1, int(rotation) + 4
        elif b == 337:
            x, y, rotation = int(x) - 59, int(y) - 10, int(rotation) + 4
        elif b == 338:
            x, y, rotation = int(x) - 58, int(y) - 6, int(rotation) + 7

    elif int(a) == 4:
        m = {
            **{val: 26 for val in [1, 8, 10, 11, 14, 22, 25, 27, 34, 35, 36, 38,
                42, 45, 58, 64, 67, 70, 74, 80, 86, 87, 90, 91, 97, 102, 103,
                106, 110, 115, 116, 117, 129, 130, 131, 138, 142, 150, 153, 154,
                161, 162, 163, 167, 168, 169, 173, 174, 177, 178, 179, 182, 183,
                191, 202, 212, 217, 218, 225, 262, 269, 309, 331, 338]},
            **{val: 32 for val in [2, 3, 7, 13, 15, 17, 19, 23, 24, 39, 44, 55,
                82, 94, 99, 100, 113, 144, 189, 198, 201, 214, 324, 337]},
            **{val: 51 for val in [5, 6, 16, 21, 30, 31, 33, 43, 46, 47, 48, 49,
                52, 53, 54, 57, 60, 61, 63, 65, 68, 69, 72, 73, 76, 79, 81, 92,
                95, 101, 111, 112, 117, 119, 122, 126, 127, 128, 135, 136, 139,
                140, 147, 159, 160, 165, 170, 180, 181, 190, 200, 204, 209, 215,
                219, 221, 228, 229, 231, 233, 234, 235, 236, 238, 256, 257, 258,
                263, 268, 271, 277, 278, 291, 296, 297, 298, 328, 329]},
            **{val: 38 for val in [12, 29, 40, 230]},
            **{val: 21 for val in [20, 75, 216]},
            **{val: 24 for val in [50, 51, 184, 213, 232, 255, 279]},
            **{val: 3 for val in [59, 85, 141, 151, 333]},
            **{val: 34 for val in [62, 275, 323]},
            **{val: 18 for val in [66, 71, 84, 105, 109, 172, 199, 227, 332]},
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
            x, y = int(x) + 58, int(y) - 75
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
        elif b == 266:
            x, y, rotation = int(x) + 32, int(y) + 32, int(rotation) + 77
            xs, ys = '16', '13'
        elif b == 268:
            x, y, rotation = int(x) - 9, int(y) + 32, int(rotation) + 334
            xs, ys = '-15', '18'
        elif b == 269:
            x, y, rotation = int(x) + 46, int(y) - 43, int(rotation) + 43
            xs, ys = '5', '10'
        elif b == 271:
            x, y, rotation = int(x) + 37, int(y) + 26, int(rotation) + 273
            xs, ys = '-18', '18'
        elif b == 275:
            x, y, rotation = int(x) - 50, int(y) + 1, int(rotation) + 16
            xs, ys = '14', '11'
        elif b == 277:
            x, y, rotation = int(x) + 19, int(y) + 16, int(rotation) + 274
            xs, ys = '-14', '7'
        elif b == 278:
            x, y, rotation = int(x) + 39, int(y) + 14, int(rotation) + 31
            xs, ys = '16', '14'
        elif b == 279:
            x, y, rotation = int(x) + 11, int(y) + 38, int(rotation) + 19
            xs, ys = '18', '18'
        elif b == 291:
            x, y, rotation = int(x) + 60, int(y) + 15, int(rotation) + 244
            xs, ys = '-18', '18'
        elif b == 296:
            x, y, rotation = int(x) + 61, int(y) + 25, int(rotation) + 266
            xs, ys = '-17', '11'
        elif b == 297:
            x, y, rotation = int(x) - 2, int(y) + 30, int(rotation) + 286
            xs, ys = '-12', '6'
        elif b == 298:
            x, y, rotation = int(x) - 3, int(y) + 20, int(rotation) + 259
            xs, ys = '-11', '-9'
        elif b == 309:
            l = [
            (lambda xc, yc, rotat: (int(x) + 56, int(y) - 3, int(rotation) + 180), '4', '8'),
            (lambda xc, yc, rotat: (int(x) + 59, int(y) - 49, int(rotation) + 123), '3', '4')
            ]
            xyrotat, xs, ys = choice(l)
            x, y, rotation = xyrotat
        elif b == 323:
            x, y, rotation = int(x) + 45, int(y) - 1, int(rotation) + 356
            xs, ys = '12', '12'
        elif b == 324:
            x, y, rotation = int(x) + 56, int(y) + 77, int(rotation) + 356
            xs, ys = '4', '-20'
        elif b == 327:
            x, y = int(x) + 14, int(y) + 6
        elif b == 328:
            x, y, rotation = int(x) + 27, int(y) + 18, int(rotation) + 288
            xs, ys = '-15', '24'
        elif b == 329:
            x, y, rotation = int(x) + 13, int(y) + 28, int(rotation) + 292
            xs = '-18'
        elif b == 331:
            x, y, rotation = int(x) + 54, int(y) + 15, int(rotation) + 10
            xs, ys = '10', '14'
        elif b == 332:
            x, y, rotation = int(x) + 4, int(y) + 4, int(rotation) + 76
            xs, ys = '21', '11'
        elif b == 333:
            x, y, rotation = int(x) + 64, int(y) + 32, int(rotation) + 36
            xs, ys = '14', '24'
        elif b == 334:
            x, y, rotation = int(x) - 41, int(y) + 36, int(rotation) + 258
            xs, ys = '-20', '22'
        elif b == 337:
            x, y, rotation = int(x) + 75, int(y) - 2, int(rotation) + 6
        elif b == 338:
            x, y, rotation = int(x) + 39, int(y) + 27, int(rotation) + 14
            xs, ys = '9', '12'

    elif int(a) == 5:
        m = {
        **{val: 60 for val in [1, 2, 4, 5, 12, 13, 14, 26, 27, 34, 37, 79, 83,
            84, 85, 88, 101, 106, 111, 116, 118, 121, 141, 142, 144, 149, 150,
            151, 161, 172, 175, 181, 189, 191, 202, 211, 213, 216, 217, 218,
            225, 233, 234]}, # Barre
        **{val: 32 for val in [3, 6, 7, 9, 10, 11, 15, 16, 18, 19, 20, 24, 25,
            31, 33, 35, 38, 39, 42, 43, 44, 46, 47, 48, 50, 51, 52, 54, 55, 57,
            58, 59, 61, 63, 65, 67, 68, 70, 71, 72, 73, 75, 76, 77, 81, 82, 86,
            89, 91, 92, 93, 94, 96, 97, 98, 99, 100, 103, 104, 105, 107, 108,
            109, 110, 112, 113, 115, 117, 119, 120, 122, 124, 126, 127, 128,
            129, 130, 131, 132, 133, 136, 137, 138, 140, 145, 148, 152, 153,
            154, 157, 159, 160, 165, 166, 167, 168, 170, 171, 173, 174, 179,
            183, 184, 185, 187, 188, 190, 192, 193, 194, 195, 201, 203, 204,
            205, 206, 207, 209, 210, 215, 221, 226, 228, 229, 231, 232, 241,
            242, 245, 246, 247, 250, 253, 254, 256, 257, 258, 263, 264, 296,
            297, 298, 300, 302, 303, 304, 306, 307, 308, 310, 311, 312, 313,
            317, 318, 319, 320, 325, 328, 329, 332, 333, 337]},
        **{val: 24 for val in [17, 21, 22, 23, 29, 30, 32, 40, 45, 49, 60, 62,
            64, 74, 78, 80, 87, 90, 95, 102, 114, 123, 125, 134, 139, 143, 155,
            156, 158, 163, 164, 169, 176, 177, 178, 180, 182, 186, 196, 197,
            198, 199, 200, 208, 214, 220, 223, 227, 230, 235, 239, 243, 248,
            249, 255, 261, 262, 279, 314, 316, 324, 327, 331]}, # Amande épaisse
        **{val: 34 for val in [28, 36, 41, 53, 56, 66, 69, 135, 146, 147, 162,
        238, 244, 251, 275, 301, 305, 309, 315, 323]}, # Double larme
        **{val: 18 for val in [212, 219, 222, 266]}, # Balle
        **{val: 51 for val in [268, 271, 277, 278, 291]}, # Ver
        **{val: 26 for val in [269]}, # Amande fine
        **{val: 57 for val in [272]} # Suite de quadrilatères
        }

        z = m.get(b, 0)

        if b == 1:
            x, y, rotation = int(x) + 54, int(rotation) + 266
            ys = '40'
        elif b == 2:
            x, y, rotation = int(x) + 56, int(rotation) + 259
            ys = '40'
        elif b == 3:
            x, y, rotation = int(x) + 12, int(y) + 44, int(rotation) + 34
            ys = '40'
        elif b == 4:
            x, y, rotation = int(x) + 55, int(y) + 4, int(rotation) + 9
            ys = '40'
        elif b == 5:
            x, rotation = int(x) + 46, int(rotation) + 270
            ys = '40'
        elif b == 6:
            x, y, rotation = int(x) + 41, int(y) + 42, int(rotation) + 13
            ys = '40'
        elif b == 7:
            x, y, rotation = int(x) + 40, int(y) + 24, int(rotation) + 5
            ys = '40'
        elif b == 8:
            x, y, rotation = int(x) + 34, int(y) + 39, int(rotation) + 20
            ys = '40'
        elif b == 9:
            x, y, rotation = int(x) + 95, int(y) + 21, int(rotation) + 353
            xs, ys = '20', '40'
        elif b == 10:
            x, y, rotation = int(x) + 24, int(y) - 10, int(rotation) + 356
        elif b == 11:
            x, y, rotation = int(x) + 40,  int(y) + 6, int(rotation) + 11
            ys = '40'
        elif b == 12:
            x, y, rotation = int(x) + 49, int(y) + 5, int(rotation) + 270
            ys = '40'
        elif b == 13:
            x, y, rotation = int(x) + 51, int(y) + 5, int(rotation) + 271
            ys = '40'
        elif b == 14:
            x, y, rotation = int(x) + 54, int(y) + 5, int(rotation) + 270
            ys = '40'
        elif b == 15:
            x, rotation = int(x) + 11, int(rotation) + 26
            xs, ys = '37', '40'
        elif b == 16:
            x, y, rotation = int(x) + 64, int(y) + 6, int(rotation) + 332
            xs, ys = '-21', '36'
        elif b == 17:
            x, y, rotation = int(x) + 33, int(y) + 18, int(rotation) + 330
            ys = '23'
        elif b == 18:
            x, rotation = int(x) + 30, int(rotation) + 61
            xs, ys = '40', '21'
        elif b == 19:
            x, y, rotation = int(x) + 33, int(y) + 22, int(rotation) + 9
            xs, ys = '22', '40'
        elif b == 20:
            x, y, rotation = int(x) + 29, int(y) + 20, int(rotation) + 38
            xs, ys = '24', '26'
        elif b == 21:
            x, y, rotation = int(x) + 15, int(y) + 49, int(rotation) + 34
            xs, ys = '17', '40'
        elif b == 22:
            x, y, rotation = int(x) + 36, int(y) + 12, int(rotation) + 350
        elif b == 23:
            x, y = int(x) + 40, int(y) - 23
        elif b == 24:
            x, y, rotation = int(x) + 69, int(y) - 6, int(rotation) + 340
            xs, ys = '-31', '29'
        elif b == 25:
            x, y, rotation = int(x) + 32, int(y) - 10, int(rotation) + 5
        elif b == 26:
            x, y, rotation = int(x) + 62, int(y) + 35, int(rotation) + 260
            ys = '40'
        elif b == 27:
            x, y, rotation = int(x) + 51, int(y) + 26, int(rotation) + 260
            xs = '40'
        elif b == 28:
            x, y, rotation = int(x) - 84, int(y) + 51, int(rotation) + 332
            xs, ys = '40', '40'
        elif b == 29:
            x, y, rotation = int(x) + 37, int(y) + 2, int(rotation) + 317
            ys = '32'
        elif b == 30:
            x, y, rotation = int(x) + 35, int(y) + 28, int(rotation) + 40
            ys = '23'
        elif b == 31:
            x, y, rotation = int(x) + 17, int(y) - 14, int(rotation) + 58
            xs, ys = '40', '17'
        elif b == 32:
            x, y, rotation = int(x) + 36, int(y) + 27, int(rotation) + 9
            ys = '32'
        elif b == 33:
            x, y, rotation = int(x) + 29, int(y) + 8, int(rotation) + 29
            xs, ys = '34', '40'
        elif b == 34:
            x, y, rotation = int(x) + 55, int(y) + 26, int(rotation) + 270
            ys = '40'
        elif b == 35:
            x, y, rotation = int(x) + 38, int(y) + 43, int(rotation) + 336
            xs, ys = '17', '-30'
        elif b == 36:
            x, y, rotation = int(x) - 36, int(y) + 45, int(rotation) + 358
            xs, ys = '29', '-26'
        elif b == 37:
            x, rotation = int(x) + 54, int(rotation) + 350
            ys = '40'
        elif b == 38:
            x, y, rotation = int(x) + 30, int(y) + 23, int(rotation) + 53
            xs = '25'
        elif b == 39:
            x, y, rotation = int(x) + 28, int(y) + 23, int(rotation) + 53
            xs, ys = '3', '-9'
        elif b == 40:
            x, y, rotation = int(x) + 37, int(y) + 20, int(rotation) + 7
        elif b == 41:
            x, y, rotation = int(x) + 6, int(y) + 176, int(rotation) + 3
            ys = '-34'
        elif b == 42:
            x, y, rotation = int(x) + 34, int(y) + 17, int(rotation) + 46
            xs, ys = '35', '23'
        elif b == 43:
            x, y, rotation = int(x) + 27, int(y) + 65, int(rotation) + 50
            xs, ys = '40', '34'
        elif b == 44:
            x, y, rotation = int(x) + 36, int(y) + 65, int(rotation) + 42
            xs, ys = '40', '34'
        elif b == 45:
            x, y, rotation = int(x) + 22, int(y) - 26, int(rotation) + 315
        elif b == 46:
            x, y, rotation = int(x) + 34, int(y) + 11, int(rotation) + 61
            xs, ys = '33', '18'
        elif b == 47:
            x, y, rotation = int(x) + 25, int(y) - 17, int(rotation) + 43
            xs, ys = '40', '18'
        elif b == 48:
            x, y, rotation = int(x) + 40, int(y) - 4, int(rotation) + 33
            xs, ys = '40', '40'
        elif b == 49:
            x, y, rotation = int(x) + 33, int(y) - 8, int(rotation) + 347
        elif b == 50:
            x, y, rotation = int(x) + 41, int(y) - 2, int(rotation) + 41
            xs = '40'
        elif b == 51:
            x, y, rotation = int(x) + 39, int(y) - 2, int(rotation) + 43
            xs, ys = '40', '35'
        elif b == 52:
            x, y, rotation = int(x) + 36, int(y) - 2, int(rotation) + 35
            xs, ys = '40', '35'
        elif b == 53:
            x, y, rotation = int(x) - 49, int(y) + 76, int(rotation) + 335
            xs, ys = '40', '36'
        elif b == 54:
            x, y, rotation = int(x) + 33, int(y) + 14, int(rotation) + 45
            xs = '32'
        elif b == 55:
            x, y, rotation = int(x) + 34, int(y) + 14, int(rotation) + 45
            xs = '32'
        elif b == 56:
            x, y, rotation = int(x) - 56, int(y) + 31, int(rotation) + 341
            xs, ys = '40', '33'
        elif b == 57:
            x, y, rotation = int(x) + 29, int(y) + 18, int(rotation) + 54
            xs, ys = '40', '19'
        elif b == 58:
            x, y, rotation = int(x) + 32, int(y) + 18, int(rotation) + 54
            xs, ys = '40', '19'
        elif b == 59:
            x, y, rotation = int(x) + 50, int(y) + 18, int(rotation) + 54
            xs, ys = '40', '19'
        elif b == 60:
            x, y, rotation = int(x) + 48, int(y) + 24, int(rotation) + 336
            ys = '27'
        elif b == 61:
            x, y, rotation = int(x) + 57, int(y) + 2, int(rotation) + 25
            xs, ys = '40', '40'
        elif b == 62:
            x, rotation = int(x) + 26, int(rotation) + 321
        elif b == 63:
            x, y, rotation = int(x) + 11, int(y) + 42, int(rotation) + 47
            xs, ys = '23', '37'
        elif b == 64:
            x, y, rotation = int(x) + 45, int(y) + 10, int(rotation) + 325
        elif b == 65:
            x, y, rotation = int(x) + 24, int(y) - 11, int(rotation) + 31
        elif b == 66:
            x, y, rotation = int(x) - 18, int(y) + 62, int(rotation) + 180
            xs, ys = '25', '23'
        elif b == 67:
            x, y, rotation = int(x) + 26, int(y) + 12, int(rotation) + 34
        elif b == 68:
            x, y, rotation = int(x) + 32, int(y) + 18, int(rotation) + 36
            xs = '28'
        elif b == 69:
            x, y, rotation = int(x) - 56, int(y) + 39, int(rotation) + 201
            xs, ys = '40', '40'
        elif b == 70:
            x, y, rotation = int(x) + 64, int(y) - 14, int(rotation) + 325
            xs = '-20'
        elif b == 71:
            x, y, rotation = int(x) + 38, int(y) + 2, int(rotation) + 55
            xs = '40'
        elif b == 72:
            x, y, rotation = int(x) + 31, int(y) + 15, int(rotation) + 42
            ys = '16'
        elif b == 73:
            x, y, rotation = int(x) + 28, int(y) + 50, int(rotation) + 35
            xs, ys = '22', '40'
        elif b == 74:
            x, y, rotation = int(x) + 60, int(y) - 4, int(rotation) + 337
            xs, ys = '29', '31'
        elif b == 75:
            x, y, rotation = int(x) + 24, int(y) + 16, int(rotation) + 55
            xs, ys = '39', '19'
        elif b == 76:
            x, y, rotation = int(x) + 26, int(y) - 2, int(rotation) + 29
        elif b == 77:
            x, y, rotation = int(x) + 45, int(y) + 22, int(rotation) + 19
            ys = '26'
        elif b == 78:
            x, y, rotation = int(x) + 32, int(y) + 16, int(rotation) + 322
        elif b == 79:
            x, y, rotation = int(x) + 31, int(y) + 26, int(rotation) + 100
            ys = '40'
        elif b == 80:
            x, y, rotation = int(x) + 41, int(y) - 4, int(rotation) + 339
        elif b == 81:
            x, y, rotation = int(x) + 21, int(y) + 25, int(rotation) + 63
            ys = '23'
        elif b == 82:
            x, y, rotation = int(x) + 28, int(y) + 8, int(rotation) + 35
        elif b == 83:
            x, y, rotation = int(x) + 55, int(y) + 25, int(rotation) + 270
            ys = '40'
        elif b == 84:
            x, y, rotation = int(x) + 70, int(y) + 25, int(rotation) + 268
            ys = '40'
        elif b == 85:
            x, y, rotation = int(x) + 56, int(y) + 32, int(rotation) + 270
            ys = '40'
        elif b == 86:
            x, y, rotation = int(x) + 29, int(y) + 10, int(rotation) + 38
            xs = '28'
        elif b == 87:
            x, rotation = int(x) + 43, int(rotation) + 339
        elif b == 88:
            x, y, rotation = int(x) + 71, int(rotation) + 268
            ys = '40'
        elif b == 89:
            x, y, rotation = int(x) + 31, int(y) - 15, int(rotation) + 358
            ys = '40'
        elif b == 90:
            x, rotation = int(x) + 75, int(rotation) + 290
        elif b == 91:
            x, y, rotation = int(x) + 17, int(y) + 12, int(rotation) + 50
            xs = '40'
        elif b == 92:
            x, y, rotation = int(x) + 29, int(y) + 19, int(rotation) + 33
        elif b == 93:
            x, y, rotation = int(x) + 18, int(y) + 5, int(rotation) + 75
        elif b == 94:
            x, y, rotation = int(x) + 37, int(y) + 26, int(rotation) + 45
        elif b == 95:
            x, y, rotation = int(x) + 64, int(y) - 22, int(rotation) + 312
        elif b == 96:
            x, y, rotation = int(x) + 43, int(y) - 3, int(rotation) + 62
            xs, ys = '40', '24'
        elif b == 97:
            x, y, rotation = int(x) + 31, int(y) + 3, int(rotation) + 51
        elif b == 98:
            x, y, rotation = int(x) + 45, int(y) + 7, int(rotation) + 64
            xs, ys = '40', '21'
        elif b == 99:
            x, y, rotation = int(x) + 38, int(y) + 10, int(rotation) + 47
            xs = '27'
        elif b == 100:
            x, y, rotation = int(x) + 24, int(y) - 22, int(rotation) + 335
        elif b == 101:
            x, y, rotation = int(x) + 82, int(y) + 21, int(rotation) + 65
        elif b == 102:
            x, y, rotation = int(x) + 18, int(y) - 13, int(rotation) + 316
            xs, ys = '16', '19'
        elif b == 103:
            x, y, rotation = int(x) + 29, int(y) + 26, int(rotation) + 35
        elif b == 104:
            x, y, rotation = int(x) + 37, int(y) + 26, int(rotation) + 35
        elif b == 105:
            x, y, rotation = int(x) + 55, int(y) + 37, int(rotation) + 42
            xs, ys = '40', '22'
        elif b == 106:
            x, y, rotation = int(x) + 72, int(y) + 25, int(rotation) + 270
            ys = '40'
        elif b == 107:
            x, y, rotation = int(x) + 48, int(y) + 68, int(rotation) + 160
            xs, ys = '-23', '40'
        elif b == 108:
            x, y, rotation = int(x) + 61, int(y) - 25, int(rotation) + 341
        elif b == 109:
            x, y, rotation = int(x) + 32, int(y) + 23, int(rotation) + 33
        elif b == 110:
            x, y, rotation = int(x) + 56, int(y) + 23, int(rotation) + 35
        elif b == 111:
            x, y, rotation = int(x) + 68, int(y) + 36, int(rotation) + 296
            ys = '40'
        elif b == 112:
            x, y, rotation = int(x) + 53, int(y) + 21, int(rotation) + 54
            xs = '40'
        elif b == 113:
            x, y, rotation = int(x) + 38, int(y) + 1, int(rotation) + 31
            xs = '24'
        elif b == 114:
            x, y, rotation = int(x) - 63, int(y) - 18, int(rotation) + 358
        elif b == 115:
            x, rotation = int(x) - 42, int(rotation) + 340
            xs = '-20'
        elif b == 116:
            x, y, rotation = int(x) + 60, int(y) + 30, int(rotation) + 266
            ys = '40'
        elif b == 117:
            x, y, rotation = int(x) + 21, int(y) - 21, int(rotation) + 51
            xs = '29'
        elif b == 118:
            x, y, rotation = int(x) + 66, int(rotation) + 278
            ys = '25'
        elif b == 119:
            x, y, rotation = int(x) + 59, int(y) + 12, int(rotation) + 35
        elif b == 120:
            x, y, rotation = int(x) + 50, int(y) - 6, int(rotation) + 9
        elif b == 121:
            x, y, rotation = int(x) + 64, int(rotation) + 265
            ys = '40'
        elif b == 122:
            x, y, rotation = int(x) - 19, int(y) - 10, int(rotation) + 319
            xs = '-15'
        elif b == 123:
            x, y, rotation = int(x) - 21, int(y) + 17, int(rotation) + 77
            xs, ys = '33', '16'
        elif b == 124:
            x, y, rotation = int(x) + 30, int(y) + 42, int(rotation) + 46
            xs, ys = '40', '30'
        elif b == 125:
            x, rotation = int(x) + 75, int(rotation) + 340
            xs, ys = '36', '40'
        elif b == 126:
            x, y, rotation = int(x) + 43, int(y) + 10, int(rotation) + 6
            ys = '29'
        elif b == 127:
            x, y, rotation = int(x) + 49, int(y) + 1, int(rotation) + 2
        elif b == 128:
            x, y, rotation = int(x) + 45, int(y) - 24, int(rotation) + 11
        elif b == 129:
            x, y, rotation = int(x) + 48, int(y) + 3, int(rotation) + 31
            ys = '10'
        elif b == 130:
            x, y, rotation = int(x) + 39, int(y) + 34, int(rotation) + 24
            xs, ys = '26', '40'
        elif b == 131:
            x, y, rotation = int(x) + 34, int(y) - 18, int(rotation) + 19
        elif b == 132:
            x, y = int(x) + 36, int(y) - 18
        elif b == 133:
            x, y, rotation = int(x) + 42, int(y) - 16, int(rotation) + 26
        elif b == 134:
            x, y = int(x) + 55, int(y) - 6
        elif b == 135:
            x, y, rotation = int(x) - 50, int(y) + 3, int(rotation) + 2
            xs, ys = '34', '24'
        elif b == 136:
            x, y, rotation = int(x) + 32, int(y) + 16, int(rotation) + 54
        elif b == 137:
            x, y, rotation = int(x) + 63, int(y) - 3, int(rotation) + 16
        elif b == 138:
            x, y, rotation = int(x) + 42, int(y) - 25, int(rotation) + 16
        elif b == 139:
            x, y, rotation = int(x) + 49, int(y) + 6, int(rotation) + 349
        elif b == 140:
            x, y, rotation = int(x) + 39, int(y) + 14, int(rotation) + 32
        elif b == 141:
            x, y, rotation = int(x) + 50, int(y) - 1, int(rotation) + 263
            ys = '40'
        elif b == 142:
            x, y, rotation = int(x) + 54, int(y) - 1, int(rotation) + 267
            ys = '40'
        elif b == 143:
            x, y, rotation = int(x) + 63, int(y) + 22, int(rotation) + 34
        elif b == 144:
            x, rotation = int(x) + 54, int(rotation) + 273
            ys = '40'
        elif b == 145:
            x, y, rotation = int(x) + 41, int(y) + 12, int(rotation) + 50
        elif b == 146:
            x, y, rotation = int(x) - 9, int(y) + 55, int(rotation) + 377
            xs, ys = '24', '-16'
        elif b == 147:
            x, y, rotation = int(x) + 2, int(y) + 43, int(rotation) + 336
            ys = '-33'
        elif b == 148:
            x, y, rotation = int(x) + 83, int(y) - 25, int(rotation) + 252
        elif b == 149:
            x, y, rotation = int(x) + 63, int(y) + 8, int(rotation) + 270
        elif b == 150:
            x, y, rotation = int(x) + 58, int(y) + 16, int(rotation) + 268
            ys = '40'
        elif b == 151:
            x, y, rotation = int(x) + 57, int(y) - 12, int(rotation) + 260
            ys = '26'
        elif b == 152:
            x, y, rotation = int(x) + 57, int(y) + 15, int(rotation) + 23
        elif b == 153:
            x, y, rotation = int(x) + 57, int(y) + 15, int(rotation) + 15
        elif b == 154:
            x, y, rotation = int(x) + 27, int(y) - 8, int(rotation) + 21
            xs = '24'
        elif b == 155:
            x, y, rotation = int(x) + 22, int(y) - 10, int(rotation) + 343
        elif b == 156:
            x, y, rotation = int(x) + 55, int(y) - 20, int(rotation) + 354
        elif b == 157:
            x, y, rotation = int(x) + 32, int(y) + 21, int(rotation) + 66
        elif b == 158:
            x, y = int(x) + 42, int(y) - 14
        elif b == 159:
            x, y, rotation = int(x) + 42, int(y) + 7, int(rotation) + 21
            ys = '23'
        elif b == 160:
            x, y, rotation = int(x) + 63, int(y) + 40, int(rotation) + 15
            xs, ys = '22', '34'
        elif b == 161:
            x, rotation = int(x) + 54, int(rotation) + 267
            ys = '40'
        elif b == 162:
            x, y, rotation = int(x) - 43, int(y) + 11, int(rotation) + 190
            xs, ys = '29', '22'
        elif b == 163:
            x, y, rotation = int(x) + 53, int(y) + 7, int(rotation) + 353
        elif b == 164:
            x, y, rotation = int(x) + 22, int(y) - 8, int(rotation) + 328
        elif b == 165:
            x, y, rotation = int(x) + 45, int(y) + 25, int(rotation) + 37
        elif b == 166:
            x, y, rotation = int(x) + 47, int(y) + 22, int(rotation) + 23
        elif b == 167:
            x, y, rotation = int(x) + 62, int(y) - 18, int(rotation) + 240
        elif b == 168:
            x, y, rotation = int(x) + 25, int(y) + 35, int(rotation) + 54
            xs = '23'
        elif b == 169:
            x, y, rotation = int(x) + 35, int(y) + 27, int(rotation) + 11
            ys = '26'
        elif b == 170:
            x, y, rotation = int(x) + 38, int(y) + 23, int(rotation) + 7
            xs, ys = '29', '31'
        elif b == 171:
            x, y, rotation = int(x) + 31, int(y) + 11, int(rotation) + 35
        elif b == 172:
            x, y, rotation = int(x) + 50, int(y) - 10, int(rotation) + 274
            ys = '40'
        elif b == 173:
            x, y, rotation = int(x) + 37, int(y) + 1, int(rotation) + 30
        elif b == 174:
            x, y, rotation = int(x) + 15, int(y) + 26, int(rotation) + 52
            xs, ys = '29', '25'
        elif b == 175:
            x, y, rotation = int(x) + 54, int(y) + 10, int(rotation) + 275
            ys = '40'
        elif b == 176:
            x, y = int(x) + 50, int(y) - 20
        elif b == 177:
            x, y, rotation = int(x) + 40, int(y) - 4, int(rotation) + 330
        elif b == 178:
            x, y, rotation = int(x) + 43, int(y) - 4, int(rotation) + 16
        elif b == 179:
            x, y, rotation = int(x) + 39, int(y) - 10, int(rotation) + 3
            ys = '16'
        elif b == 180:
            x, y = int(x) + 47, int(y) - 27
        elif b == 181:
            x, y, rotation = int(x) + 61, int(y) + 11, int(rotation) + 286
            ys = '40'
        elif b == 182:
            x, y, rotation = int(x) + 46, int(y) + 28, int(rotation) + 350
            xs, ys = '17', '40'
        elif b == 183:
            x, y, rotation = int(x) + 36, int(y) + 12, int(rotation) + 51
            xs = '26'
        elif b == 184:
            x, y, rotation = int(x) + 31, int(y) + 16, int(rotation) + 39
            xs = '24'
        elif b == 185:
            x, y, rotation = int(x) + 38, int(y) + 16, int(rotation) + 25
        elif b == 186:
            x, y, rotation = int(x) + 49, int(y) + 12, int(rotation) + 348
            ys = '21'
        elif b == 187:
            x, y, rotation = int(x) + 23, int(y) + 32, int(rotation) + 40
            xs, ys = '24', '33'
        elif b == 188:
            x, y, rotation = int(x) + 39, int(y) + 12, int(rotation) + 20
        elif b == 189:
            x, y, rotation = int(x) + 47, int(y) + 63, int(rotation) + 298
            ys = '40'
        elif b == 190:
            x, y, rotation = int(x) + 28, int(y) + 12, int(rotation) + 60
        elif b == 191:
            x, y, rotation = int(x) + 49, int(y) + 26, int(rotation) + 287
            ys = '40'
        elif b == 192:
            x, y, rotation = int(x) + 27, int(y) + 15, int(rotation) + 52
            xs, ys = '23', '21'
        elif b == 193:
            x, y, rotation = int(x) + 65, int(y) + 12, int(rotation) + 26
        elif b == 194:
            x, y, rotation = int(x) + 32, int(y) + 22, int(rotation) + 47
            xs = '23'
        elif b == 195:
            x, y, rotation = int(x) + 32, int(y) + 28, int(rotation) + 58
            xs = '23'
        elif b == 196:
            x, y = int(x) + 50, int(y) - 1
        elif b == 197:
            x, y, rotation = int(x) + 28, int(y) - 24, int(rotation) + 339
        elif b == 198:
            x, y = int(x) + 45, int(y) - 5
        elif b == 199:
            x, y, rotation = int(x) + 49, int(y) - 13, int(rotation) + 341
            ys = '24'
        elif b == 200:
            x, y, rotation = int(x) + 24, int(y) + 19, int(rotation) + 328
        elif b == 201:
            x, y, rotation = int(x) + 40, int(y) - 10, int(rotation) + 65
            xs = '33'
        elif b == 202:
            x, y, rotation = int(x) + 49, int(y) + 25, int(rotation) + 50
            ys = '40'
        elif b == 203:
            x, y, rotation = int(x) + 7, int(y) + 1, int(rotation) + 62
            xs = '34'
        elif b == 204:
            x, y, rotation = int(x) + 45, int(y) + 45, int(rotation) + 208
            xs, ys = '26', '36'
        elif b == 205:
            x, y, rotation = int(x) + 29, int(y) + 39, int(rotation) + 27
            xs, ys = '23', '39'
        elif b == 206:
            x, y, rotation = int(x) + 43, int(y) + 15, int(rotation) + 17
            xs = '28'
        elif b == 207:
            x, y, rotation = int(x) + 40, int(y) + 32, int(rotation) + 55
            xs = '26'
        elif b == 208:
            x, y, rotation = int(x) + 45, int(y) - 54, int(rotation) + 299
        elif b == 209:
            x, y, rotation = int(x) + 57, int(y) + 10, int(rotation) + 3
            xs = '21'
        elif b == 210:
            x, y, rotation = int(x) + 35, int(y) + 5, int(rotation) + 355
            xs = '28'
        elif b == 211:
            x, y, rotation = int(x) + 47, int(y) - 10, int(rotation) + 287
        elif b == 212:
            x, y = int(x) + 83, int(y) - 35
            xs, ys = '12', '23'
        elif b == 213:
            x, y, rotation = int(x) + 64, int(y) + 38, int(rotation) + 267
            ys = '40'
        elif b == 214:
            x, y, rotation = int(x) + 27, int(y) - 37, int(rotation) + 293
        elif b == 215:
            x, y, rotation = int(x) + 34, int(y) + 17, int(rotation) + 30
            ys = '27'
        elif b == 216:
            x, y, rotation = int(x) + 58, int(y) + 35, int(rotation) + 270
            ys = '40'
        elif b == 217 or b == 218:
            x, y, rotation = int(x) + 45, int(y) + 35, int(rotation) + 270
            ys = '40'
        elif b == 219:
            x, y, rotation = int(x) + 30, int(y) + 19, int(rotation) + 26
        elif b == 220:
            x, y = int(x) + 32, int(y) + 22
        elif b == 221:
            x, y, rotation = int(x) + 30, int(y) + 22, int(rotation) + 66
            xs = '31'
        elif b == 222:
            x, y, rotation = int(x) + 51, int(y) - 25, int(rotation) + 12
        elif b == 223:
            x, y, rotation = int(x) + 27, int(y) - 1, int(rotation) + 331
        elif b == 225:
            x, y, rotation = int(x) + 75, int(y) + 25, int(rotation) + 270
            ys = '40'
        elif b == 226:
            x, y, rotation = int(x) + 27, int(y) - 42, int(rotation) + 15
            xs, ys = '21', '28'
        elif b == 227:
            x = int(x) + 40
        elif b == 228:
            x, y, rotation = int(x) + 33, int(y) + 13, int(rotation) + 33
        elif b == 229:
            x, y, rotation = int(x) + 33, int(y) - 1, int(rotation) + 76
            xs, ys = '40', '17'
        elif b == 230:
            x, y = int(x) + 37, int(y) - 15
        elif b == 231:
            x, y, rotation = int(x) + 48, int(y) + 4, int(rotation) + 38
        elif b == 232:
            x, y, rotation = int(x) + 44, int(y) - 2, int(rotation) + 8
            ys = '23'
        elif b == 233:
            x, y, rotation = int(x) + 18, int(y) + 20, int(rotation) + 297
            ys = '40'
        elif b == 234:
            x, y, rotation = int(x) + 67, int(y) + 23, int(rotation) + 261
            ys = '40'
        elif b == 235:
            x, y, rotation = int(x) + 40, int(y) - 68, int(rotation) + 337
        elif b == 236:
            x, y, rotation = int(x) + 53, int(y) + 30, int(rotation) + 299
            ys = '40'
        elif b == 238:
            x, y, rotation = int(x) - 24, int(y) + 44, int(rotation) + 341
            xs, ys = '31', '-15'
        elif b == 239:
            x, y, rotation = int(x) + 51, int(y) - 3, int(rotation) + 348
            ys = '30'
        elif b == 241:
            x, rotation = int(x) + 35, int(rotation) + 21
        elif b == 242:
            x, y, rotation = int(x) + 42, int(y) + 22, int(rotation) + 48
            xs = '22'
        elif b == 243:
            x, y, rotation = int(x) + 37, int(y) + 8, int(rotation) + 16
            ys = '29'
        elif b == 244:
            x, y, rotation = int(x) - 36, int(y) - 5, int(rotation) + 350
            xs, ys = '30', '23'
        elif b == 245:
            x, y, rotation = int(x) + 29, int(y) + 24, int(rotation) + 78
            xs, ys = '30', '37'
        elif b == 246:
            x, y, rotation = int(x) + 43, int(y) - 21, int(rotation) + 13
            xs, ys = '36', '21'
        elif b == 247:
            x, y, rotation = int(x) + 40, int(y) - 11, int(rotation) + 34
            xs, ys = '36', '21'
        elif b == 248:
            x, y, rotation = int(x) + 34, int(y) - 10, int(rotation) + 296
        elif b == 249:
            x, y, rotation = int(x) + 39, int(y) - 22, int(rotation) + 337
        elif b == 250:
            x, y, rotation = int(x) + 35, int(y) + 11, int(rotation) + 30
        elif b == 251:
            x, y, rotation = int(x) - 74, int(y) + 15, int(rotation) + 358
            xs, ys = '-40', '38'
        elif b == 252:
            x, y, rotation = int(x) + 41, int(y) - 8, int(rotation) + 355
        elif b == 253:
            x, y, rotation = int(x) + 55, int(y) + 1, int(rotation) + 8
        elif b == 254:
            x, y, rotation = int(x) + 48, int(y) - 49, int(rotation) + 36
            xs = '28'
        elif b == 255:
            x = int(x) + 44
        elif b == 256:
            x, y, rotation = int(x) + 33, int(y) - 20, int(rotation) + 36
            xs = '31'
        elif b == 257:
            x, y, rotation = int(x) + 18, int(y) + 4, int(rotation) + 63
            xs = '21'
        elif b == 258:
            x, y, rotation = int(x) + 36, int(y) + 17, int(rotation) + 53
        elif b == 261:
            x, y, rotation = int(x) + 56, int(y) - 23, int(rotation) + 335
        elif b == 262:
            x, y, rotation = int(x) + 15, int(y) - 20, int(rotation) + 313
        elif b == 263:
            x, y, rotation = int(x) + 31, int(y) + 4, int(rotation) + 65
            xs, ys = '29', '19'
        elif b == 264:
            x, y, rotation = int(x) + 30, int(y) - 9, int(rotation) + 60
        elif b == 266:
            x, y, rotation = int(x) + 32, int(y) + 32, int(rotation) + 77
            xs, ys = '16', '13'
        elif b == 268:
            x, y, rotation = int(x) - 9, int(y) + 32, int(rotation) + 334
            xs, ys = '-15', '18'
        elif b == 269:
            x, y, rotation = int(x) + 46, int(y) - 43, int(rotation) + 43
            xs, ys = '5', '10'
        elif b == 271:
            x, y, rotation = int(x) + 37, int(y) + 26, int(rotation) + 273
            xs, ys = '-18', '18'
        elif b == 275:
            x, y, rotation = int(x) - 50, int(y) + 1, int(rotation) + 16
            xs, ys = '14', '11'
        elif b == 277:
            x, y, rotation = int(x) + 19, int(y) + 16, int(rotation) + 274
            xs, ys = '-14', '7'
        elif b == 278:
            x, y, rotation = int(x) + 39, int(y) + 14, int(rotation) + 31
            xs, ys = '16', '14'
        elif b == 279:
            x, y, rotation = int(x) + 11, int(y) + 38, int(rotation) + 19
            xs, ys = '18', '18'
        elif b == 291:
            x, y, rotation = int(x) + 60, int(y) + 15, int(rotation) + 244
            xs, ys = '-18', '18'
        elif b == 296:
            x, y, rotation = int(x) + 28, int(y) - 11, int(rotation) + 76
            xs, ys = '35', '29'
        elif b == 297:
            x, y, rotation = int(x) + 18, int(y) + 26, int(rotation) + 56
        elif b == 298:
            x, y, rotation = int(x) + 35, int(y) + 18, int(rotation) + 67
            xs = '40'
        elif b == 300:
            x, y, rotation = int(x) + 25, int(y) + 21, int(rotation) + 53
            xs = '25'
        elif b == 301:
            x, y, rotation = int(x) - 75, int(y) - 30, int(rotation) + 26
            xs, ys = '40', '-20'
        elif b == 302:
            x, y, rotation = int(x) + 29, int(y) + 47, int(rotation) + 58
            xs = '40'
        elif b == 303:
            x, y, rotation = int(x) + 9, int(y) + 73, int(rotation) + 189
            xs, ys = '-26', '40'
        elif b == 304:
            x, y, rotation = int(x) + 31, int(y) + 20, int(rotation) + 20
        elif b == 305:
            x, y, rotation = int(x) - 42, int(y) + 70, int(rotation) + 356
            xs, ys = '29', '-24'
        elif b == 306:
            x, y, rotation = int(x) + 18, int(y) + 21, int(rotation) + 37
        elif b == 307:
            x, y, rotation = int(x) + 10, int(y) - 9, int(rotation) + 56
        elif b == 308:
            x, y, rotation = int(x) + 14, int(y) + 21, int(rotation) + 51
        elif b == 309:
            x, y, rotation = int(x) + 54, int(y) + 24, int(rotation) + 260
            xs, ys = '30', '19'
        elif b == 310:
            x, y, rotation = int(x) + 24, int(y) + 10, int(rotation) + 27
            xs, ys = '25', '29'
        elif b == 311:
            x, y, rotation = int(x) + 18, int(y) + 8, int(rotation) + 53
            rotat = fix_rotation(rotation, lg)
        elif b == 312:
            x, y, rotation = int(x) + 36, int(y) + 17, int(rotation) + 67
            ys = '13'
        elif b == 313:
            x, y, rotation = int(x) + 37, int(y) - 19, int(rotation) + 246
        elif b == 314:
            x, y, rotation = int(x) + 45, int(y) - 15, int(rotation) + 341
            ys = '21'
        elif b == 315:
            x, y, rotation = int(x) - 69, int(y) + 63, int(rotation) + 20
            xs, ys = '-37', '-36'
        elif b == 316:
            x, y, rotation = int(x) + 56, int(y) + 2, int(rotation) + 331
        elif b == 317:
            x, y, rotation = int(x) + 27, int(y) + 27, int(rotation) + 48
            xs = '31'
        elif b == 318:
            x, y, rotation = int(x) + 35, int(y) + 24, int(rotation) + 32
        elif b == 319:
            x, y, rotation = int(x) + 31, int(y) + 19, int(rotation) + 32
        elif b == 320:
            x, y, rotation = int(x) + 19, int(y) + 12, int(rotation) + 46
        elif b == 323:
            x, y, rotation = int(x) - 17, int(y) + 37, int(rotation) + 10
            xs, ys = '-24', '-21'
        elif b == 324:
            x, y, rotation = int(x) + 32, int(y) + 25, int(rotation) + 5
            xs, ys = '21', '35'
        elif b == 325:
            x, y, rotation = int(x) + 36, int(y) + 1, int(rotation) + 35
            xs, ys = '24', '15'
        elif b == 327:
            x, y, rotation = int(x) + 66, int(y) - 16, int(rotation) + 339
        elif b == 328:
            x, y, rotation = int(x) + 33, int(y) + 2, int(rotation) + 32
            xs = '32'
        elif b == 329:
            x, y, rotation = int(x) + 38, int(y) + 5, int(rotation) + 55
            xs = '37'
        elif b == 331:
            x, y, rotation = int(x) + 37, int(y) + 31, int(rotation) + 351
            ys = '23'
        elif b == 332:
            x, y, rotation = int(x) + 37, int(y) + 15, int(rotation) + 42
            xs = '30'
        elif b == 333:
            x, y, rotation = int(x) + 28, int(y) + 14, int(rotation) + 66
            xs, ys = '39', '18'
        elif b == 337:
            x, y, rotation = int(x) + 29, int(y) + 24, int(rotation) + 41

    rotat = fix_rotation(rotation, lg)

    try:
        return str(z), str(x), str(y), rotat, xs, ys, xskew, yskew, base
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_front_highlight, e))
