### ----------------------------------------------------------------------- ###
                            ### Importations ###
### ----------------------------------------------------------------------- ###

    # Importations de modules internes
from app.services.json import la
from fct_fix import fix_color, fix_sub_hair, fix_outline

    # Importation de module externe


### ----------------------------------------------------------------------- ###
                ### Fonctions de convertion pour la tête ###
### ----------------------------------------------------------------------- ###

    # Hair #

def fix_front_hair(formulaire: dict, data_gl: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire les cheveux de devant GL dans GC.
    Args: 
        formulaire: réponses au formulaire du siteweb.
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Return: valeur des cheveux de devant GC avec caractéristiques.
    """
    a = data_gl.get("pfron")

    x, y , rotat = "0", "0", "0"
    xs, ys = "0", "0"
    main = fix_color(data_gl.get("haircolor"), data_gl, lg)
    sub = fix_sub_hair(formulaire, data_gl, lg)
    outline = fix_outline(data_gl.get("haircolor"), data_gl, lg)

    if a < 157:
        z = a
    else:
        z = a - 44
    
    try:
        return str(z), x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_front_hair")} {e}")
    
def fix_rear_hair(formulaire: dict, data_gl: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire les cheveux de vue de derrière GL dans GC.
    Args:
        formulaire: réponses au formulaire du siteweb.
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Return: valeur des cheveux de vue derrière GC avec caractéristiques.
    """
    a = data_gl.get("prear")

    main = fix_color(data_gl.get("haircolor"), data_gl, lg)
    sub = fix_sub_hair(formulaire, data_gl, lg)
    outline = fix_outline(data_gl.get("haircolor"), data_gl, lg)

    if a < 128:
        z = a
    elif 127 < a < 208 or 208 < a:
        z = a - 73
    elif a == 208:
        z = 132
    
    try:
        return str(z), main, sub, outline
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_rear_hair")} {e}")
    
def fix_back_hair(formulaire: dict, data_gl: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire les cheveux de derrière GL dans GC.
    Args:
        formulaire: réponses au formulaire du siteweb.
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Return: valeur des cheveux de derrière GC avec caractéristiques.
    """
    a = data_gl.get("pback")

    x, y , rotat = "0", "0", "0"
    xs, ys = "0", "0"
    main = fix_color(data_gl.get("haircolor"), data_gl, lg)
    sub = fix_sub_hair(formulaire, data_gl, lg)
    outline = fix_outline(data_gl.get("haircolor"), data_gl, lg)

    try:
        return a, x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_back_hair")} {e}")
    
def fix_ponytail(formulaire: dict, data_gl: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire les queues de cheval GL dans GC.
    Args:
        formulaire: réponses au formulaire du siteweb.
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Return: valeur des queues de cheval GC avec caractéristiques.
    """
    a = data_gl.get("pback")

    x, y , rotat = "0", "0", "0"
    xs, ys = "0", "0"
    main = fix_color(data_gl.get("haircolor"), data_gl, lg)
    sub = fix_sub_hair(formulaire, data_gl, lg)
    outline = fix_outline(data_gl.get("haircolor"), data_gl, lg)

    if a in ["67", "68"]:
        a = 0

    try:
        return a, x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_back_hair")} {e}")
    
def fix_ahoge(formulaire: dict, data_gl: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire la mèche rebelle GL dans GC.
    Args:
        formulaire: réponses au formulaire du siteweb.
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Return: valeur de la mèche rebelle GC avec caractéristiques.
    """
    a = int(data_gl.get("pback"))

    x, y , rotat = "0", "0", "0"
    xs, ys = "6", "6"
    main = fix_color(data_gl.get("haircolor"), data_gl, lg)
    sub = "000000"
    outline = fix_outline(data_gl.get("haircolor"), data_gl, lg)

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
        x, y = "12", "-8"
    elif a == 47:
        x, y = "-40", "-2"

    try:
        return str(a), x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_ahoge")} {e}")
    
def fix_eyes(data_gl: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire les yeux GL dans GC.
    Args:
        formulaire: réponses au formulaire du siteweb.
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Return: valeur des yeux GC avec caractéristiques.
    """
    a = data_gl.get("peyes")
    x, y, rotat = x_r, y_r, rotat_r ="0", "0", "0"
    xs, ys = xs_r, ys_r = "20", "20"
    main = fix_color(data_gl.get("peye1c"), data_gl, lg)
    main_r = fix_color(data_gl.get("peye2c"), data_gl, lg)
    sub = sub_r = "000000"
    outline = fix_outline(data_gl.get("peye1c"), data_gl, lg)
    outline_r = fix_color(data_gl.get("peye2c"), data_gl, lg)

    if a == 5:
        ys = ys_r = "5"
    if a in [6, 8]:
        xs = xs_r = "19"
    if a == 7:
        xs = xs_r = "18"
    if a == 9:
        xs = "19"
    if a in [10, 11]:
        x, xs_r = "2", "1"
    if a == 12:
        xs, x_r = "19", "2"
    if a == 13:
        x, xs, ys = "3", "19", "19"
        x_r, ys_r = "3", "19"
    if a == 14:
        x, x_r = "2", "3"
    if a == 15:
        ys = ys_r = "19"
    if a in [16, 17]:
        x = x_r = "2"
    if a == 20:
        x, xs, ys = "2", "19", "19"
        x_r, xs_r, ys_r = "2", "19", "19"
    if a == 21:
        x, xs, ys = "1", "19", "19"
        x_r, xs_r, ys_r = "1", "19", "19"
    if a == 22:
        x, xs, ys == "1", "19", "19"
        x_r, xs_r = "1", "19"
    if a == 23:
        x, xs, ys = "2", "19", "19"
        x_r, xs_r = "-1", "1"
    if a == 24:
        x, xs, ys = "2", "19", "19"
        x_r = "2"
    if a == 25:
        x, y, xs = "2", "1", "19"
        x_r, y_r, xs_r = "2", "1", "1"
    if a == 26:
        x, y, xs, ys = "2", "1", "19", "19"
        x_r, y_r, xs_r, ys_r = "1", "1", "19", "19"
    if a == 27:
        x, y, xs = "1", "-1", "19"
        x_r, y_r = "1", "-1"
    if a in [28, 29]:
        x, xs = "2", "19"
        xs_r = "19"
    if a == 30:
        x, y, xs = "4", "-1", "19"
        x_r, y_r, xs_r = "2", "-1", "1"
    if a == 31:
        x, y, xs = "1", "-1", "19"
        x_r, y_r, xs_r, ys_r = "2", "-1", "1", "1"
    if a == 32:
        x, xs, ys = "3", "19", "19"
        x_r = "1"
    if a == 33:
        y, xs, ys = "-2", "19", "19"
        x_r, y_r = "1", "-2"
    if a == 34:
        y, xs = "-1", "18"
        y_r, xs_r = "-1", "2"
    if a == 35:
        y, xs = "-1", "18"
        y_r, xs_r = "-1", "1"
    if a == 36:
        xs_r = "19"
    if a == 37:
        y, xs, ys = "1", "19", "19"
        xs_r, ys_r = "19", "19"
    if a == 38:
        x_r, y_r = "1", "1"
        x, y, xs, ys = "3", "1", "19", "19"
    if a == 39:
        x, y = "1", "2"
        y_r, ys = "2", "2"
    if a == 40:
        x, y = "1", "2"
        x_r, y_r = "1", "2"

    
    if a < 29 < a:
        z1 = z2 = a
    if a == 29:
        z1, z2 = 28, 29
    


    try:
        return (z1, x, y, rotat, xs, ys, main, sub, outline, z2, x_r, y_r, 
                rotat_r, xs_r, ys_r, main_r, sub_r, outline_r)
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_eyes")} {e}")
    
def fix_eyebrows(data_gl: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire les sourcils GL dans GC.
    Args:
        formulaire: réponses au formulaire du siteweb.
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Return: valeur des sourcils GC avec caractéristiques.
    """
    z1 = z2 = 0
    a = int(data_gl.get("pbrow"))
    x, y, rotat = x_r, y_r, rotat_r ="0", "0", "0"
    xs, ys = xs_r, ys_r = "0", "0"
    main = main_r = outline = outline_r = "000000"

    if a in [1, 2, 3]:
        z1 = z2 = 1

    if a == 2:
        y = y_r = "-4"
        rotat, rotat_r = "-12", "12"
    elif a == 3:
        y = y_r = "3"
    elif a == 4:
        z1 = z2 = 2
        y, y_r = "6", "8"
        xs = xs_r = "4"
        rotat, rotat_r = "24", "-24"
    elif a == 5:
        z1 = z2 = 3
        y = y_r = "5"

    try:
        return (str(z1), x, y, rotat, xs, ys, main, outline, str(z2), x_r, 
                y_r, rotat_r, xs_r, ys_r, main_r, outline_r)
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_eyes")} {e}")
    

    
def fix_pupils(data_gl: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire les pupilles GL dans GC.
    Args:
        formulaire: réponses au formulaire du siteweb.
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Return: valeur des pupilles GC avec caractéristiques.
    """
    z1 = z2 = data_gl.get("ppupi")
    x, y, rotat = x_r, y_r, rotat_r ="0", "0", "0"
    xs, ys = xs_r, ys_r = "0", "0"
    main = fix_color(data_gl.get("ppup1c"), data_gl, lg)
    main_r = fix_color(data_gl.get("ppup2c"), data_gl, lg)
    sub = sub_r = "000000"
    outline = fix_outline(data_gl.get("ppup1c"), data_gl, lg)
    outline_r = fix_color(data_gl.get("pup2c"), data_gl, lg)

    try:
        return (z1, x, y, rotat, xs, ys, main, sub, outline, z2, x_r, y_r, 
                rotat_r, xs_r, ys_r, main_r, sub_r, outline_r)
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_eyes")} {e}")
    
