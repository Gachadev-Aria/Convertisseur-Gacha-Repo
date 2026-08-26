### ----------------------------------------------------------------------- ###
                            ### Importations ###
### ----------------------------------------------------------------------- ###

    # Importations de modules internes
from app.services.gc_gl2.fct_fix import *
from app.services.docjson import lb

    # Importation de module externe
from random import choice

### ----------------------------------------------------------------------- ###
                ### Fonctions de convertion pour le bas ###
### ----------------------------------------------------------------------- ###

def fix_pants(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire la valeur du pantalon (du côté droit) GC
    dans GL2.
    Args:
        a: côté du pantalon GC ("pants" ou "r_pants").
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur du pantalon (coté droit) GL2 et ses caractéristiques.
    """
    if a == 'pants':
        b = int(data_gc.get('pants'))
        base = data_gc.get('main_pants')
        trim = data_gc.get('sub_pants')
        line = data_gc.get('outline_pants')
    else:
        b = int(data_gc.get('r_pants'))
        base = data_gc.get('main_r_pants')
        trim = data_gc.get('sub_r_pants')
        line = data_gc.get('outline_r_pants')

    opacity = '1'
    shade = '020202'

    z = b

    if b in [10, 12]:
        trim = '020202'
    if b == 14:
        trim = data_gc.get('main_' + a)
    if b == 29:
        trim = '26252C'

    try:
        return str(z), base, trim, shade, line, opacity
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_pants")} {e}")

def fix_sock(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire la valeur de la chaussette (droite) GC
    dans GL2.
    Args:
        a: type de chaussette GC ("socks" ou "r_sock").
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de la chaussette (droite) GL2 et ses caractéristiques.
    """
    if a == 'socks':
        b = int(data_gc.get('socks'))
        base = data_gc.get('main_socks')
        trim = data_gc.get('sub_socks')
        line = data_gc.get('outline_socks')
    else:
        b = int(data_gc.get('r_sock'))
        base = data_gc.get('main_r_sock')
        trim = data_gc.get('sub_r_sock')
        line = data_gc.get('outline_r_sock')

    opacity = '1'
    shade = '020202'

    z = b

    if b == 123:
        base = choice(['FFA29D', 'FFCC9D', 'FFF39D', 'D5EBAB', 'AAEBE5', 'D2ABEA'])

    try:
        return str(z), base, trim, shade, line, opacity
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_sock")} {e}")

def fix_shoe(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire la valeur de la chaussure (droite) GC
    dans GL2.
    Args:
        a: type de chaussure GC ("shoes" ou "r_shoe").
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de la chaussure (droite) GL2 et ses caractéristiques.
    """
    if a == 'shoes':
        b = int(data_gc.get('shoes'))
    else:
        b = int(data_gc.get('r_shoe'))

    x, y, rotation = '0', '0', '0'
    xs, ys = '20', '20'
    xskew, yskew = '0', '0'
    base = data_gc.get('main_' + a)
    trim = data_gc.get('sub_' + a)
    line = data_gc.get('outline_' + a)
    opacity = '1'
    shade = '020202'

    z = b

    if b in [32, 33, 35, 45, 48, 53, 58]:
        trim = data_gc.get('main_' + a)
        base = data_gc.get('sub_' + a)
    if b == 66:
        trim = '26252C'

    try:
        return str(z), x, y, rotation, xs, ys, xskew, yskew, base, trim, shade, line, opacity
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_shoe")} {e}")

def fix_belt_skirt(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire la valeur de la ceinture/jupe (de devant
    ou de derrière) GC dans GL2.
    Args:
        a: type de ceinture/jupe ('front' ou 'behind') GC.
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de la ceinture/jupe (de devant ou de derrière) GL2 et ses
            caractéristiques.
    """
    if a == 'front':
        c = 'belt_skirt1'
        b = int(data_gc.get('belt_skirt1'))
    else:
        c = 'belt_skirt2'
        b = int(data_gc.get('belt_skirt2'))

    x, y, rotation = '0', '0', '0'
    xs, ys = '20', '20'
    xskew, yskew = '0', '0'
    base = data_gc.get('main_' + c)
    trim = data_gc.get('sub_' + c)
    line = data_gc.get('outline_' + c)
    opacity = '1'
    shade = '020202'

    if b == 0:
        z = 0
    if b in [1, 2]:
        z = b + 2
    if b == 3:
        z = 2
    if b == 4:
        z = 1
    if 5 <= b:
        z = b

    if b in [63, 73, 90]:
        base = data_gc.get('sub_' + c)
        trim = data_gc.get('main_' + c)

    try:
        return str(z), x, y, rotation, xs, ys, xskew, yskew, base, trim, shade, line, opacity
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_belt_skirt")} {e}")

def fix_thigh_acc(lg: str) -> tuple:
    """
    Fonction permettant de donner les valeurs de l'accessoire de cuisse (droite
    et gauche) par défault dans GL2.
    Args:lg: langue du siteweb.
    Returns:
        tuple: valeur de l'accessoire de cuisse (droite et gauche) GL2 et ses caractéristiques.
    """
    z1 = z2 = '0'
    x1, y1, rotation1 = '0', '0', '0'
    x2, y2, rotation2 = '0', '0', '0'
    xs1, ys1 = '20', '20'
    xs2, ys2 = '20', '20'
    xskew1, yskew1 = '0', '0'
    xskew2, yskew2 = '0', '0'
    base1 = trim1 = line1 = shade1 = 'FFFFFF'
    base2 = trim2 = line2 = shade2 = 'FFFFFF'
    opacity1 = opacity2 = '1'

    try:
        return (z1, z2, x1, x2, y1, y2, rotation1, rotation2, xs1, xs2, ys1, ys2,
            xskew1, xskew2, yskew1, yskew2, base1, base2, trim1, trim2, shade1,
            shade2, line1, line2, opacity1, opacity2
        )
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_thigh_acc")} {e}")

def fix_foot_acc(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire la valeur de l'accessoire de genou (droit
    ou gauche) GC dans GL2.
    Args:
        a: type d'accessoire de genou ('knee' ou 'r_knee') GC.
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Return:
        tuple: valeur de l'accessoire de pied (droit ou gauche) GL2 et ses
            caractéristiques.
    """
    if a == 'knees':
        b = int(data_gc.get('knees'))
    else:
        b = int(data_gc.get('r_knee'))

    z = b

    x, y, rotation = '0', '0', '0'
    xs, ys = '20', '20'
    xskew, yskew = '0', '0'
    base = data_gc.get('main_' + a)
    trim = data_gc.get('sub_' + a)
    line = data_gc.get('outline_' + a)
    opacity = '1'
    shade = '020202'

    if a == 17:
        base = choice(['FFFA9A', 'FF9B4B', 'F9514A'])

    try:
        return str(z), x, y, rotation, xs, ys, xskew, yskew, base, trim, shade, line, opacity
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_foot_acc")} {e}")
