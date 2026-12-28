### ----------------------------------------------------------------------- ###
                            ### Importations ###
### ----------------------------------------------------------------------- ###

    # Importation de fonction et dictionnaire
from app.services import erreur_fct, RA

### ----------------------------------------------------------------------- ###
                ### Fonctions pour faciliter la convertion ###
### ----------------------------------------------------------------------- ###

def fix_xs_ys(a: str, lg: str) -> str:
    """
    Transcrit l'échelle x et y GC/GP dans GN.
    Args:
        a: échelle x/y GC/GP.
        lg: langue du siteweb.
    Returns:
        str: échelle x/y GN.
    """
    if 12 > int(a):
        z = a
    else:
        z = str(int(a) + 20)

    try:
        return z
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_xs_ys, e))

def fix_bg_fg(data_gc: dict, lg: str) -> tuple:
    """
    Récupére les caractéristiques de l'arrière-plan et du premier plan GC/GP dans GN.
    Args:
        data_gc: dictionnaire des éléments du personnge.
        lg: langue du siteweb.
    Returns:
        tuple: caracteristiques de l'arrière-plan et du 
        premier plan dans GN.
    """
    bg = data_gc.get("bg")
    fg = data_gc.get("fg")
    x_bg = data_gc.get("x_bg")
    y_bg = data_gc.get("y_bg")
    xs_bg = fix_xs_ys(data_gc.get("xs_bg"), lg)
    ys_bg = fix_xs_ys(data_gc.get("ys_bg"), lg)
    tint_bg = data_gc.get("tint_bg")
    tint_fg = data_gc.get("tint_fg")
    bg_tint_color = data_gc.get("bg_tint_color")
    fg_tint_color = data_gc.get("fg_tint_color")
    main_bg = data_gc.get("main_bg")
    sub_bg = data_gc.get("sub_bg")

    try:
        return (bg, x_bg, y_bg, xs_bg, ys_bg, tint_bg, bg_tint_color, 
                main_bg, sub_bg, fg, tint_fg, fg_tint_color)
    except Exception as e:
        raise Exception(fix_bg_fg)
    
def create_message(data_gc: dict, lg: str) -> str:
    """
    Crée un message d'alerte sur les différences notables lors de la conversion.
    Args:
        data_gc: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        str: message d'alerte.
    """

    absence = ""
    difference = ""
    
    if int(data_gc.get("height")) in [2, 5, 7, 9, 10, 12, 14, 15, 17]:
        difference += f"\n{RA.get(lg).get("taille")}"
    if int(data_gc.get("ponytail")) == 63:
        difference += f"\n{RA.get(lg).get("ponytail")}"        
    if int(data_gc.get("eyes")) in [67, 23]:
        difference += f"\n{RA.get(lg).get("l_eye")}"
    if int(data_gc.get("r_eye")) in [67, 23]:
        difference += f"\n{RA.get(lg).get("r_eye")}"
    if int(data_gc.get("eyes")) != 0:
        difference += f"\n{RA.get(lg).get("l_iris")}"
    if int(data_gc.get("r_eye")) != 0:
        difference += f"\n{RA.get(lg).get("r_iris")}"
    difference += f"\n{RA.get(lg).get("pupils")}"
    for i in ["top", "middle1", "middle2", "bottom"]:
        if int(data_gc.get("acc_" + i)) in [239, 244, 246, 247, 249]:
            difference += f"\n{RA.get(lg).get("acc_" + i)}"
    if int(data_gc.get("mouth")) == 205:
        difference += f"\n{RA.get(lg).get("mouth")}"
    if int(data_gc.get("bg")) == 1:
        difference += f"\n{RA.get(lg).get("bg")}"
    if int(data_gc.get("eyes_highlight")) == 1:
        difference += f"\n{RA.get(lg).get("eyes_high")}"
        
    if int(data_gc.get("rear_hair")) in [91, 95]:
        absence += f"\n{RA.get(lg).get("rear_hair")}"
    if int(data_gc.get("back_hair")) == 59:
        absence += f"\n{RA.get(lg).get("back_hair")}"    
    if 141 <= int(data_gc.get("shirt")) <= 167:
        absence += f"\n{RA.get(lg).get("shirt")}"      
    if int(data_gc.get("socks")) == 131:
        absence += f"\n{RA.get(lg).get("l_sock")}"      
    if int(data_gc.get("r_sock")) == 131:
        absence += f"\n{RA.get(lg).get("r_sock")}"
    if int(data_gc.get("logoshirt")) in [45, 47]:
        absence += f"\n{RA.get(lg).get("logoshirt")}"
    if int(data_gc.get("front_effect")) != 0:
        absence += f"\n{RA.get(lg).get("front_effect")}"
    if int(data_gc.get("behind_effect")) != 0:
        absence += f"\n{RA.get(lg).get("behind_effect")}"

    message = ""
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
