### ----------------------------------------------------------------------- ###
                        ### Importations de fonctions ###
### ----------------------------------------------------------------------- ###

from app.services import erreur_fct
from app.services.gc_gn.fct_fix import fix_xs_ys

### ----------------------------------------------------------------------- ###
                ### Fonctions de convertion pour les vêtements ###
### ----------------------------------------------------------------------- ###

###     Hats

def fix_hat(type: str, data_gc: dict, lg: str) -> tuple:
    """
    Récupére le chapeau et ses caractéristiques GC/GP dans GN.
    Args:
        type: '1' pour le 1er chapeau, '2' pour le 2nd chapeau.
        data_gc: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur des lunettes GN avec caractéristiques.
    """
    if type == '1':
        z = data_gc.get("hat")
        x = data_gc.get("x_hat")
        y = data_gc.get("y_hat")
        rotat = data_gc.get("rotat_hat")
        xs = fix_xs_ys(data_gc.get("xs_hat"), lg)
        ys = fix_xs_ys(data_gc.get("ys_hat"), lg)
        main = data_gc.get("main_hat")
        sub = data_gc.get("sub_hat")
        outline = data_gc.get("outline_hat")
    else:
        z = '0'
        x, y, rotat = '0', '0', '0'
        xs, ys = '1', '1'
        main = sub = 'FFFFFF'
        outline = '020202'

    try:
        return z, x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_hat, e))
    
def fix_acc(type: str, data_gc: dict, lg: str) -> tuple:
    """
    Transcrit l'accessoire GL dans GC.
    Args:
        type: type d'accessoire, "top", "middle1", "middle2", "bottom".
        data_gc: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur de l'accessoire GC avec caractéristiques.
    """  
    z = data_gc.get(f"acc_{type}")
    x = data_gc.get(f"x_acc_{type}")
    y = data_gc.get(f"y_acc_{type}")
    rotat = data_gc.get(f"rotat_acc_{type}")
    xs = fix_xs_ys(data_gc.get(f"xs_acc_{type}"), lg)
    ys = fix_xs_ys(data_gc.get(f"ys_acc_{type}"), lg)
    main = data_gc.get(f"main_acc_{type}")
    sub = data_gc.get(f"sub_acc_{type}")
    outline = data_gc.get(f"outline_acc_{type}")

    if int(z) in [239, 244, 245, 246, 247, 248, 249]:
        z = '0'
    elif z == 238:
        z = '452'
    elif 240 <= int(z) <= 243:
        z = str(int(z) + 213)
    elif z == 250:
        z = '450'
     
    try:
        return z, x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_acc, e))
       
def fix_glasses(data_gc: dict, lg: str) -> tuple:
    """
    Transcrit les lunettes GC/GP et ses caractéristiques dans GN.
    Args:
        data_gc: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur des lunettes GN avec caractéristiques.
    """
    z = data_gc.get("glasses")
    x = data_gc.get("x_glasses")
    y = data_gc.get("y_glasses")
    rotat = data_gc.get("rotat_glasses")
    xs = fix_xs_ys(data_gc.get("xs_glasses"), lg)
    ys = fix_xs_ys(data_gc.get("ys_glasses"), lg)
    main = data_gc.get("main_glasses")
    sub = data_gc.get("sub_glasses")
    outline = data_gc.get("outline_glasses")

    if z == '58':
        z = '77'

    try:
        return str(z), x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_glasses, e))

###     Accessories

def fix_face_acc(type: str, data_gc: dict, lg: str) -> tuple:
    """
    Transcrit l'accessoire du visage GC/GP et ses caractéristiques dans GN.
    Args:
        type: type d'accessoire du visage ('top', 'middle', 'bottom', '4')
        data_gc: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur de l'accessoire du visage GN avec caractéristiques.
    """

    if type == '4':
        z = '0'
        x, y, rotat = '0', '0', '0'
        xs, ys = '1', '1'
        main = sub = 'FFFFFF'
        outline = '020202'
    else:
        z = data_gc.get(f"face_acc_{type}")
        x = data_gc.get(f"x_face_acc_{type}")
        y = data_gc.get(f"y_face_acc_{type}")
        rotat = data_gc.get(f"rotat_face_acc_{type}")
        xs = fix_xs_ys(data_gc.get(f"xs_face_acc_{type}"), lg)
        ys = fix_xs_ys(data_gc.get(f"ys_face_acc_{type}"), lg)
        main = data_gc.get(f"main_face_acc_{type}")
        sub = data_gc.get(f"sub_face_acc_{type}")
        outline = data_gc.get(f"outline_face_acc_{type}")

        if int(z) in [138, 139]:
            z = str(int(z) + 98)
        elif z == '140':
            z = '245'
        elif z == '141':
            z = '232'
        elif z == '142':
            z = '231'
        elif int(z) in [143, 144]:
            z = str(int(z) + 95)
    

    try:
        return z, x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_face_acc, e))
    
def fix_scarf(type: str, data_gc: dict, lg: str) -> tuple:
    """
    Transcrit l'écharpe GC/GP et ses caractéristiques dans GN.
    Args:
        type: type d'écharpe, '1' pour "top", '2' pour "bottom".
        data_gc: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur de l'écharpe GN avec caractéristiques.
    """

    z = data_gc.get(f"scarf{type}")
    x, y, rotat = '0', '0', '0'
    xs, ys = '1', '1'
    main = data_gc.get(f"main_scarf{type}")
    sub = data_gc.get(f"sub_scarf{type}")
    outline = data_gc.get(f"outline_scarf{type}")

    if int(z) > 130:
        z = str(int(z) + 65)
    try:
        return z, x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_scarf, e))

def fix_logoshirt(data_gc: dict, lg: str) -> tuple:
    """
    Transcrire le logo sur le haut et ses caractéristiques GC/GP dans GN.
    Args:
        data_gc: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur du logo GN avec caractéristiques.
    """
    z = data_gc.get("logoshirt")
    pose = data_gc.get("pose_logoshirt")
    x, y, rotat = '0', '0', '0'
    xs, ys = '1', '1'
    main = sub = "FFFFFF"
    outline = data_gc.get("main_shirt_logo")

    if int(z) in [45, 47]:
        z = '0'
    elif 45 > int(z) > 36:
        z = str(int(z) + 47)
    elif z == '46':
        z = '92'
    elif z == '48':
        z = '93'
    
    try:
        return z, pose, x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_logoshirt, e))

###     Upper

def fix_shirt(data_gc: dict, lg: str) -> tuple:
    """
    Récupére, transcrit le haut GC/GP et ses caractéristiques dans GN.
    Args:
        data_gc: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur du haut GN avec caractéristiques.
    """
    z = data_gc.get("shirt")
    x, y, rotat = x_b, y_b, rotat_b = '0', '0', '0'
    xs, ys = xs_b, ys_b = '1', '1'
    main = data_gc.get("main_shirt")
    sub = data_gc.get("sub_shirt")
    outline = data_gc.get("outline_shirt")
    chest = '2'

    if int(z) not in [143, 145] and 141 <= int(z) <= 167:
        z = '0'
    elif 126 <= int(z) <= 133:
        z = str(int(z) + 118)
    elif 134 <= int(z) <= 140:
        z = str(int(z) + 100)
    elif z == '142':
        z = '132'
    elif z == '145':
        z = '133'
    elif z == '168':
        z = '256'
    elif z == '169':
        z = '260'
    elif z == '170':
        z = '251'
    elif z == '171':
        z = '251'
        chest = '1'
    
    try:
        return (z, x, y, rotat, xs, ys, x_b, y_b, rotat_b, xs_b, ys_b, 
                main, sub, outline, chest)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_shirt, e))

def fix_jacket(data_gc: dict, lg: str) -> tuple:
    """
    Transcrit la veste GC/GP et ses caractéristiques dans GN.
    Args:
        data_gc: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur de la veste GN avec caractéristiques.
    """
    z = data_gc.get("jacket")
    x, y, rotat = x_b, y_b, rotat_b = '0', '0', '0'
    xs, ys = xs_b, ys_b = '1', '1'
    main = data_gc.get("main_jacket")
    sub = data_gc.get("sub_jacket")
    outline = data_gc.get("outline_jacket")

    if int(z) > 61:
        z = str(int(z) + 67)
        
    try:
        return (z, x, y, rotat, xs, ys, x_b, y_b, rotat_b, xs_b, ys_b, 
                main, sub, outline)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_jacket, e))

def fix_sleeves(data_gc: dict, lg: str) -> tuple:
    """
    Transcrit les manches GL dans GC.
    Args:
        data_gc: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur des manches GC avec caractéristiques.
    """
    z1 = data_gc.get("sleeves")
    x, y, rotat = x_b, y_b, rotat_b = '0', '0', '0'
    xs, ys = xs_b, ys_b = '1', '1'
    main = data_gc.get("main_sleeves")
    sub = data_gc.get("sub_sleeves")
    outline = data_gc.get("outline_sleeves")

    z2 = data_gc.get("r_sleeve")
    x_r, y_r, rotat_r = x_r_b, y_r_b, rotat_r_b = '0', '0', '0'
    xs_r, ys_r = xs_r_b, ys_r_b = '1', '1'
    main_r = data_gc.get("main_r_sleeve")
    sub_r = data_gc.get("sub_r_sleeve")
    outline_r = data_gc.get("outline_r_sleeve")

    if z1 == '104':
        z1 = '156'
    elif 105 <= int(z1) <= 109:
        z1 = str(int(z1) + 53)
    elif z1 == '110':
        z1 = '157'
    elif z1 == '111':
        z1 = '163'

    if z2 == '104':
        z2 = '156'
    elif 105 <= int(z2) <= 109:
        z2 = str(int(z2) + 53)
    elif z2 == '110':
        z2 = '157'
    elif z2 == '111':
        z2 = '163'

    try:
        return (z1, x, y, rotat, xs, ys, x_b, y_b, rotat_b, xs_b, 
                ys_b, main, sub, outline, z2, x_r, y_r, rotat_r, 
                xs_r, ys_r, x_r_b, y_r_b, rotat_r_b, xs_r_b, ys_r_b, 
                main_r, sub_r, outline_r)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_sleeves, e))

def fix_belt_skirt(type: str, data_gc: dict, lg: str) -> tuple:
    """
    Récupére, transcrit la ceinture/jupe GC/GP et ses caractéristiques dans GN.
    Args:
        type: type de ceinture/jupe, '1' pour "top", '2' pour "bottom".
        data_gc: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur de la jupe/ceinture GN avec caractéristiques.
    """
    z = data_gc.get(f"belt_skirt{type}")
    x, y, rotat = '0', '0', '0'
    xs, ys = '1', '1'
    main = data_gc.get(f"main_belt_skirt{type}")
    sub = data_gc.get(f"sub_belt_skirt{type}")
    outline = data_gc.get(f"outline_belt_skirt{type}")

    if int(z) > 122:
        z = str(int(z) + 71)

    try:
        return z, x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_belt_skirt, e))
    
###     Lower

def fix_pants(data_gc: dict, lg: str) -> tuple:
    """
    Récupére, transcrire le pantalon GC/GP et ses caractéristiques dans GN.
    Args:
        data_gc: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur du pantalon GN avec caractéristiques.
    """
    z1 = data_gc.get("pants")
    main = data_gc.get("main_pants")
    sub = data_gc.get("sub_pants")
    outline = data_gc.get("outline_pants")

    z2 = data_gc.get("r_pants")
    main_r = data_gc.get("main_r_pants")
    sub_r = data_gc.get("sub_r_pants")
    outline_r = data_gc.get("outline_r_pants")

    if int(z1) > 41:
        z1 = str(int(z1) + 30) 
    if int(z2) > 41:
        z2 = str(int(z2) + 30) 

    try:
        return z1, main, sub, outline, z2, main_r, sub_r, outline_r
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_pants, e))
    
def fix_socks(data_gc: dict, lg: str) -> tuple:
    """
    Récupére, transcrit les chaussettes et ses caractéristiques GC/GP dans GN.
    Args:
        data_gc: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur des chaussettes GN avec caractéristiques.
    """
    z1 = data_gc.get("socks")
    main = data_gc.get("main_socks")
    sub = data_gc.get("sub_socks")
    outline = data_gc.get("outline_socks")

    z2 = data_gc.get("r_sock")
    main_r = data_gc.get("main_r_sock")
    sub_r = data_gc.get("sub_r_sock")
    outline_r = data_gc.get("outline_r_sock")

    if z1 == '130':
        z1 = '165'
    if z2 == '130':
        z2 = '130'

    try:
        return (z1, main, sub, outline, z2, main_r, sub_r, outline_r)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_socks, e))
    
def fix_shoes(data_gc: dict, lg: str) -> tuple:
    """
    Transcrit les chaussures GL dans GC.
    Args:
        data_gc: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur des chaussures GC avec caractéristiques.
    """
    z1 = data_gc.get("shoes")
    x, y, rotat = '0', '0', '0'
    xs, ys = '1', '1'
    main = data_gc.get("main_shoes")
    sub = data_gc.get("sub_shoes")
    outline = data_gc.get("outline_shoes")

    z2 = data_gc.get("r_shoe")
    x_r, y_r, rotat_r = '0', '0', '0'
    xs_r, ys_r = '1', '1'
    main_r = data_gc.get("main_r_shoe")
    sub_r = data_gc.get("sub_r_shoe")
    outline_r = data_gc.get("outline_r_shoe")

    if int(z1) > 99:
        z1 = str(int(z1) + 36)
    if int(z2) > 99:
        z2 = str(int(z2) + 36)

    try:
        return (z1, x, y, rotat, xs, ys, main, sub, outline, z2, x_r, y_r, 
                rotat_r, xs_r, ys_r, main_r, sub_r, outline_r)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_shoes, e))
    
###     Other

def fix_cape(type: str, data_gc: dict, lg: str) -> tuple:
    """
    Récupére, transcrit la cape et ses caractéristiques GC/GP dans GN.
    Args:
        type: '1' pour la 1ère cape, '2' pour le 2nde cape.
        data_gc: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur de la cape GN avec caractéristiques.
    """
    
    if type == 1:
        z = data_gc.get("cape")
        x = data_gc.get("x_cape")
        y = data_gc.get("y_cape")
        rotat = data_gc.get("rotat_cape")
        xs = fix_xs_ys(data_gc.get("xs_cape"), lg)
        ys = fix_xs_ys(data_gc.get("ys_cape"), lg)
        main = data_gc.get("main_cape")
        sub = data_gc.get("sub_cape")
        outline = data_gc.get("outline_cape")
    else:
        z = '0'
        x, y, rotat = '0', '0', '0'
        xs, ys = '1', '1'
        main = sub = 'FFFFFF'
        outline = '020202'

    try:
        return z, x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_cape, e))

def fix_tail(type: str, data_gc: dict, lg: str) -> tuple:
    """
    Récupére, transcrit la queue et ses caractéristiques GC/GP dans GN.
    Args:
        type: '1' pour la 1ère queue, '2' pour la 2nde queue.
        data_gc: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur de la queue GN avec caractéristiques.
    """

    if type == '1':
        z = data_gc.get("tail")
        x = data_gc.get("x_tail")
        y = data_gc.get("y_tail")
        rotat = data_gc.get("rotat_tail")
        xs = fix_xs_ys(data_gc.get("xs_tail"), lg)
        ys = fix_xs_ys(data_gc.get("ys_tail"), lg)
        main = data_gc.get("main_tail")
        sub = data_gc.get("sub_tail")
        outline = data_gc.get("outline_tail")
    
        if int(z) > 103:
            z = str(int(z) + 10)
    else:
        z = '0'
        x, y, rotat = '0', '0', '0'
        xs, ys = '1', '1'
        main = sub = 'FFFFFF'
        outline = '020202'


    try:
        return z, x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_tail, e))

def fix_wings(type: str, data_gc: dict, lg: str) -> tuple:
    """
    Récupére, transcrit les ailes GC/GP dans GN.
    Args:
        type: '1' pour la 1ère paire, '2' pour la 2nde paire.
        data_gc: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur des ailes GN avec caractéristiques.
    """
    if type == '2':
        z1 = z2 = '0'
        x, y, rotat = x_r, y_r, rotat_r = '0', '0', '0'
        xs, ys = xs_r, ys_r = '1', '1'
        main = main_r = sub = sub_r = 'FFFFFF'
        outline = outline_r = '020202'

    else:
        z1 = data_gc.get("wings")
        z2 = data_gc.get("r_wing")
        x = x_r = data_gc.get("x_wings")
        y = y_r = data_gc.get("y_wings")
        rotat = rotat_r = data_gc.get("rotat_wings")
        xs = xs_r = fix_xs_ys(data_gc.get("xs_wings"), lg)
        ys = ys_r = fix_xs_ys(data_gc.get("ys_wings"), lg)
        main = data_gc.get("main_wings")
        main_r = data_gc.get("main_r_wing")
        sub = data_gc.get("sub_wings")
        sub_r = data_gc.get("sub_r_wing")
        outline = data_gc.get("outline_wings")
        outline_r = data_gc.get("outline_r_wing")

    try:
        return (z1, x, y, rotat, xs, ys, main, sub, outline, z2, x_r, y_r, 
                rotat_r, xs_r, ys_r, main_r, sub_r, outline_r)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_wings, e))

def fix_gloves(data_gc: dict, lg: str) -> tuple:
    """
    Récupére, transcrit les gants GC/GP et ses caractéristiques dans GN.
    Args:
        data_gc: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur des gants GN avec caractéristiques.
    """
    z1 = data_gc.get("gloves")
    main = data_gc.get("main_gloves")
    sub = data_gc.get("sub_gloves")
    outline = data_gc.get("outline_gloves")

    z2 = data_gc.get("r_glove")
    main_r = data_gc.get("main_r_glove")
    sub_r = data_gc.get("sub_r_glove")
    outline_r = data_gc.get("outline_r_glove")
    
    try:
        return z1, main, sub, outline, z2, main_r, sub_r, outline_r
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_gloves, e))
    
###     Extra

def fix_shoulders(data_gc: dict, lg: str) -> tuple:
    """
    Transcrire les manches avec accessoires d'épaule et ses caractéristiques GC/GP dans GN.
    Args:
        data_gc: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur de les accessoire d'épaules GN avec caractéristiques.
    """
    z1 = data_gc.get("shoulders")
    x, y, rotat = '0', '0', '0'
    xs, ys = '1', '1'
    main = data_gc.get("main_shoulders")
    sub = data_gc.get("sub_shoulders")
    outline = data_gc.get("outline_shoulders")

    z2 = data_gc.get("r_shoulder")
    x_r, y_r, rotat_r = '0', '0', '0'
    xs_r, ys_r = '1', '1'
    main_r = data_gc.get("main_r_shoulder")
    sub_r = data_gc.get("sub_r_shoulder")
    outline_r = data_gc.get("outline_r_shoulder")    

    try:
        return (z1, x, y, rotat, xs, ys, main, sub, outline, z2, x_r, y_r, rotat_r, 
                    xs_r, ys_r, main_r, sub_r, outline_r)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_shoulders, e))

def fix_wrists(data_gc: dict, lg: str) -> tuple:
    """
    Transcrire les accessoires de poignet et ses caractéristiques GC/GP dans GN.
    Args:
        data_gc: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur de l'accessoire de poignets GN avec caractéristiques.
    """
    z1 = data_gc.get("wrists")
    x, y, rotat = '0', '0', '0'
    xs, ys = '1', '1'
    main = data_gc.get("main_wrists")
    sub = data_gc.get("sub_wrists")
    outline = data_gc.get("outline_wrists")

    z2 = data_gc.get("r_wrist")
    x_r, y_r, rotat_r = '0', '0', '0'
    xs_r, ys_r = '1', '1'
    main_r = data_gc.get("main_r_wrist")
    sub_r = data_gc.get("sub_r_wrist")
    outline_r = data_gc.get("outline_r_wrist")

    try:
        return (z1, x, y, rotat, xs, ys, main, sub, outline, z2, x_r, y_r, 
                rotat_r, xs_r, ys_r, main_r, sub_r, outline_r)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_wrists, e))
    
def fix_knees(data_gc: dict, lg: str) -> tuple:
    """
    Récupérer, transcrit les accessoires de genoux GC/GP et ses caractéristiques dans GN.
    Args:
        data_gc: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur des accessoires de genous GN avec caractéristiques.
    """
    z1 = data_gc.get("knees")
    x, y, rotat = '0', '0', '0'
    xs, ys = '1', '1'
    main = data_gc.get("main_knees")
    sub = data_gc.get("sub_knees")
    outline = data_gc.get("outline_knees")

    z2 = data_gc.get("r_knee")
    x_r, y_r, rotat_r = '0', '0', '0'
    xs_r, ys_r = '1', '1'
    main_r = data_gc.get("main_r_knee")
    sub_r = data_gc.get("sub_r_knee")
    outline_r = data_gc.get("outline_r_knee")

    if z1 == '21':
        z1 = '34'
    if z2 == '21':
        z2 = '34'

    try:
        return (z1, x, y, rotat, xs, ys, main, sub, outline, z2, x_r, y_r, 
                rotat_r, xs_r, ys_r, main_r, sub_r, outline_r)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_knees, e))
