### ----------------------------------------------------------------------- ###
                            ### Importations ###
### ----------------------------------------------------------------------- ###

    # Importations de modules internes
from app.services.gc_gl2.fct_fix import *
from app.services.docjson import lb

    # Importation de module externe
from random import choice

### ----------------------------------------------------------------------- ###
                ### Fonctions de convertion pour le haut ###
### ----------------------------------------------------------------------- ###

def fix_shirt(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire la valeur du haut GC dans GL2.
    Args:
        a: valeur du haut GC.
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.

    Returns:
        tuple: liste des caractéristiques du haut en GL2.
    """

    a = int(a)
    x2, y2, rotation2 = '0', '0', '0'
    xs2, ys2 = '20', '20'
    xskew2, yskew2 = '0', '0'
    base1 = base2 = data_gc.get('main_shirt')
    trim1 = trim2 = data_gc.get('sub_shirt')
    line1 = line2 = data_gc.get('outline_shirt')
    opacity1 = opacity2 = '1'
    shade1 = shade2 = '020202'

    if 1 <= a <= 5:
        z1, z2 = choice([a, a + 5]), 1
    if 6 <= a <= 10:
        z1, z2 = a, 0
    if a == 11:
        z1, z2 = a, 2
    if a in [12, 13, 14, 15]:
        z1, z2 = a, 0
    if a == 16:
        z1, z2 = a, 3
    if a == 17:
        z1, z2 = a, 4
    if a == 18:
        z1, z2 = a - 1, 5
    if a in [19, 21, 22, 23, 25, 26, 28, 29, 30, 59] or 33 <= a <= 47 or 50 <= a <= 57:
        z1, z2 = a - 1, 0
    if a == 20:
        z1, z2 = a - 1, 6
    if a == 24:
        z1, z2 = a - 1, 7
    if a == 27:
        z1, z2 = a - 1, 8
    if a == 31:
        z1, z2 = a - 1, 9
    if a == 32:
        z1, z2 = a - 1, 10
    if a == 48:
        z1, z2 = a - 1, 11
    if a == 49:
        z1, z2 = a - 1, 12
    if a == 58:
        z1, z2 = a - 1, 13
    if a == 60:
        z1, z2 = a - 1, 14
    if a in [61, 62]:
        z1, z2 = a - 1, 0
    if a in [64, 116, 118, 124]:
        z1, z2 = a - 2, 0
    if a == 65:
        z1, z2 = a - 2, 15
    if 66 <= a <= 114:
        z1, z2 = a - 2, 0
    if a == 115:
        z1, z2 = a - 2, 16
    if a == 117:
        z1, z2 = a - 2, 17
    if a == 119:
        z1, z2 = a - 2, 18
    if a == 120:
        z1, z2 = a - 2, 19
    if a == 121:
        z1, z2 = a - 2, 20
        x2 = '1'
    if a == 122:
        z1, z2 = a - 2, 21
        x2 = '1'
    if a == 123:
        z1, z2 = a - 2, 22
        x2 = '1'
    if a == 125:
        z1, z2 = a - 2, 23

    if a in [1, 2, 55, 61]:
        trim1 = data_gc.get('main_shirt')
    if a in [36, 42]:
        base1 = data_gc.get('sub_shirt')
        trim1 = data_gc.get('main_shirt')
    if a == 48:
        trim2 = data_gc.get('main_shirt')
    if a == 55:
        base1 = '425778'
        trim1 = data_gc.get('main_shirt')
    if a == 119:
        trim2 = '020202'

    try:
        return (str(z1), str(z2), x2, y2, rotation2, xs2, ys2, xskew2, yskew2, base1, base2, trim1, 
            trim2, shade1, shade2, line1, line2, opacity1, opacity2
        )
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_shirt")} {e}")

def fix_jacket(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire la valeur de la veste GC dans GL2.
    Args: 
        a: valeur de la veste GC.
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: liste des caractéristiques de la veste en GL2.
    """
    a = int(a)
    x2, y2, rotation2 = '0', '0', '0'
    xs2, ys2 = '20', '20'
    xskew2, yskew2 = '0', '0'
    base1 = base2 = data_gc.get('main_jacket')
    trim1 = trim2 = data_gc.get('sub_jacket')
    line1 = line2 = data_gc.get('outline_jacket')
    opacity1 = opacity2 = '1'
    shade1 = shade2 = '020202'

    if a == 0:
        z1, z2 = 0, 0
    if a in [1, 2, 3, 4]:
        z1, z2 = 1, a
    if 5 <= a <= 10:
        z1, z2 = a - 4, 0
    if a in [11, 12, 13, 14]:
        z1, z2 = 7, a - 10
    if 15 <= a <= 35 or 37 <= a <= 43 or a == 45 or 50 <= a <= 58:
        z1, z2 = a - 8, 0
    if a == 36:
        z1, z2 = 28, 5
    if a == 44:
        z1, z2 = 36, 6
    if 46 <= a <= 49:
        z1, z2 = a - 8, a - 39
    if a == 59:
        z1, z2 = a - 8, 11
    if 60 <= a:
        z1, z2 = a - 8, 0

    if a in [1, 2, 3, 4]:
        trim1 = data_gc.get('main_jacket')
    if a == 41:
        trim1 = '020202'
    if a == 48:
        trim2 = data_gc.get('outline_jacket')
    if a == 61:
        trim1 = fix_trim1_jacket61(base1, lg)

    try:
        return (str(z1), str(z2), x2, y2, rotation2, xs2, ys2, xskew2, yskew2, base1, base2, 
            trim1, trim2, shade1, shade2, line1, line2, opacity1, opacity2
        )
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_jacket")} {e}")

def fix_sleeve(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire la valeur du manche (droit) GC dans GL2.
    Args:
        a: côté du manche ("sleeves" ou "r_sleeve") GC.
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: liste des caractéristiques du manche (droit) en GL2.
    """
    if a == 'sleeves':
        b = int(data_gc.get('sleeves'))
    else:
        b = int(data_gc.get('r_sleeve'))

    base = data_gc.get('main_' + a)
    trim = data_gc.get('sub_' + a)
    line = data_gc.get('outline_' + a)
    opacity = '1'
    shade = '020202'

    z = b

    if b in [3, 56, 58, 103]:
        trim = data_gc.get('main_' + a)
    if b == 76:
        base = 'A19159'
    if b == 97:
        base = data_gc.get('main_' + a)
    if b == 98:
        trim = '020202'

    try:
        return str(z), base, trim, shade, line, opacity
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_sleeve")} {e}")

def fix_glove(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire la valeur du gant (droit) GC dans GL2.
    Args:
        a: côté du gant ("gloves" ou "r_glove") GC.
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: liste des caractéristiques du gant (droit) en GL2.
    """

    dico_gloves = { 
        0: 0, 1: 8, 2: 4, 3: 5, 4: 1, 5: 6, 6: 2, 7: 5, 8: 1, 9: 7, 10: 3, 
        11: 0, 12: 4, 13: 8, 14: 8, 15: 8, 16: 4, 17: 8
    }

    if a == 'gloves':
        b = data_gc.get('gloves')
    else:
        b = data_gc.get('r_glove')

    #print("Type de gant:", a)
    #print("Valeur du gant GC:", b)

    base = data_gc.get('main_' + a)
    #print("Code HEX de base du gant (droit) GL2:", base)
    trim = data_gc.get('sub_' + a)
    #print("Code HEX de trim initial du gant (droit) GL2:", trim)
    line = data_gc.get('outline_' + a)
    opacity = '1'
    shade = '020202'

    z = dico_gloves.get(int(b))

    if int(b) in [2, 4, 6, 7, 8, 10, 12]:
        trim = base

    #print("Code HEX de trim final du gant (droit) GL2:", trim)

    try:
        return str(z), base, trim, shade, line, opacity
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_glove")} {e}")

def fix_wrist(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire la valeur de l'accessoire du poignet
    (droit) GC dans GL2.
    Args:
        a: côté de l'accessoire du poignet ("wrists" ou "r_wrist") GC.
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: liste des caractéristiques de l'accessoire du poignet (droit) en GL2.
    """
    if a == 'wrists':
        c = 'gloves'
        b = data_gc.get('wrists')

    else:
        c = 'r_glove'
        b = data_gc.get('r_wrist')

    z = b
    x, y, rotation = '0', '0', '0'
    xs, ys = '20', '20'
    xskew, yskew = '0', '0'
    base = data_gc.get('main_' + a)
    trim = data_gc.get('sub_' + a)
    line = data_gc.get('outline_' + a)
    opacity = '1'
    shade = '020202'

    if b == 0:
        if data_gc.get(c) in [1, 2]:
            z = 4
            base = data_gc.get('sub_' + c)
        elif data_gc.get(c) in [12, 16]:
            z = 1
            base = trim = data_gc.get('sub_' + c)
        else:
            z = 0

    try:
        return str(z), x, y, rotation, xs, ys, xskew, yskew, base, trim, shade, line, opacity
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_wrist")} {e}")

def fix_shoulder(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire la valeur de l'accessoire de l'épaule
    (droite) GC dans GL2.
    Args:
        a: côté de l'accessoire de l'épaule ("shoulders" ou "r_shoulder") GC.
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: liste des caractéristiques de l'accessoire de l'épaule (droite) en GL2.
    """
    if a == 'shoulders':
        b = data_gc.get('shoulders')
    else:
        b = data_gc.get('r_shoulder')

    z = b

    x, y, rotation = '0', '0', '0'
    xs, ys = '20', '20'
    xskew, yskew = '0', '0'
    base = data_gc.get('main_' + a)
    trim = data_gc.get('sub_' + a)
    line = data_gc.get('outline_' + a)
    opacity = '1'
    shade = '020202'

    if b == 2:
        base = data_gc.get('sub_' + a)
        trim = data_gc.get('main_' + a)
    if b == 17:
        line = data_gc.get('main_' + a)

    try:
        return str(z), x, y, rotation, xs, ys, xskew, yskew, base, trim, shade, line, opacity
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_shoulder")} {e}")
        
