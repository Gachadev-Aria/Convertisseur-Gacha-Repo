### ----------------------------------------------------------------------- ###
                ### Importations de fonctions et dictionnaires ###
### ----------------------------------------------------------------------- ###

from app.services.gl_gl2.fct_fix import fix_colors
from app.services import erreur_fct, GL_GL2_POSES, ATTRIBUTS_POSES

### ----------------------------------------------------------------------- ###
                    ### Fonctions de convertion du corps ###
### ----------------------------------------------------------------------- ###

def fix_xs_height(data_gl: dict, lg: str) -> tuple:
    """
    Détermine l'échelle de la taille et de la tête dans GL2 et de transcrire la taille et la tête GL dans GL2.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: caractéristiques de la tête et de la taille.
    """
    dico_xs_head_height = {
        10: ("11", "19"), 9: ("13", "18"), 8: ("15", "17"), 7: ("17", "17"), 
        6: ("19", "6"), 5: ("1", "4"), 4: ("3", "4"), 3: ("5", "3"),
        2: ("7", "2"), 1: ("9", "2")
    }
    height, _ = xs_height, xs_head = dico_xs_head_height.get(data_gl.get("pheig"))
    
    if 240 < data_gl.get("pstan") < 253:
        if int(xs_height) < 11:
            xs_height = int(xs_height) + (11 - int(height))
        else:
            xs_height = int(xs_height) - (int(height) - 11)

    if 228 < data_gl.get("pstan") < 241:
        if int(xs_height) < 11:
            xs_height = int(xs_height) - int(height) - 2
        else:
            xs_height = int(xs_height) - int(height)

    # Pour height
    if int(height) > 10:
        height = int(height) - 10
    else:
        height = int(height) + 10

    # Pour xs_height
    dico_xs_height = { 
        25: 1, 24: 2, 23: 3, 22: 4, 21: 5, 11: 6, 12: 7, 13: 8, 14: 9, 15: 10, 
        16: 11, 17: 12, 18: 13, 19: 14, 20: 15, 1: 16, 2: 17, 3: 18, 4: 19, 
        5: 20, 6: 21, 7: 22, 8: 23, 9: 24, 10: 25, 26: 26, 27: 27, 28: 28, 29: 29, 
        30: 30
    }
    xs_height = round((dico_xs_height.get(int(xs_height)) / 30) * 20)

    # pour head_size
    dico_xs_head = { 
        25: 6, 24: 7, 23: 8, 22: 9, 21: 10, 20: 19, 19: 18, 18: 17, 17: 16, 16: 15, 
        15: 14, 14: 13, 13: 12, 12: 11, 1: 20, 2: 21, 3: 22, 4: 23, 5: 24, 6: 25, 
        7: 26, 8: 27, 9: 28, 10: 34, 11: 10, 26: 29, 27: 30, 28: 31, 29: 32, 30: 33
    }
    xs_head = dico_xs_head.get(int(xs_head))

    try:
        return str(height), str(xs_height), str(xs_head)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_xs_height, e))

def fix_headshape(formulaire: str, lg: str) -> str:
    """
    Adapte la valeur du menton GL à la forme de la tête GL2.
    Args:
        formulaire: réponses aux questions du site web.
        lg: langue du siteweb.
    Returns:
        str: valeur de la forme de la tête GL2.
    """
    a = formulaire.get("chin")
    dico_headshape = {1: 2, 2: 8}
    z = str(dico_headshape.get(int(a), 1))

    try:
        return z
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_headshape, e))

def fix_ears(formulaire: str, data_gl: dict, lg: str) -> tuple:
    """
    Détermine la valeur des oreilles GL2 grâce à certaines caractéristiques GL.
    Args:
        formulaire: réponses aux questions deu site web.
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeurs des oreilles et leurs caractéristiques GL2.
    """
    z1 = z2 = 1
    x1 = x2 = y1 = y2 = '0'
    rotation1 = rotation2 = '0'
    xs1 = ys1 = ys2 = '20'
    xs2 = '-15'
    xskew1 = yskew1 = xskew2 = yskew2 = '0'
    base1, trim1, line1 = base2, trim2, line2 = fix_colors(data_gl.get('pskinc'), lg)
    shade1 = shade2 = '202020'
    opacity1 = opacity2 = '5'
    question = formulaire.get("ears")
    hat = data_gl.get("phat")
    rear_hair = data_gl.get("prear")

    if question == 'non':
        z1 = z2 = 0
        if hat in [30, 32, 100]: # hat -> oreilles
            base1, trim1, line1 = base2, trim2, line2 = fix_colors(data_gl.get('phatc'), lg, data_gl.get('phata'))
            if hat == 30:
                z1 = z2 = 88
                x2 = '3'
                y1, y2= '-3', '14'
                xs1 = ys1 = '-18'
                xs2, ys2 = '-17', '21'
            if hat == 32:
                z1, z2 = 90, 91
                x2 = '-4'
                y1 = y2 = '12'
                xs2 = '18'
            if hat == 100:
                z1, z2 = 86, 87
                x2 = '-26'
                y1 = y2 = '3'
                xs1, xs2 = '19', '17'

        acc = {
            frozenset(['29', '30', '31', '32', '33', '34', '35', '36', '231',
                '232', '233', '234', '235', '70']): 88,
            frozenset(['37', '38', '39', '40', '41', '42', '43', '44', '236',
                '237', '238', '239', '240']): 118,
            frozenset(['45', '46', '47', '48', '49', '50', '51', '52', '241',
                '242', '243', '244', '245']): 122,
            frozenset(['53', '54', '55', '56', '57', '58', '59', '60', '246',
                '247', '248', '249', '250']): 114,
            frozenset(['61', '62', '63', '64', '65', '66', '67', '68', '251',
                '252', '253', '254', '255']): 106,
            '263': 60
        } # Frozenset --> coupes de cheveux inexistantes

        for key_list in acc:
            if isinstance(key_list, frozenset) and str(rear_hair) in key_list:
                z1 = z2 = acc[key_list]
                base1, trim1, line1 = base2, trim2, line2 = fix_colors(data_gl.get('haircolor'), lg)
                trim1 = trim2 = "F5CCDC"
            elif data_gl.get('rear_hair') == key_list:
                z1 = z2 = acc[key_list]
                base1, trim1, line1 = base2, trim2, line2 = fix_colors(data_gl.get('haircolor'), lg)
                trim1 = trim2 = "F5CCDC"

    try:
        return (str(z1), str(z2), x1, x2, y1, y2, rotation1, rotation2, xs1, xs2,
            ys1, ys2, xskew1, xskew2, yskew1, yskew2, base1, base2, trim1, trim2,
            shade1, shade2, line1, line2, opacity1, opacity2
        )
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_ears, e))

def fix_shadow(formulaire: str, lg: str) -> tuple:
    """
    Transcrit l'ombre GL dans GL2.
    Args:
        formaulaire: réponses aux questions du site web.
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: caractéristiques de l'ombre GL2.
    """
    a = formulaire.get("shadow")
    base = '020202'
    z = 0
    x, y, rotation = '0', '0', '0'
    xs = ys = '20'
    opacity = '10'
    xskew = yskew = '0'

    if a == 'oui':
        z = 1
    
    try:
        return str(z), x, y, rotation, xs, ys, opacity, xskew, yskew, base
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_shadow, e))

def fix_hand(data_gl: dict, lg: str) -> tuple:
    """
    Adapte la valeur des mains droite et gauche GL dans GL2.
    Args:
        data_gl: dictionnaire des éléments du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur des mains droite et gauche GL2.
    """
    x_l = x_r = y_l = y_r = rotation_l = rotation_r = '0'
    ys_l = ys_r = xs_l = xs_r = '20'

    a = data_gl.get("pstan")
    
    pose = a

    z_l, z_r = "1", "2"

    if (int(pose) in 
        [4, 5, 18, 22, 23, 25, 30, 39, 56, 58, 59, 63, 67, 68, 77, 78, 103, 104, 139, 152, 
            153, 154, 238, 239, 278]):
        z_l = "2"
    if int(pose) in [317, 529, 530, 531]:
        z_r = "1"

    try:
        return (str(z_l), str(z_r), x_r, x_l, y_r, y_l, rotation_l, rotation_r,
            xs_r, xs_l, ys_r, ys_l
        )
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_hand, e))

def fix_forearms(lg: str) -> tuple:
    """
    Positionne par défaut les avant-bras droit et gauche GL dans GL2.
    Args:
        lg: langue du siteweb.
    Returns:
        tuple: caractéristiques des avant-bras droit et gauche GL2.
    """
    x_l, y_l, rotat_l = '1', '0', '0'
    xs_l, ys_l = '20', '20'
    xskew_l, yskew_l = '0', '0'
    x_r, y_r, rotat_r = '-1', '0', '0'
    xs_r, ys_r = '-20', '20'
    xskew_r, yskew_r = '0', '0'

    try:
        return (x_l, x_r, y_l, y_r, rotat_l, rotat_r, xs_l, xs_r, ys_l, ys_r,
            xskew_l, xskew_r, yskew_l, yskew_r
        )
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_forearms, e))

def fix_arms(lg: str) -> tuple:
    """
    Positionne par défaut les bras droit et gauche GL dans GL2.
    Args:
        lg: langue du siteweb.
    Returns:
        tuple: caractéristiques des bras droit et gauche GL2.
    """
    x_l, y_l, rotat_l = '1', '0', '0'
    xs_l, ys_l = '20', '20'
    xskew_l, yskew_l = '0', '0'
    x_r, y_r, rotat_r = '0', '0', '0'
    xs_r, ys_r = '-20', '20'
    xskew_r, yskew_r = '0', '0'

    try:
        return (x_l, x_r, y_l, y_r, rotat_l, rotat_r, xs_l, xs_r, ys_l, ys_r,
            xskew_l, xskew_r, yskew_l, yskew_r
        )
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_arms, e))

def fix_thighs(lg: str) -> tuple:
    """
    Positionne par défault les cuisses droite et gauche GL dans GL2.
    Args:
        lg: langue du siteweb.
    Returns:
        tuple: caractéristiques des cuisses droite et gauche GL2.
    """
    x_l, y_l, rotat_l = '0', '0', '0'
    xs_l, ys_l = '20', '20'
    xskew_l, yskew_l = '-1', '0'
    x_r, y_r, rotat_r = '-1', '0', '0'
    xs_r, ys_r = '20', '20'
    xskew_r, yskew_r = '5', '0'

    try:
        return (x_l, x_r, y_l, y_r, rotat_l, rotat_r, xs_l, xs_r, ys_l, ys_r,
            xskew_l, xskew_r, yskew_l, yskew_r
        )
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_thighs, e))

def fix_calfs(lg: str) -> tuple:
    """
    Positionne par défaults les mollets droit et gauche GL dans GL2.
    Args:
        lg: langue du siteweb.
    Returns:
        tuple: caractéristiques des mollets droit et gauche GL2.
    """
    x_l, y_l, rotat_l = '-1', '0', '0'
    xs_l, ys_l = '20', '20'
    xskew_l, yskew_l = '-3', '0'
    x_r, y_r, rotat_r = '-1', '0', '2'
    xs_r, ys_r = '20', '20'
    xskew_r, yskew_r = '5', '0'

    try:
        return (x_l, x_r, y_l, y_r, rotat_l, rotat_r, xs_l, xs_r, ys_l, ys_r,
            xskew_l, xskew_r, yskew_l, yskew_r
        )
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_calfs, e))

def fix_head(lg: str, xs_head: str) -> tuple:
    """
    Positionne la tête GC dans GL2.
    Args:
        lg: langue du siteweb.
        xs_head: échelle de la tête GL2.
    Returns:
        tuple: caractéristiques de la tête GL2.
    """
    x, y = '0', '0'
    xskew, yskew = '0', '0'
    xs = ys = xs_head
    rotation = "0"

    try:
        return x, y, rotation, xs, ys, xskew, yskew
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_head, e))

def fix_torso(lg: str) -> tuple:
    """
    Positionne par défault le torse GL dans GL2.
    Args:
        lg: langue du siteweb.
    Returns:
        tuple: caractéristiques du torse GL2.
    """
    x, y, rotat = '0', '0', '0'
    xs, ys = '20', '20'
    xskew, yskew = '0', '0'

    try:   
        return x, y, rotat, xs, ys, xskew, yskew
    except Exception as e:
        raise Exception(fix_torso)

def fix_face_layer(data_gl: dict, formulaire: dict, lg: str) -> str:
    """
    Traduit l'affichage des parties du viasge GC dans GL2.
    Args:
        data_gl: dictionnaire des données du personnage.
        formulaire: réponses aux questions du site web.
        lg: langue du siteweb.
    Returns:
        str: valeur de l'affichage des parties du visage GL2.
    """
    (ears, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _,
        _, _, _, _, _, _) = fix_ears(formulaire, data_gl, lg)

    if ears in [88, 90, 86, 114, 118, 122, 106, 60]:
        face_layer = 8
        if data_gl.get("prear") == 262:
            face_layer = 3
    else:
        face_layer = 3

    try:
        return str(face_layer)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_face_layer, e))

def custom_pose(data_gl: dict, lg: str) -> str:
    """
    Traduit la pose GC dans GL2.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        str: caractéristiques de la pose GL2.
    """
    pose = data_gl.get("pstan")

    dico_rotat_head = {
        18: "340", 19: "25", 28: "25", 57: "15", 125: "25", 230: "25", 231: "345", 
        238: "25", 242: "25", 243: "345", 250: "25", 362: "5", 387: "345", 389: "15",
    }

    rotat_head = dico_rotat_head.get(pose, "0")
    
    if pose in [115, 162, 165, 168, 365]:
        flip = -1
    else:
        flip = 1
    
    try:
        
        if int(pose) > 3:
            pose = "1"
            
        pose_base = GL_GL2_POSES.get(pose)
        
        liste_code_pose = pose_base.split('|')

        data_poses = dict(zip(ATTRIBUTS_POSES, liste_code_pose))

        (l_hand, r_hand, _, _, _, _, rotat_l_hand, rotat_r_hand, xs_r_hand, _, _, ys_l_hand) = fix_hand(data_gl, lg)

        data_poses["l_hand"] = l_hand
        data_poses["r_hand"] = r_hand
        data_poses["rotat_l_hand"] = rotat_l_hand
        data_poses["rotat_r_hand"] = rotat_r_hand
        data_poses["xs_r_hand"] = xs_r_hand
        data_poses["ys_l_hand"] = ys_l_hand
        data_poses["rotat_head"] = rotat_head
        if flip ==  -1:
            data_poses["xs_head"] = str(-int(data_poses["xs_head"]))

        liste_code_pose_final = []

        for key in ATTRIBUTS_POSES:
            liste_code_pose_final.append(data_poses[key])

        code_pose_final = "|".join(e for e in liste_code_pose_final)

        return code_pose_final
    except Exception as e:
        raise Exception(erreur_fct(lg, custom_pose, e))
    