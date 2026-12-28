### ----------------------------------------------------------------------- ###
                    ### Importation de fonction  ###
### ----------------------------------------------------------------------- ###

from app.services import erreur_fct

### ----------------------------------------------------------------------- ###
                ### Fonction de convertion pour le corps ###
### ----------------------------------------------------------------------- ###

def fix_icon(data_gc: dict, lg: str) -> str:
    """
    Récupére l'icône GC/GP pour GN.
    Args:
        data_gc: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        str: icône.
    """
    try:
        return str(data_gc.get("icon"))
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_icon, e))

def fix_xs_head_size_height(data_gc: dict, lg: str) -> tuple:
    """
    Transcrit l'échelle de la taille et de la tête de GC/GP dans GN.
    Args:
        data_gc: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: caractéristiques de la tête et de la taille.
    """
    dico_height_head_size = {
        '1': '1', '2': '2', '3': '2', '4': '3', '5': '4', '6': '4', '7': '5',
        '8': '5', '9': '6', '10': '6', '11': '35', '12': '36', '13': '36',
        '14': '37', '15': '37', '16': '38', '17': '39', '18': '39', '19': '40',
        '20': '40'
    }

    dico_xs = {
        '1': '1', '2': '2', '3': '3', '4': '3', '5': '3', '6': '4', '7': '5',
        '8': '5', '9': '6', '10': '6', '11': '35', '12': '36', '13': '36',
        '14': '37', '15': '37', '16': '38', '17': '39', '18': '39', '19': '40',
        '20': '40', '21': '34', '22': '33', '23': '32', '24': '31', '25': '30',
        '26': '7', '27': '8', '28': '9', '29': '10', '30': '11'
    }

    height = dico_height_head_size.get(data_gc.get("height"))
    head_size = dico_height_head_size.get(data_gc.get("head_size"))
    xs_height = dico_xs.get(data_gc.get("xs_height"))
    xs_head = dico_xs.get(data_gc.get('xs_head'))

    try:
        return height, xs_height, head_size, xs_head
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_xs_head_size_height, e))

def fix_pose(data_gc: dict, lg: str) -> tuple:
    """
    Récupére, transcrit les éléments de la pose et la peau GC/GP dans GN.
    Args:
        data_gc: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: caractéristiques de la pose et de la peau.
    """
    pose = data_gc.get("pose")
    rotat_head = data_gc.get("rotat_head")
    flip = data_gc.get("flip")
    rotat_pose = data_gc.get("rotat_pose")
    shadow = data_gc.get("shadow")
    main_shadow = data_gc.get("main_shadow")
    l_hand, r_hand = data_gc.get("l_hand"), data_gc.get("r_hand")

    if int(l_hand) in [23, 24, 26, 27, 31, 32]:
        l_hand = str(int(l_hand) + 22)
    elif int(l_hand) in [25, 29]:
        l_hand = str(int(l_hand) + 33)
    elif int(l_hand) in [26, 30]:
        l_hand = str(int(l_hand) + 31)

    if int(r_hand) in [23, 24, 26, 27, 31, 32]:
        r_hand = str(int(r_hand) + 22)
    elif int(r_hand) in [25, 29]:
        r_hand = str(int(r_hand) + 33)
    elif int(r_hand) in [26, 30]:
        r_hand = str(int(r_hand) + 31)

    head_layer = data_gc.get("face_layer_order")
    body_mark = feet_layer = '1'
    body_layer = '2'
    main_skin = data_gc.get("main_skin")
    outline_skin = data_gc.get("outline_skin")
    tint = data_gc.get("tint")
    main_tint = data_gc.get("main_tint")
    headshape = data_gc.get("chin")
    
    if headshape == "11":
        headshape = "21"
    elif headshape == "12":
        headshape = "11"
    
    try:
        return (
            pose, rotat_head, flip, rotat_pose, shadow, main_shadow, 
            l_hand, r_hand, head_layer, body_mark, feet_layer, body_layer,
            main_skin, outline_skin, tint, main_tint, headshape
            )
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_pose, e))
