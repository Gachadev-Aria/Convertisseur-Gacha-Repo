### ----------------------------------------------------------------------- ###
                            ### Importations ###
### ----------------------------------------------------------------------- ###

    # Importations de modules internes
from app.services.docjson import la
from app.services.gl_gc.fct_fix import fix_color

    # Importations de modules externes
from random import choice

### ----------------------------------------------------------------------- ###
                ### Fonctions de convertion pour les vêtements ###
### ----------------------------------------------------------------------- ###

###     Hats

def fix_hat(data_gl: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire les lunettes GL dans GC.
    Args:
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur des lunettes GC avec caractéristiques.
    """
    a = data_gl.get("phat")

    x, y , rotat = "0", "0", "0"
    xs, ys = "1", "1"
    main = fix_color(data_gl.get("phata"), data_gl, lg)
    sub = fix_color(data_gl.get("phatc"), data_gl, lg)
    outline = "020202"

    if (a in [22, 23, 29, 30, 32, 33, 45, 46, 50, 51, 53, 54, 56, 57, 59, 60, 61, 
              70, 71, 100] or 35 <= a <= 43 or 82 <= a <= 97 or (109 <= a <= 115 and a != 114)):
        z = 0
    if a <= 21:
        z = a
    if 24 <= a <= 28:
        z = a - 2
    if a == 31:
        z = 27
    if a == 34:
        z = 28
    if a == 44:
        z = 29
    if 47 <= a <= 49:
        z = a - 17
    if a == 52:
        z = 33
    if a == 55:
        z = 34
    if a == 58:
        z = 35
    if 62 <= a <= 69:
        z = a - 26
    if 72 <= a <= 81:
        z = a - 28
    if a in [98, 99] :
        z = a - 44
    if 101 <= a <= 108:
        z = a - 45
    if a == 114:
        z = 25
        main = sub = data_gl.get("phata")
    if a in [116, 117] :
        z = a - 52

    if a == 8:
        x = "10"
    if a == 9:
        y = "2"
    if a == 10:
        x = "4"
    if a == 11:
        x = "-4"
    if a == 12:
        x, y = "-2", "2"
    if a == 13:
        y = "-4"
    if a == 16:
        x = "6"
    if a in [19, 20]:
        y = "-2"
    
    try:
        return str(z), x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_hat")} {e}")
    
def fix_acc(type: str, data_gl: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire l'accessoire GL dans GC.
    Args:
        type: type d'accessoire, "top", "middle1", "middle2", "bottom".
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de l'accessoire GC avec caractéristiques.
    """  
    a = data_gl.get("pothe")
    x, y, rotat = "0", "0", "0"
    xs, ys = "1", "1"
    main = fix_color(data_gl.get("pothec"), data_gl, lg)
    sub = fix_color(data_gl.get("pothea"), data_gl, lg)
    outline = "020202"

    if type == "top":
        hat = data_gl.get("phat")
        z = 0

        if (hat in [22, 23, 29, 30, 32, 33, 45, 46, 50, 51, 53, 54, 56, 57, 59, 60, 61, 
              70, 71, 100] or 35 <= hat <= 43 or 82 <= hat <= 97 or 109 <= hat <= 115):
            main = fix_color(data_gl.get("phatc"), data_gl, lg)
            sub = fix_color(data_gl.get("phata"), data_gl, lg)
        if (hat in [22, 23, 29, 33, 45, 46, 50, 51, 53, 54, 56, 57, 59, 60, 61, 70, 71] 
            or 35 <= hat <= 43 or 82 <= hat <= 97):
            x, y = "2", "0"

        if hat in [22, 23]:
            z = hat + 31
        if hat == 29:
            z = 55
        if hat == 30:
            z = 56
            x, y = "2", "-2"
        if hat == 32:
            z = 57
            x, y = "2", "2"
        if hat == 33:
            z = 58
        if 35 <= hat <= 43:
            z = hat + 24
        if hat == 45:
            z = 52
        if hat == 46:
            z = 68
        if hat == 50:
            z = 51
        if hat == 51:
            z = 69
        if hat in [53, 54]:
            z = hat + 17
        if hat in [56, 57]:
            z = hat + 16
        if hat in [59, 60, 61]:
            z = hat + 15
        if hat == 70:
            z = 78
        if hat == 71:
            z = 77
        if 82 <= hat <= 97:
            z = hat + 3
        if hat == 100:
            z = 50
        if 109 <= hat <= 111:
            z = hat - 27
        if hat == 112:
            z = 81
            outline = sub
        if hat in [113, 114]:
            z = 80
            if hat == 114:
                main = sub = data_gl.get("phatc")
        if hat == 115:
            z = 79
        
    elif type == "middle1":

        z = a

        if 5 <= a <= 8:
            x, y = "2", "0"
        if a == 13:
            sub = outline
        if a == 16:
            outline = sub
        if a == 37:
            sub = main
        if a == 57:
            x, y = "-1", "-3"
        if a == 58:
            x, y, ys = "-1", "2", "2"
        
    elif type == "middle2":
        z = 0
        glasses = data_gl.get("pglas")

        if glasses in [15, 17, 18, 21, 25, 26, 45]:
            main = fix_color(data_gl.get("pglasc"), data_gl, lg)
            sub = fix_color(data_gl.get("pglasa"), data_gl, lg)

        if glasses == 15:
            z = 101
            sub = outline
            y = "6"
        if glasses in [17, 18]:
            z = glasses + 85
            y = "0"
            if glasses == 18:
                y, xs = "17", "20"
        if glasses == 21:
            z = 104
        if glasses in [25, 26]:
            z = glasses + 80
        if glasses == 45:
            z = 107
    
    else: # bottom
        z = 0
        glasses = data_gl.get("pglas")

        if glasses in [32, 33]:
            z = glasses + 76
            main = fix_color(data_gl.get("pglasc"), data_gl, lg)
            sub = fix_color(data_gl.get("pglasa"), data_gl, lg)

    try:
        return str(z), x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_acc")} {e}")
       
def fix_glasses(data_gl: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire les lunettes GL dans GC.
    Args:
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur des lunettes GC avec caractéristiques.
    """
    a = data_gl.get("pglas")

    x, y , rotat = "0", "0", "0"
    xs, ys = "1", "1"
    main = fix_color(data_gl.get("pglasa"), data_gl, lg)
    sub = fix_color(data_gl.get("pglasc"), data_gl, lg)
    outline = "020202"

    if a in [0, 15, 17, 18, 21, 25, 26, 27, 28, 29, 30, 32, 33, 45, 51, 52]:
        z = 0
    if a <= 14 or a == 16 or a in [19, 20, 22, 23, 24]:
        z = a
    if a == 31:
        z = 27
    if 34 <= a <= 44:
        z = a - 4
    if 46 <= a <= 50:
        z = a - 5

    try:
        return str(z), x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_glasses")} {e}")

###     Accessories

def fix_face_acc(type: str, data_gl: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire l'accessoire du visage GL dans GC.
    Args:
        type: type d'accessoire du visage, "top", "middle", "bottom".
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de l'accessoire du visage GC avec caractéristiques.
    """

    a = data_gl.get("pacce")
    x, y, rotat = "0", "0", "0"
    xs, ys = "1", "1"
    main = fix_color(data_gl.get("paccec"), data_gl, lg)
    sub = fix_color(data_gl.get("paccea"), data_gl, lg)
    outline = "020202"

    if type == "top":
        bouche = data_gl.get("pmout")
        glasses = data_gl.get("pglas")
        z = 0
        if bouche == 76:
            z = 99
            x = "-2"
            main = "F3A050"
            sub = "B1522F"
        if glasses in [51, 52]:
            z = glasses + 49
            y = "-2"
            main = fix_color(data_gl.get("pglasc"), data_gl, lg)

    elif type == "middle":
        if a in [0, 19, 41, 56, 65, 66, 67, 68, 69]:
            z = 0
        if a <= 40:
            z = a
        if 42 <= a <= 55:
            z = a - 1
        if 57 <= a <= 64:
            z = a - 2
        if 70 <= a:
            z = a - 7

        if a == 36:
            sub = "333333"
        if a == 43:
            outline = main
        if a in [57, 58, 59, 60, 61, 70, 71, 72, 73, 74]:
            main = "020202"
        if a == 64:
            outline = sub   
        
    else: # bottom
        z = 0

    try: # bottom
        return str(z), x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_face_acc")} {e}")
    
def fix_scarf(type: str, data_gl: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire l'écharpe GL dans GC.
    Args:
        type: type d'accessoire du visage, "top", "bottom".
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de l'écharpe GC avec caractéristiques.
    """

    a = data_gl.get("pscar")
    x, y, rotat = "0", "1", "0"
    xs, ys = "1", "1"
    main = fix_color(data_gl.get("pscarc"), data_gl, lg)
    sub = fix_color(data_gl.get("pscara"), data_gl, lg)
    outline = "020202"

    if type == "top":

        if a <= 52:
            z = a
        if a == 53:
            z = 52
        if 54 <= a:
            z = a - 1
    
    else: # bottom
        z = 0
        shirt = data_gl.get("pshir")

        if shirt == 98:
            z = 38
            main = "333333"

    try: # bottom
        return str(z), main, sub, outline
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_scarf")} {e}")

def fix_logoshirt(data_gl: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire le logo sur le haut GL dans GC.
    Args:
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur du logo GC avec caractéristiques.
    """
    z = 0
    pose = 1
    a = data_gl.get("pshir")
    main = fix_color(data_gl.get("pglasa"), data_gl, lg)

    if a == 32:
        z = 36
        pose = 5

    try:
        return str(z), str(pose), main
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_logoshirt")} {e}")

###     Upper

def fix_shirt(data_gl: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire le haut GL dans GC.
    Args:
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur du haut GC avec caractéristiques.
    """

    a = data_gl.get("pshir")
    main = fix_color(data_gl.get("pshirc"), data_gl, lg)
    sub = fix_color(data_gl.get("pshira"), data_gl, lg)
    outline = "020202"

    if a in [68, 69, 74, 88, 97, 99]:
        z = 1
    if a <= 14:
        z = a
    if 15 <= a <= 18 or a in [34, 35, 36]:
        z = 12
    if 19 <= a <= 22 or a == 84:
        z = 9
    if 23 <= a <= 25 or a in [30, 31]:
        z = 6
    if a in [26, 27, 28]:
        z = 27
    if a in [29, 43]:
        z = 1
    if a == 32:
        z = 15
    if a == 33:
        z = 4
    if 37 <= a <= 42:
        z = a - 21
    if 44 <= a <= 47 or a in [49, 50]:
        z = a - 22
    if a == 48:
        z = 2
    if a == 51:
        z = 28
    if a in [53, 93, 96]:
        z = 7
    if a in [55, 56, 58]:
        z = 31
    if a == 57:
        z = 32
    if 59 <= a <= 67:
        z = a - 26
    if 70 <= a <= 73:
        z = a - 27
    if a in [75, 76]:
        z = a - 29
    if a in [77, 78]:
        z = 54
    if 79 <= a <= 83:
        z = a - 31
    if 85 <= a <= 92 and a != 88:
        z = a - 32
    if a == 94:
        z = 49
    if a == 95:
        z = 61
    if a == 98:
        z = 100
        sub = "FFF087"
    if a == 100:
        z = 63
    if a == 77:
        z = 3
    if a == 84:
        z = 40
    if a in [93, 94]:
        z = a - 52
    if a == 98:
        z = 2
       
    if 15 <= a <= 25 or a in [29, 30, 31, 33, 53, 93, 98]:
        main = fix_color(data_gl.get("pshira"), data_gl, lg)
    if a in [26, 76, 98]:
        sub = fix_color(data_gl.get("pshirc"), data_gl, lg)

    try:
        return str(z), main, sub, outline
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_shirt")} {e}")

def fix_jacket(data_gl: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire le haut GL dans GC en veste.
    Args:
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de la veste GC avec caractéristiques.
    """
    a = data_gl.get("pshir")
    main = fix_color(data_gl.get("pshirc"), data_gl, lg)
    sub = fix_color(data_gl.get("pshira"), data_gl, lg)
    outline = "020202"
    z = 0
    
    if a in [15, 19, 54]:
        sub = main

    if a in [15, 19]:
        z = 25
    if a in [16, 20]:
        z = 11
    if a in [17, 18]:
        z = a - 4
    if a in [21, 22]:
        z = a - 8
    if a == 23:
        z = 27
    if a in [24, 25]:
        z = a - 21
    if a in [29, 30]:
        z = 29
    if a == 31:
        z = 30
    if a == 33:
        z = 12
    if a in [34, 35, 36]:
        z = a - 13
        if a == 36:
            main = fix_color(data_gl.get("pshira"), data_gl, lg)
            sub = fix_color(data_gl.get("pshirc"), data_gl, lg)
    if a == 54:
        z = 36
    if a == 78:
        z = 3
        sub = main

    try:
        return str(z), main, sub, outline
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_jacket")} {e}")

def fix_sleeves(data_gl: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire les manches GL dans GC.
    Args:
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur des manches GC avec caractéristiques.
    """
    a = data_gl.get("pslee")
    main = main_r = fix_color(data_gl.get("psleec"), data_gl, lg)
    sub = sub_r = fix_color(data_gl.get("psleea"), data_gl, lg)
    outline = outline_r =  "020202"

    if a in [5, 11, 28, 40, 53]:
        z1 = z2 = 0

    if a <= 4:
        z1 = z2 = a
    if 6 <= a <= 9:
        z1 = z2 = a - 1
    if a == 10:
        z1 = z2 = 26
    if 12 <= a <= 27:
        z1 = z2 = a - 3
    if a == 29:
        z1 = z2 = 35
    if 30 <= a <= 39 or (44 <= a and a != 53):
        z1 = z2 = a - 5
    if a == 41:
        z1 = z2 = 48
    if a == 42:
        z1 = z2 = 37
    if a == 43:
        z1 = z2 = 36    

    try:
        return str(z1), main, sub, outline, str(z2), main_r, sub_r, outline_r
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_sleeves")} {e}")

def fix_belt_skirt(type: str, data_gl: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire l'accessoire du visage GL dans GC.
    Args:
        type: type de ceinture/jupe, "top", "bottom".
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de l'accessoire du visage GC avec caractéristiques.
    """

    a = data_gl.get("pbelt")
    main = fix_color(data_gl.get("pbeltc"), data_gl, lg)
    sub = fix_color(data_gl.get("pbelta"), data_gl, lg)
    outline = "020202"

    if type == "top":
        z = 0
        shirt = data_gl.get("pshir")

        if shirt in [15, 19, 60, 62, 76]:
            main = fix_color(data_gl.get("pshirc"), data_gl, lg)
            sub = fix_color(data_gl.get("pshira"), data_gl, lg)

        if shirt in [15, 19, 62, 100]:
            z = 35
        if shirt == 60:
            z = 73
        if shirt == 76:
            z = 72
        if shirt in [93, 95]:
            z = shirt - 25
            sub = "EEE9FF"
        if shirt == 94:
            z = 69
            sub = "FFFFFF"
        if shirt == 96:
            z = 42
        
    else:
        z = a
        pants = data_gl.get("ppant")

        if a == 58:
            sub = main

        if z == 0 and pants == 42:
            z = 93
            main = fix_color(data_gl.get("ppantc"), data_gl, lg)
            sub = fix_color(data_gl.get("ppanta"), data_gl, lg)


    try: # bottom
        return str(z), main, sub, outline
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_belt_skirt")} {e}")
    
###     Lower

def fix_pants(data_gl: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire le pantalon GL dans GC.
    Args:
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur du pantalon GC avec caractéristiques.
    """
    a = data_gl.get("ppant")
    main = main_r = fix_color(data_gl.get("ppantc"), data_gl, lg)
    sub = sub_r = fix_color(data_gl.get("ppanta"), data_gl, lg)
    outline = outline_r =  "020202"

    if a in [0, 1, 2]:
        z1 = z2 = a
    if 3 <= a <= 10 or a in [21, 23, 24, 27, 28, 29, 30, 33, 35, 37, 40, 41, 44, 51, 52]:
        z1 = z2 = 22
    if a in [11, 12]:
        z1 = z2 = 16
    if a in [13, 14]:
        z1 = z2 = 17
    if a in [15, 16, 17]:
        z1 = z2 = a + 3
    if a in [18, 19, 20]:
        z1 = z2 = a - 15
    if a == 26:
        z1 = z2 = 6
    if a in [22, 25, 43]:
        z1 = z2 = 26
    if a in [31, 32, 36, 46]:
        z1 = z2 = 23
    if a == 34:
        z1 = z2 = 7
    if a == 38:
        z1 = z2 = 21
    if a == 39:
        z1 = z2 = 25
    if a == 42:
        z1 = z2 = 14
    if a in [47, 48]:
        z1 = z2 = a - 35
    if a in [49, 50]:
        z1 = z2 = a - 39
    if a == 52:
        z1 = z2 = 9
    if a == 54:
        z1 = z2 = 27

    if (a in [1, 33, 34, 35, 37, 38, 40, 41, 44, 51, 52, 54] or 21 <= a <= 30 or 
        (3 <= a <= 13 and a not in [9, 12])):
        sub = sub_r = main

    try:
        return str(z1), main, sub, outline, str(z2), main_r, sub_r, outline_r
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_pants")} {e}")
    
def fix_socks(data_gl: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire le pantalon avec chaussettes GL dans GC.
    Args:
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur des chaussettes GC avec caractéristiques.
    """
    a = data_gl.get("ppant")
    shoes = data_gl.get("pshoe")
    main = main_r = fix_color(data_gl.get("ppantc"), data_gl, lg)
    sub = sub_r = fix_color(data_gl.get("ppanta"), data_gl, lg)
    outline = outline_r =  "020202"

    z1 = z2 = 0

    if a in [1, 2, 20, 34, 49, 50]:
        z1 = z2 = 5
    if a in [3, 17, 25, 32, 47, 48]:
        z1 = z2 = 3
    if a in [4, 13, 35, 39]:
        z1 = z2 = 2
    if a == 5:
        z1 = z2 = 18
    if a in [6, 41]:
        z1 = z2 = 17
    if a == 7:
        z1 = z2 = 33
    if a == 8:
        z1 = z2 = 32
    if a == 9:
        z1 = z2 = 42
    if a == 10:
        z1 = z2 = 52
    if a in [11, 26, 27, 54]:
        z1 = z2 = 4
    if a in [22, 30, 46]:
        z1 = z2 = 1
    if a == 23:
        z1 = z2 = 7
    if a == 24:
        z1 = z2 = 57
    if a in [28, 29]:
        z1 = z2 = a - 6
    if a in [33, 53]:
        z1 = z2 = 118
    if a == 36:
        z1 = z2 = 122
    if a == 37:
        z1 = z2 = 61
    if a == 40:
        z1 = z2 = 121
    if a == 44:
        z1 = z2 = 106
    if a == 45:
        z1 = z2 = choice([22, 23])
    if a == 51:
        z1 = z2 = 78

    if z1 == z2 == 0 and shoes in [18, 19]:
        z1 = z2 = 5
        main = fix_color(data_gl.get("pshoec"), data_gl, lg)

    if a in [1, 2, 13, 24, 27, 30, 36, 53]:
        sub = sub_r = main
    if a in [11, 20, 26, 34, 39, 46, 47, 48, 49, 50]:
        main = main_r = sub

    
    try:
        return str(z1), main, sub, outline, str(z2), main_r, sub_r, outline_r
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_socks")} {e}")
    
def fix_shoes(data_gl: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire les chaussures GL dans GC.
    Args:
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur des chaussures GC avec caractéristiques.
    """
    a = data_gl.get("pshoe")
    main = main_r = fix_color(data_gl.get("pshoec"), data_gl, lg)
    sub = sub_r = fix_color(data_gl.get("pshoea"), data_gl, lg)
    outline = outline_r =  "020202"

    if a <= 4:
        z1 = z2 = a
    if a in [5, 6]:
        z1 = z2 = a + 49
    if 7 <= a:
        z1 = z2 = a - 2
    
    try:
        return str(z1), main, sub, outline, str(z2), main_r, sub_r, outline_r
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_shoes")} {e}")
    
###     Other

def fix_cape(data_gl: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire la cape GL dans GC.
    Args:
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de la cape GC avec caractéristiques.
    """

    a = data_gl.get("pcape")
    x, y, rotat = "0", "0", "0"
    xs, ys = "1", "1"
    main = fix_color(data_gl.get("pcapec"), data_gl, lg)
    sub = fix_color(data_gl.get("pcapea"), data_gl, lg)
    outline = "020202"

    z = a

    if a in [17, 28, 29, 36]:
        outline = sub

    try:
        return str(z), x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_cape")} {e}")

def fix_tail(data_gl: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire la queue GL dans GC.
    Args:
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de la queue GC avec caractéristiques.
    """
    a = data_gl.get("ptail")
    x, y, rotat = "0", "0", "0"
    xs, ys = "1", "1"
    main = fix_color(data_gl.get("ptailc"), data_gl, lg)
    sub = fix_color(data_gl.get("ptaila"), data_gl, lg)
    outline = "020202"

    z = a

    try:
        return str(z), x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_cape")} {e}")

def fix_wings(data_gl: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire les ailes GL dans GC.
    Args:
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur des ailes GC avec caractéristiques.
    """
    a = data_gl.get("pwing")
    x, y, rotat = "0", "0", "0"
    xs, ys = "1", "1"
    main = main_r = fix_color(data_gl.get("pwingc"), data_gl, lg)
    sub = sub_r = fix_color(data_gl.get("pwinga"), data_gl, lg)
    outline = outline_r =  "020202"

    z1 = z2 = a

    try:
        return (str(z1), main, sub, outline, str(z2), main_r, sub_r, outline_r, 
                x, y, rotat, xs, ys)
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_gloves")} {e}")

def fix_gloves(data_gl: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire les gants GL dans GC.
    Args:
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur des gants GC avec caractéristiques.
    """
    a = data_gl.get("pglov")
    main = main_r = fix_color(data_gl.get("pglovc"), data_gl, lg)
    sub = sub_r = fix_color(data_gl.get("pglova"), data_gl, lg)
    outline = outline_r =  "020202"

    if a <= 11:
        z1 = z2 = a
    elif a in [13, 14]:
        z1 = z2 = 12
    elif a in [26, 27, 28]:
        z1 = z2 = a - 13
    elif a == 30:
        z1 = z2 = 16
    elif a == 35:
        z1 = z2 = 17
    else:
        z1 = z2 = 0

    try:
        return str(z1), main, sub, outline, str(z2), main_r, sub_r, outline_r
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_gloves")} {e}")
    
###     Extra

def fix_shoulders(data_gl: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire les manches avec accessoires
    d'épaule GL dans GC.
    Args:
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de les accessoire d'épaules GC avec caractéristiques.
    """
    sleeves = data_gl.get("pslee")
    main = main_r = fix_color(data_gl.get("psleec"), data_gl, lg)
    sub = sub_r = fix_color(data_gl.get("psleea"), data_gl, lg)
    outline = outline_r =  "020202"

    if sleeves == 5:
        z1 = z2 = 4
        outline = outline_r = sub
    elif sleeves in [9, 10]:
        z1 = z2 = 2
        main = main_r = sub = sub_r = fix_color(data_gl.get("psleea"), data_gl, lg)
    elif sleeves in [11, 26]:
        z1 = z2 = 2
        main = main_r = fix_color(data_gl.get("psleea"), data_gl, lg)
        sub = sub_r = fix_color(data_gl.get("psleec"), data_gl, lg)
    elif sleeves == 28:
        z1 = z2 = 7
    elif sleeves == 40:
        z1 = z2 = 8
    elif sleeves == 48:
        z1 = z2 = 9
        sub = sub_r = main
    else:
        z1 = z2 = 0
    
    try:
        return str(z1), main, sub, outline, str(z2), main_r, sub_r, outline_r
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_shoulders")} {e}")

def fix_wrists(data_gl: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire les gants GL dans GC.
    Args:
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de l'accessoire de poignets GC avec caractéristiques.
    """
    a = data_gl.get("pglov")
    main = main_r = fix_color(data_gl.get("pglovc"), data_gl, lg)
    sub = sub_r = fix_color(data_gl.get("pglova"), data_gl, lg)
    outline = outline_r =  "020202"

    if a == 14:
        z1 = z2 = 9
    elif 15 <= a <= 19:
        z1 = z2 = a - 14
    elif a == 20:
        z1 = z2 = 7
    elif a == 23:
        z1 = z2 = 11
    elif a == 24:
        z1 = z2 = 10
    elif a == 25:
        z1 = z2 = 8
    elif a == 29:
        z1 = z2 = 12
    elif a == 31:
        z1, z2 = 13, 14
    elif a == 32:
        z1 = z2 = 6
    elif a in [33, 34]:
        z1 = z2 = a - 18
    else:
        z1 = z2 = 0

    try:
        return str(z1), main, sub, outline, str(z2), main_r, sub_r, outline_r
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_wrists")} {e}")
    
def fix_knees(data_gl: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire les pantalons avec 
    accessoires de genous GL dans GC.
    Args:
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur des accessoires de genous GC avec caractéristiques.
    """
    a = data_gl.get("ppant")
    main = main_r = fix_color(data_gl.get("ppantc"), data_gl, lg)
    sub = sub_r = fix_color(data_gl.get("ppanta"), data_gl, lg)
    outline = outline_r =  "020202"

    if a == 22:
        z1 = z2 = 2
        sub = sub_r = main
    elif a == 53:
        z1 = z2 = 3
        main = main_r = sub
    else:
        z1 = z2 = 0

    try:
        return str(z1), main, sub, outline, str(z2), main_r, sub_r, outline_r
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_knees")} {e}")
    
