### ----------------------------------------------------------------------- ###
                        ### Importations de fonctions ###
### ----------------------------------------------------------------------- ###

from app.services import erreur_fct
from app.services.gc_gn.fct_fix import fix_xs_ys

### ----------------------------------------------------------------------- ###
                ### Fonctions de convertion pour la tête ###
### ----------------------------------------------------------------------- ###

###     Hair

def fix_front_hair(data_gc: dict, lg: str) -> tuple:
    """
    Récupére, transcrit les cheveux de devant GC/GP dans GN et ses caractérstiques.
    Args:
        data_gc: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur des cheveux de devant GN avec caractéristiques.
    """
    z = data_gc.get("front_hair")
    x = data_gc.get("x_front_hair")
    y = data_gc.get("y_front_hair")
    xs = fix_xs_ys(data_gc.get("xs_front_hair"), lg)
    ys = fix_xs_ys(data_gc.get("ys_front_hair"), lg)
    rotat1 = 0
    rotat2 = data_gc.get("rotat_front_hair")
    main = data_gc.get("main_front_hair")
    sub = data_gc.get("sub_front_hair")
    outline = data_gc.get("outline_front_hair")

    if int(z) > 338:
        z = str(int(z) + 33)

    highlight = data_gc.get("highlight")
    high_color = data_gc.get("high_color")
    
    try:
        return (z, x, y, rotat1, rotat2, xs, ys, main, sub, outline, 
                highlight, high_color)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_front_hair, e))
    
def fix_rear_hair(data_gc: dict, lg: str) -> tuple:
    """
    Récupére, transcrit les cheveux de vue de derrière et ses caractéristiques GC/GP dans GN.
    Args:
        data_gc: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur des cheveux de vue derrière GN avec caractéristiques.
    """
    z = data_gc.get("rear_hair")
    x, y, rotat = '0', '0', '0'
    xs, ys = '1', '1'
    main = data_gc.get("main_rear_hair")
    sub = data_gc.get("sub_rear_hair")
    outline = data_gc.get("outline_rear_hair")
    acc_color = data_gc.get("acc_color")

    if int(z) in [91, 95]:
        z = '0'
    elif int(z) > 236:
        z = str(int(z) + 59)
    
    try:
        return z, x, y, xs, ys, rotat, main, sub, outline, acc_color
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_rear_hair, e))
    
def fix_back_hair(type: str, data_gc: dict, lg: str) -> tuple:
    """
    Récupére, transcrit les cheveux de derrière GC/GP et ses caractéristiques dans GN.
    Args:
        type: '1' pour les 1ers cheveux de derrière, '2' pour les 2nds.
        data_gc: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur des cheveux de derrière GN avec caractéristiques.
    """

    if type == '1':
        z = data_gc.get("back_hair")
        x = data_gc.get("x_back_hair")
        y = data_gc.get("y_back_hair")
        xs = fix_xs_ys(data_gc.get("xs_back_hair"), lg)
        ys = fix_xs_ys(data_gc.get("ys_back_hair"), lg)
        rotat = data_gc.get("rotat_back_hair")
        main = data_gc.get("main_back_hair")
        sub = data_gc.get("sub_back_hair")
        outline = data_gc.get("outline_back_hair")
    
        if int(z) == 59:
            z = '0'
        elif int(z) == 109:
            z = '131'
        elif int(z) == 110:
            z = '128'
    else:
        z = '0'
        x, y, rotat = '0', '0', '0'
        xs, ys = '1', '1'
        main = sub = 'FFFFFF'
        outline = '020202'
    
    try:
        return z, x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_back_hair, e))
    
def fix_ponytail(cote: str, data_gc: dict, lg: str) -> tuple:
    """
    Récupére, transcrit les queues de cheval GC/GP et ses caractéristiques dans GN.
    Args:
        cote: côté de la queue de cheval ("l", "r")
        data_gc: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur des queues de cheval GC avec caractéristiques.
    """
    z = data_gc.get("ponytail")
    x = data_gc.get("x_ponytail")
    y = data_gc.get("y_ponytail")
    xs = fix_xs_ys(data_gc.get("xs_ponytail"), lg)
    ys = fix_xs_ys(data_gc.get("ys_ponytail"), lg)
    rotat = data_gc.get("rotat_ponytail")
    main = data_gc.get("main_ponytail")
    sub = data_gc.get("sub_ponytail")
    outline = data_gc.get("outline_ponytail")

    if cote == "l" and int(z) != 62:
        pass
    elif cote == "r" and int(z) != 62:
        if (int(z) in 
            [5, 8, 12, 13, 15, 16, 17, 20, 21, 27, 32, 34, 35, 36, 
                37, 38, 41, 42, 43, 44, 45, 56, 58, 59, 60, 61, 66, 
                67, 68, 75, 76, 77, 84, 85, 87, 88, 90]):
            pass
        elif int(z) == 92:
            z = '117'
        elif int(z) == 93:
            z = '116'
    else:
        z = '0'
        

    try:
        return z, x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_ponytail, e))
    
def fix_ahoge(type: str, data_gc: dict, lg: str) -> tuple:
    """
    Récupére les caractéristiques de la mèche rebelle GC/GP dans GN.
    Args:
        type: '1' pour la mèche principale, '2' pour la mèche secondaire.
        data_gc: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de la mèche rebelle GN avec caractéristiques.
    """
    if type == '1':
        z = data_gc.get("ahoge")
        x = data_gc.get("x_ahoge")
        y = data_gc.get("y_ahoge")
        xs = fix_xs_ys(data_gc.get("xs_ahoge"), lg)
        ys = fix_xs_ys(data_gc.get("ys_ahoge"), lg)
        rotat = data_gc.get("rotat_ahoge")
        main = data_gc.get("main_ahoge")
        sub = data_gc.get("sub_ahoge")
        outline = data_gc.get("outline_ahoge")
    else:
        z = '0'
        x, y, rotat = '0', '0', '0'
        xs, ys = '1', '1'
        main = sub = 'FFFFFF'
        outline = '020202'

    try:
        return z, x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_ahoge, e))

def fix_side_hair(lg: str) -> tuple:
    """
    Définit les caractéristiques des cheveux de côté dans GN.
    Args:
        data_gc: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de la mèche rebelle GN avec caractéristiques.
    """
    z = '0'
    x, y, rotat = '0', '0', '0'
    xs, ys = '1', '1'
    main = sub = 'FFFFFF'
    outline = '020202'
    acc_color = 'FFFFFF'

    try:
        return z, x, y, rotat, xs, ys, main, sub, outline, acc_color
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_side_hair, e))
    
###     Eyes

def fix_eyes(data_gc: dict, lg: str) -> tuple:
    """
    Transcrit les yeux gauche GC/GP dans GN.
    Args:
        data_gc: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur des yeux gauche GN avec caractéristiques.
    """
    z = data_gc.get("eyes")
    x = data_gc.get("x_eyes")
    y = data_gc.get("y_eyes")
    xs = fix_xs_ys(data_gc.get("xs_eyes"), lg)
    ys = fix_xs_ys(data_gc.get("ys_eyes"), lg)
    rotat = data_gc.get("rotat_eyes")
    x_eb, y_eb, rotat_eb = '0', '0', '0'
    xs_eb, ys_eb = '1', '1'
    rotat = data_gc.get("rotat_eyes")
    main = data_gc.get("main_eyes")
    sub = data_gc.get("sub_eyes")
    outline = data_gc.get("outline_eyes")
    scelera = 'FFFFFF'

    if int(z) == 23:
        scelera = 'D4D4D4'
        outline = data_gc.get("main_skin")
    elif int(z) == 24:
        scelera = 'D4D4D4'
    elif int(z) in [27, 28, 30, 128]:
        scelera = '191919'
    elif int(z) == 67:
        scelera = 'ECECEC'
    elif int(z) == 97:
        scelera = data_gc.get("main_skin")

    if int(z) > 135:
        z = str(int(z) + 32)
    
    try:
        return (z, x, y, rotat, xs, ys, x_eb, y_eb, rotat_eb, xs_eb, ys_eb, main, sub, 
                outline, scelera)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_eyes, e))

def fix_r_eye(data_gc: dict, lg: str) -> tuple:
    """
    Transcrit les yeux droits GC/GP dans GN.
    Args:
        data_gc: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur des yeux droits GN avec caractéristiques.
    """
    z = data_gc.get("r_eye")
    x_r = data_gc.get("x_r_eye")
    y_r = data_gc.get("y_r_eye")
    xs_r = fix_xs_ys(data_gc.get("xs_r_eye"), lg)
    ys_r = fix_xs_ys(data_gc.get("ys_r_eye"), lg)
    rotat_r = data_gc.get("rotat_r_eye")
    x_r_eb, y_r_eb, rotat_r_eb = '0', '0', '0'
    xs_r_eb, ys_r_eb = '1', '1'
    main_r = data_gc.get("main_r_eye")
    sub_r = data_gc.get("sub_r_eye")
    outline_r = data_gc.get("outline_r_eye")
    scelera = 'FFFFFF'

    if int(z) == 23:
        scelera = 'D4D4D4'
        outline_r = data_gc.get("main_skin")
    elif int(z) == 24:
        scelera = 'D4D4D4'
    elif int(z) in [27, 28, 30, 128]:
        scelera = '191919'
    elif int(z) == 67:
        scelera = 'ECECEC'
    elif int(z) == 97:
        scelera = data_gc.get("main_skin")
    elif int(z) > 135:
        z = str(int(z) + 32)

    try:
        return (z, x_r, y_r, rotat_r, xs_r, ys_r,  x_r_eb, y_r_eb, rotat_r_eb, xs_r_eb, 
                ys_r_eb, main_r, sub_r, outline_r, scelera)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_r_eye, e))
    
def fix_eyebrows(data_gc: dict, lg: str) -> tuple:
    """
    Récupére, transcrit les sourcils GC/GP et les caractéristiques dans GN.
    Args:
        data_gc: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur des sourcils GN avec caractéristiques.
    """
    z1 = data_gc.get("eyebrows")
    x = data_gc.get("x_eyebrows")
    y = data_gc.get("y_eyebrows")
    xs = fix_xs_ys(data_gc.get("xs_eyebrows"), lg)
    ys = fix_xs_ys(data_gc.get("ys_eyebrows"), lg)
    rotat = data_gc.get("rotat_eyebrows")
    main = data_gc.get("main_eyebrows")
    outline = data_gc.get("outline_eyebrows")

    z2 = data_gc.get("r_eyebrow")
    x_r = data_gc.get("x_r_eyebrow")
    y_r = data_gc.get("y_r_eyebrow")
    xs_r = fix_xs_ys(data_gc.get("xs_r_eyebrow"), lg)
    ys_r = fix_xs_ys(data_gc.get("ys_r_eyebrow"), lg)
    rotat_r = data_gc.get("rotat_r_eyebrow")
    main_r = data_gc.get("main_r_eyebrow")
    outline_r = data_gc.get("outline_r_eyebrow")

    if z1 == '101':
        z1 = '118'
    if z2 == '101':
        z2 = '118'

    try:
        return (z1, x, y, rotat, xs, ys, main, outline, z2, x_r, 
                y_r, rotat_r, xs_r, ys_r, main_r, outline_r)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_eyebrows, e))
    
def fix_pupils(data_gc: dict, lg: str) -> tuple:
    """
    Récupére, transcrit les pupilles et les caractéristiques GC/GP dans GN.
    Args:
        data_gc: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur des pupilles GN avec caractéristiques.
    """
    z1 = data_gc.get("pupils")
    x = data_gc.get("x_pupils")
    y = data_gc.get("y_pupils")
    xs = fix_xs_ys(data_gc.get("xs_pupils"), lg)
    ys = fix_xs_ys(data_gc.get("ys_pupils"), lg)
    rotat = data_gc.get("rotat_pupils")
    main = data_gc.get("main_pupils")
    outline = data_gc.get("outline_pupils")

    z2 = data_gc.get("r_pupil")
    x_r = data_gc.get("x_r_pupil")
    y_r = data_gc.get("y_r_pupil")
    xs_r = fix_xs_ys(data_gc.get("xs_r_pupil"), lg)
    ys_r = fix_xs_ys(data_gc.get("ys_r_pupil"), lg)
    rotat_r = data_gc.get("rotat_r_pupil")
    main_r = data_gc.get("main_r_pupil")
    outline_r = data_gc.get("outline_r_pupil")

    if int(z1) > 100:
        z1 = str(int(z1) + 27)
    if int(z2) > 100:
        z2 = str(int(z2) + 27)

    try:
        return (z1, x, y, rotat, xs, ys, main, outline, z1, x_r, y_r, 
                rotat_r, xs_r, ys_r, main_r, outline_r)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_pupils, e))

def fix_eyes_highlight(lg: str) -> tuple: 
    """
    Définir la lumière des yeux dans GN.
    Args:
        data_gc: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de la lumière des yeux GN avec caractéristiques.
    """
    z1 = z2 = '0'
    x, y, rotat = x_r, y_r, rotat_r = '0', '0', '0'
    xs, ys = xs_r, ys_r = '1', '1'
    main = main_r = 'FFFFFF'

    try:
        return (z1, x, y, rotat, xs, ys, main, z2, x_r, y_r, rotat_r, 
                xs_r, ys_r, main_r)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_eyes_highlight, e))
    
###     Face

def fix_nose(data_gc: dict,  lg: str) -> tuple:
    """
    Récupére, transcrire le nez et ses caractéristiques GC/GP dans GN.
    Args:
        data_gc: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur du nez GN avec caractéristiques.
    """
    z = data_gc.get("nose")
    x = data_gc.get("x_nose")
    y = data_gc.get("y_nose")
    xs = fix_xs_ys(data_gc.get("xs_nose"), lg)
    ys = fix_xs_ys(data_gc.get("ys_nose"), lg)
    rotat = data_gc.get("rotat_nose")
    rotat = data_gc.get("rotat_nose")
    main = data_gc.get("main_nose")
    outline = data_gc.get("outline_nose")

    if int(z) > 20:
        z = str(int(z) + 24)

    try:
        return z, x, y, rotat, xs, ys, main, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_nose, e))

def fix_mouth(data_gc: dict, lg: str) -> tuple:
    """
    Récupére, transcrit la bouche et les caractéristiques GC/GP dans GN.
    Args:
        data_gc: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de la bouche GN avec caractéristiques.
    """
    z = data_gc.get("mouth")
    x = data_gc.get("x_mouth")
    y = data_gc.get("y_mouth")
    xs = fix_xs_ys(data_gc.get("xs_mouth"), lg)
    ys = fix_xs_ys(data_gc.get("ys_mouth"), lg)
    rotat = data_gc.get("rotat_mouth")
    main = data_gc.get("main_mouth")
    sub = data_gc.get("sub_mouth")
    outline = data_gc.get("outline_mouth")

    if z == '257':
        z = '331'
    elif z == '258':
        z = '327'
    elif z == '258':
        z = '327'
    elif 259 <= int(z) <= 263:
        z = str(int(z) + 55)
    elif z == '264':
        z = '328'
    elif z == '265':
        z = '315'
    elif z == '266':
        z = '330'
    elif z == '267':
        z = '329'
    
    try:
        return z, x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_mouth, e))
    
def fix_blush(data_gc: dict, lg: str) -> tuple:
    """
    Récupérer, transcrire le blush et ses caractéristiques GC/GP dans GN.
    Args:
        data_gc: dictionnaire des éléments du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur du blush GN et ses caractéristiques.
    """
    blush = data_gc.get("blush")
    x, rotat = '0', '0'
    xs, ys = '1', '1'
    main = data_gc.get("main_blush")
    dico_position = {
        '1': '0', '2': '-2', '3': '-4', '4': '-6', '5': '-8', 
        '6': '-10', '7': '-12', '8': '-14', '9': '-16', '10': '12',
        '11': '10', '12': '8', '13': '6', '14': '4', '15': '2'
    }
    y = dico_position.get(data_gc.get("blush_position"))

    if int(blush) > 10:
        blush = str(int(blush) + 12)

    try:
        return blush, x, y, rotat, xs, ys, main
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_blush, e))

def fix_face_shadow(data_gc: dict, lg: str) -> tuple:
    """
    Transcrire l'ombre du visage GC/GP dans GN.
    Args:
        data_gc: dictionnaire des éléments du personnage.
        lg: langue du siteweb.
    Returns:
        valeur de l'ombre du visage GC.
    """
    face_shadow = data_gc.get("face_shadow")
    main = 'FFFFFF'
    x, y, rotat = '0', '0', '0'
    xs, ys = '1', '1'

    try:
        return face_shadow, x, y, rotat, xs, ys, main
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_face_shadow, e))

def fix_ears(type: str, data_gc: dict, lg) -> tuple:
    """
    Définit les caractéristiques de l'oreille (droite) dans GN.
    Args:
        type: côté de l'oreille; 'l', 'r'
        data_gc: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de l'oreille (droite) GN avec caractéristiques.
    """
    z = '0'
    x, y, rotat = '0', '0', '0'
    xs, ys = '1', '1'
    main = sub = 'FFFFFF'
    outline = '020202'

    for i in ['top', 'middle1', 'middle2', 'bottom']:
        if int(data_gc.get(f"acc_{i}")) in [239, 244, 245, 246, 247, 248, 249]:
            main = data_gc.get(f"main_acc_{i}")
            sub = data_gc.get(f"sub_acc_{i}")
            outline = data_gc.get(f"outline_acc_{i}")
            j = data_gc.get(f"acc_{i}")
            if j == '239':
                z = '24'
            elif j == '244':
                z = "26"
            elif j == '245' and type == "l":
                z = "22"
            elif j == '245' and type == "r":
                z = "23"
            elif j == '246':
                z = "21"
            elif j == '247' and type == "l":
                z = "19"
            elif j == '247' and type == "r":
                z = "20"
            elif j == '248':
                z = "25"
            elif j == '249':
                z = "27"
            break

    try:
        return z, x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_ears, e))
    