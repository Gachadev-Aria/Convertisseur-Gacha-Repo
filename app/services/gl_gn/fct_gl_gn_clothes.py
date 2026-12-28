### ----------------------------------------------------------------------- ###
                            ### Importations ###
### ----------------------------------------------------------------------- ###

    # Importations de fonctions
from app.services import erreur_fct
from app.services.gl_gn.fct_fix import fix_color

    # Importations d'un module externe
from random import choice

### ----------------------------------------------------------------------- ###
                ### Fonctions de convertion pour les vêtements ###
### ----------------------------------------------------------------------- ###

###     Hats

def fix_hat(data_gl: dict, typeh: str, lg: str) -> tuple:
    """
    Transcrit les lunettes GL dans GN.
    Args:
        data_gl: dictionnaire des données du personnage.
        typeb: "1" pour le 1er chapeau et "2" pour le 2nd.
        lg: langue du site web.
    Returns:
        tuple: valeur des lunettes GN avec caractéristiques.
    """
    if typeh == 1:
        a = data_gl.get("phat")

        x, y , rotat = "0", "0", "0"
        xs, ys = "1", "1"
        main = fix_color(data_gl.get("phata"), lg)
        sub = fix_color(data_gl.get("phatc"), lg)
        outline = "020202"

        if (a in [22, 23, 29, 30, 32, 33, 45, 46, 50, 51, 53, 54, 56, 57, 59, 60, 61, 
                    70, 71, 100] or 35 <= a <= 43 or 82 <= a <= 97 or (109 <= a <= 115 and a != 114)):
            z = 0
        elif a <= 21:
            z = a
        elif 24 <= a <= 28:
            z = a - 2
        elif a == 31:
            z = 27
        elif a == 34:
            z = 28
        elif a == 44:
            z = 29
        elif 47 <= a <= 49:
            z = a - 17
        elif a == 52:
            z = 33
        elif a == 55:
            z = 34
        elif a == 58:
            z = 35
        elif 62 <= a <= 69:
            z = a - 26
        elif 72 <= a <= 81:
            z = a - 28
        elif a in [98, 99] :
            z = a - 44
        elif 101 <= a <= 108:
            z = a - 45
        elif a == 114:
            z = 25
            main = sub = fix_color(data_gl.get("phata"))
        elif a in [116, 117] :
            z = a - 52

        if a == 8:
            x = "10"
        elif a == 9:
            y = "2"
        elif a == 10:
            x = "4"
        elif a == 11:
            x = "-4"
        elif a == 12:
            x, y = "-2", "2"
        elif a == 13:
            y = "-4"
        elif a == 16:
            x = "6"
        elif a in [19, 20]:
            y = "-2"

    else:
        z = '0'
        x, y, rotat = '0', '0', '0'
        xs, ys = '1', '1'
        main = sub = 'FFFFFF'
        outline = '020202'
    
    try:
        return str(z), x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_hat, e))
    
def fix_acc(type: str, data_gl: dict, lg: str) -> tuple:
    """
    Transcrit l'accessoire GL dans GN.
    Args:
        type: type d'accessoire, "1", "2", "3", "4".
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur de l'accessoire GN avec caractéristiques.
    """  
    a = data_gl.get("pothe")
    x, y, rotat = "0", "0", "0"
    xs, ys = "1", "1"
    main = fix_color(data_gl.get("pothec"), lg)
    sub = fix_color(data_gl.get("pothea"), lg)
    outline = "020202"

    if type == "1":
        hat = data_gl.get("phat")
        z = 0

        if (hat in [22, 23, 29, 30, 32, 33, 45, 46, 50, 51, 53, 54, 56, 57, 59, 60, 61, 
              70, 71, 100] or 35 <= hat <= 43 or 82 <= hat <= 97 or 109 <= hat <= 115):
            main = fix_color(data_gl.get("phatc"), lg)
            sub = fix_color(data_gl.get("phata"), lg)
        elif (hat in [22, 23, 29, 33, 45, 46, 50, 51, 53, 54, 56, 57, 59, 60, 61, 70, 71] 
            or 35 <= hat <= 43 or 82 <= hat <= 97):
            x, y = "2", "0"

        if hat in [22, 23]:
            z = hat + 31
        elif hat == 29:
            z = 55
        elif hat == 30:
            z = 56
            x, y = "2", "-2"
        elif hat == 32:
            z = 57
            x, y = "2", "2"
        elif hat == 33:
            z = 58
        elif 35 <= hat <= 43:
            z = hat + 24
        elif hat == 45:
            z = 52
        elif hat == 46:
            z = 68
        elif hat == 50:
            z = 51
        elif hat == 51:
            z = 69
        elif hat in [53, 54]:
            z = hat + 17
        elif hat in [56, 57]:
            z = hat + 16
        elif hat in [59, 60, 61]:
            z = hat + 15
        elif hat == 70:
            z = 78
        elif hat == 71:
            z = 77
        elif 82 <= hat <= 97:
            z = hat + 3
        elif hat == 100:
            z = 50
        elif 109 <= hat <= 111:
            z = hat - 27
        elif hat == 112:
            z = 81
            outline = sub
        elif hat in [113, 114]:
            z = 80
            if hat == 114:
                main = sub = data_gl.get("phatc")
        elif hat == 115:
            z = 79
        
    elif type == "2":

        z = a

        if 5 <= a <= 8:
            x, y = "2", "0"
        elif a == 13:
            sub = outline
        elif a == 16:
            outline = sub
        elif a == 37:
            sub = main
        elif a == 57:
            x, y = "-1", "-3"
        elif a == 58:
            x, y, ys = "-1", "2", "2"
        
    elif type == "3":
        z = 0
        glasses = data_gl.get("pglas")

        if glasses in [15, 17, 18, 21, 25, 26, 45]:
            main = fix_color(data_gl.get("pglasc"), lg)
            sub = fix_color(data_gl.get("pglasa"), lg)

        elif glasses == 15:
            z = 101
            sub = outline
            y = "6"
        elif glasses in [17, 18]:
            z = glasses + 85
            y = "0"
            if glasses == 18:
                y, xs = "17", "20"
        elif glasses == 21:
            z = 104
        elif glasses in [25, 26]:
            z = glasses + 80
        elif glasses == 45:
            z = 107
    
    else: # bottom
        z = 0
        glasses = data_gl.get("pglas")

        if glasses in [32, 33]:
            z = glasses + 76
            main = fix_color(data_gl.get("pglasc"), lg)
            sub = fix_color(data_gl.get("pglasa"), lg)

    try:
        return str(z), x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_acc, e))
       
def fix_glasses(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit les lunettes GL dans GN.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur des lunettes GN avec caractéristiques.
    """
    a = data_gl.get("pglas")

    x, y , rotat = "0", "0", "0"
    xs, ys = "1", "1"
    main = fix_color(data_gl.get("pglasa"), lg)
    sub = fix_color(data_gl.get("pglasc"), lg)
    outline = "020202"

    if a in [0, 15, 17, 18, 21, 25, 26, 27, 28, 29, 30, 32, 33, 45, 51, 52]:
        z = 0
    elif a <= 14 or a == 16 or a in [19, 20, 22, 23, 24]:
        z = a
    elif a == 31:
        z = 27
    elif 34 <= a <= 44:
        z = a - 4
    elif 46 <= a <= 50:
        z = a - 5

    try:
        return str(z), x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_glasses, e))

###     Accessories

def fix_face_acc(type: str, data_gl: dict, lg: str) -> tuple:
    """
    Transcrit l'accessoire du visage GL dans GN.
    Args:
        type: type d'accessoire du visage, "top", "middle", "bottom", "4".
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur de l'accessoire du visage GN avec caractéristiques.
    """

    a = data_gl.get("pacce")
    x, y, rotat = "0", "0", "0"
    xs, ys = "1", "1"
    main = fix_color(data_gl.get("paccec"), lg)
    sub = fix_color(data_gl.get("paccea"), lg)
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
        elif glasses in [51, 52]:
            z = glasses + 49
            y = "-2"
            main = fix_color(data_gl.get("pglasc"), lg)

    elif type == "middle":
        if a in [0, 19, 41, 56, 65, 66, 67, 68, 69]:
            z = 0
        elif a <= 40:
            z = a
        elif 42 <= a <= 55:
            z = a - 1
        elif 57 <= a <= 64:
            z = a - 2
        elif 70 <= a:
            z = a - 7

        if a == 36:
            sub = "333333"
        elif a == 43:
            outline = main
        elif a in [57, 58, 59, 60, 61, 70, 71, 72, 73, 74]:
            main = "020202"
        elif a == 64:
            outline = sub   
        
    else: #bottom, 4
        z = 0

    try:
        return str(z), x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_face_acc, e))
    
def fix_scarf(type: str, data_gl: dict, lg: str) -> tuple:
    """
    Transcrit l'écharpe GL dans GN.
    Args:
        type: type d'accessoire du visage, "top", "bottom".
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur de l'écharpe GN avec caractéristiques.
    """
    a = data_gl.get("pscar")
    x, y, rotat = '0', '0', '0'
    xs, ys = '1', '1'
    main = fix_color(data_gl.get("pscarc"), lg)
    sub = fix_color(data_gl.get("pscara"), lg)
    outline = "020202"

    if type == "top":
        if a <= 52:
            z = a
        elif a == 53:
            z = 191
        elif 54 <= a:
            z = a - 1
    
    else: # bottom
        z = 0

    try:
        return str(z), x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_scarf, e))

def fix_logoshirt(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit le logo sur le haut GL dans GN.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur du logo GN avec caractéristiques.
    """
    z = 0
    x, y, rotat = '0', '0', '0'
    xs, ys = '1', '1'
    a = data_gl.get("pshir")
    main = sub = fix_color(data_gl.get("pshira"), lg)
    outline = '020202'
    pose = 1


    if a == 32:
        z = 36
        pose = 5

    try:
        return str(z), str(pose), x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_logoshirt, e))

###     Upper

def fix_shirt(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit le haut GL dans GN.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur du haut GN avec caractéristiques.
    """

    a = data_gl.get("pshir")
    z = 0
    x, y, rotat = x_b, y_b, rotat_b = '0', '0', '0'
    xs, ys = xs_b, ys_b = '1', '1'
    main = fix_color(data_gl.get("pshirc"), lg)
    sub = fix_color(data_gl.get("pshira"), lg)
    outline = "020202"


    if a <= 14:
        z = a
    elif 15 <= a <= 18:
        z = 12
    elif 19 <= a <= 22 or a == 84:
        z = 9
    elif 23 <= a <= 25 or a in [30, 43]:
        z = 6
    elif a in [26, 27, 28]:
        z = 27
    elif a == 31:
        z = 213
    elif a == 32:
        z = 15
    elif a == 33:
        z = 4
    elif 37 <= a <= 42:
        z = a - 21
    elif 44 <= a <= 47 or a in [49, 50]:
        z = a - 22
    elif a == 48:
        z = 222
    elif a in [51, 52, 53]:
        z = a - 23
    elif a in [54, 93]:
        z = 7
    elif a in [96]:
        z = 7
    elif a in [55, 56]:
        z = 31
    elif a == 57:
        z = 32
    elif a in [58, 59]:
        z = a + 140
    elif 60 <= a <= 67:
        z = a - 26
    elif a in [68, 69]:
        z = a + 132
    elif 70 <= a <= 72:
        z = a - 28
    elif a == 73:
        z = 202
    elif a == 74:
        z = 204
    elif a in [75, 76]:
        z = a - 29
    elif a in [77, 78]:
        z = a + 137
    elif 79 <= a <= 83:
        z = a - 31
    elif a == 84:
        z = 207
    elif 85 <= a <= 92:
        z = a - 32
    elif a == 94:
        z = 49
    elif a == 95:
        z = 61
    elif a in [96, 97]:
        z = a + 34
        y = '3'
    elif a in [98, 99, 100]:
        z = a + 12

    if a in [26, 27, 28, 50, 94]:
        xs_b = '21'
       
    if 15 <= a <= 25 or a in [30, 33, 53, 93]:
        main = fix_color(data_gl.get("pshira"), lg)
    elif a in [26, 76]:
        sub = fix_color(data_gl.get("pshirc"), lg)
    elif a == 27:
        main = sub = fix_color(data_gl.get("pshira"), lg)
    elif a == 29:
        main = fix_color(data_gl.get("pshira"), lg)
        sub = fix_color(data_gl.get("pshirc"), lg)
    elif a == 56:
        main = sub = fix_color(data_gl.get("pshirc"), lg)

    try:
        return str(z), x, y, rotat, xs, ys, x_b, y_b, rotat_b, xs_b, ys_b, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_shirt, e))

def fix_jacket(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit le haut GL dans GN en veste.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur de la veste GN avec caractéristiques.
    """
    a = data_gl.get("pshir")
    x, y, rotat = x_b, y_b, rotat_b = '0', '0', '0'
    xs, ys = xs_b, ys_b = '1', '1'
    main = fix_color(data_gl.get("pshirc"), lg)
    sub = fix_color(data_gl.get("pshira"), lg)
    outline = "020202"
    z = 0
    
    if a in [15, 19, 54, 26, 27, 28, 29, 30]:
        sub = main
    elif a in [56]:
        main = sub

    if a in [15, 19]:
        z = 25
    elif a in [16, 20]:
        z = 11
    elif a in [17, 18]:
        z = a - 4
    elif a in [21, 22]:
        z = a - 8
    elif a == 23:
        z = 27
    elif a in [24, 25]:
        z = a - 21
    elif a in [26, 27, 28]:
        z = a + 92
    elif a in [29, 30]:
        z = 29
    elif a == 33:
        z = 12
    elif a in [34, 35, 36]:
        z = a - 13
        if a == 36:
            main = fix_color(data_gl.get("pshira"), lg)
            sub = fix_color(data_gl.get("pshirc"), lg)
    elif a == 43:
        z = 35
    elif a == 54:
        z = 36
    elif a == 56:
        z = 37
    elif a in [93, 94]:
        z = a - 52
        xs = '2'

    try:
        return str(z), x, y, rotat, xs, ys, x_b, y_b, rotat_b, xs_b, ys_b, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_jacket, e))

def fix_sleeves(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit les manches GL dans GN.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur des manches GN avec caractéristiques.
    """
    a = data_gl.get("pslee")
    z1 = z2 = 0
    x, y, rotat = x_b, y_b, rotat_b = x_r, y_r, rotat_r = x_r_b, y_r_b, rotat_r_b = '0', '0', '0'
    xs, ys = xs_b, ys_b = xs_r, ys_r = xs_r_b, ys_r_b = '1', '1'
    main = main_r = fix_color(data_gl.get("psleec"), lg)
    sub = sub_r = fix_color(data_gl.get("psleea"), lg)
    outline = outline_r = "020202"

    if a <= 4:
        z1 = z2 = a
    elif 6 <= a <= 9:
        z1 = z2 = a - 1
    elif a == 10:
        z1 = z2 = 26
    elif 12 <= a <= 27:
        z1 = z2 = a - 3
    elif a == 29:
        z1 = z2 = 35
    elif 30 <= a <= 39 or (44 <= a and a not in [48, 53]):
        z1 = z2 = a - 5
    elif a == 41:
        z1 = 48
        z2 = 134
    elif a == 42:
        z1 = z2 = 150
        #9D5C51
    elif a == 43:
        z1 = z2 = 36  
    elif a == 48:
        z1 = z2 = 144
    elif a == 53:
        z2 = 143

    if a in [3]:
        sub = main

    try:
        return (str(z1), x, y, rotat, xs, ys, x_b, y_b, rotat_b, xs_b, ys_b, main, sub, outline, 
            str(z2), x_r, y_r, rotat_r, xs_r, ys_r, x_r_b, y_r_b, rotat_r_b, xs_r_b, ys_r_b, main_r, sub_r, outline_r)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_sleeves, e))

def fix_belt_skirt(type: str, data_gl: dict, lg: str) -> tuple:
    """
    Transcrit l'accessoire du visage GL dans GN.
    Args:
        type: type de ceinture/jupe, "top", "bottom".
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur de l'accessoire du visage GN avec caractéristiques.
    """

    a = data_gl.get("pbelt")
    x, y, rotat = '0', '0', '0'
    xs, ys = '1', '1'
    main = fix_color(data_gl.get("pbeltc"), lg)
    sub = fix_color(data_gl.get("pbelta"), lg)
    outline = "020202"

    if type == "top":
        z = 0
        shirt = data_gl.get("pshir")

        if shirt in [15, 19, 60, 62, 76]:
            main = fix_color(data_gl.get("pshirc"), lg)
            sub = fix_color(data_gl.get("pshira"), lg)

        if shirt in [15, 19, 62, 100]:
            z = 35
        elif shirt == 60:
            z = 73
        elif shirt == 76:
            z = 72
        elif shirt == 88:
            z = 71
            x, y = '-1', '7'
        elif shirt in [93, 95]:
            z = shirt - 25
            sub = "EEE9FF"
            if shirt == 93:
                x, y = '2', '-7'
            else:
                x, y = '1', '-1'
        elif shirt == 94:
            z = 69
            sub = "FFFFFF"
        elif shirt == 95:
            z = 70
        
    else:
        z = a
        pants = data_gl.get("ppant")

        if a == 58:
            sub = main

        if z == 0 and pants == 42:
            z = 93
            main = fix_color(data_gl.get("ppantc"), lg)
            sub = fix_color(data_gl.get("ppanta"), lg)


    try:
        return str(z), x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_belt_skirt, e))
    
###     Lower

def fix_pants(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit le pantalon GL dans GN.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur du pantalon GN avec caractéristiques.
    """
    a = data_gl.get("ppant")
    main = main_r = fix_color(data_gl.get("ppantc"), lg)
    sub = sub_r = fix_color(data_gl.get("ppanta"), lg)
    outline = outline_r = "020202"

    if a in [1, 2]:
        z1 = z2 = a
    elif 3 <= a <= 10 or a in [21, 23, 24, 27, 28, 29, 30, 33, 35, 40, 41, 44, 45, 51]:
        z1 = z2 = 22
    elif a in [11, 12]:
        z1 = z2 = 16
    elif a in [13, 14]:
        z1 = z2 = 17
    elif a in [15, 16]:
        z1 = z2 = a + 3
    elif a == 17:
        z1 = z2 = 68
    elif a in [18, 19, 20]:
        z1 = z2 = a - 15
    elif a in [22, 25, 43]:
        z1 = z2 = 26
    elif a == 26:
        z1 = z2 = 6
    elif a in [31, 32, 46]:
        z1 = z2 = 23
    elif a == 34:
        z1 = z2 = 7
    elif a == 36:
        z1 = z2 = 64
    elif a == 37:
        z1 = z2 = 67
    elif a == 38:
        z1 = z2 = 21
    elif a == 39:
        z1 = z2 = 25
    elif a == 42:
        z1 = z2 = 14
    elif a in [47, 48]:
        z1 = z2 = a - 35
    elif a in [49, 50]:
        z1 = z2 = a - 39
    elif a == 52:
        z1 = z2 = 9
    elif a == 54:
        z1 = z2 = 27

    if (a in [1, 33, 34, 35, 38, 40, 41, 44, 45, 48, 50, 51, 52, 54] or 21 <= a <= 30 or 
        (3 <= a <= 13 and a not in [9, 12])):
        sub = sub_r = main
    elif a == 46:
        sub = sub_r = "FFFFFF"

    try:
        return str(z1), main, sub, outline, str(z2), main_r, sub_r, outline_r
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_pants, e))
    
def fix_socks(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit le pantalon avec chaussettes GL dans GN.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur des chaussettes GN avec caractéristiques.
    """
    a = data_gl.get("ppant")
    shoes = data_gl.get("pshoe")
    main = main_r = fix_color(data_gl.get("ppantc"), lg)
    sub = sub_r = fix_color(data_gl.get("ppanta"), lg)
    outline = outline_r =  "020202"

    z1 = z2 = 0

    if a in [1, 2, 19, 20, 34, 49, 50]:
        z1 = z2 = 5
    elif a in [3, 17, 25, 32, 47, 48]:
        z1 = z2 = 3
    elif a in [4, 13, 39]:
        z1 = z2 = 2
    elif a == 5:
        z1 = z2 = 18
    elif a in [6, 41]:
        z1 = z2 = 17
    elif a == 7:
        z1 = z2 = 33
    elif a == 8:
        z1 = z2 = 32
    elif a == 9:
        z1 = z2 = 42
    elif a == 10:
        z1 = z2 = 52
    elif a in [11, 26, 27, 54]:
        z1 = z2 = 4
    elif a in [22, 30, 46]:
        z1 = z2 = 1
    elif a == 23:
        z1 = z2 = 7
        #73A2E2, sub
    elif a == 24:
        z1 = z2 = 57
    elif a in [28, 29]:
        z1 = z2 = a - 1
    elif a in [33, 53]:
        z1 = z2 = 118
    elif a == 35:
        z1 = z2 = 162
    elif a == 36:
        z1 = z2 = 161
    elif a == 37:
        z1 = z2 = 61
    elif a == 40:
        z1 = z2 = 131
    elif a == 44:
        z1 = z2 = 106
    elif a == 45:
        z1 = z2 = choice([28, 27])
    elif a == 51:
        z1 = z2 = 78

    if z1 == z2 == 0 and shoes in [18, 19]:
        z1 = z2 = 5
        main = fix_color(data_gl.get("pshoec"), lg)

    if a in [1, 2, 13, 24, 27, 30, 36, 53]:
        sub = sub_r = main
    elif a in [11, 20, 26, 34, 39, 46, 47, 48, 49, 50]:
        main = main_r = sub

    try:
        return str(z1), main, sub, outline, str(z2), main_r, sub_r, outline_r
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_socks, e))
    
def fix_shoes(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit les chaussures GL dans GN.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur des chaussures GN avec caractéristiques.
    """
    a = data_gl.get("pshoe")
    x, y, rotat = x_r, y_r, rotat_r = "0", "0", "0"
    xs, ys = xs_r, ys_r = "1", "1"
    main = main_r = fix_color(data_gl.get("pshoec"), lg)
    sub = sub_r = fix_color(data_gl.get("pshoea"), lg)
    outline = outline_r =  "020202"

    if a <= 4:
        z1 = z2 = a
    elif a in [5, 6]:
        z1 = z2 = a + 49
    elif 7 <= a:
        z1 = z2 = a - 2
    
    try:
        return (str(z1), x, y, rotat, xs, ys, main, sub, outline, 
        str(z2), x_r, y_r, rotat_r, xs_r, ys_r, main_r, sub_r, outline_r)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_shoes, e))
    
###     Other

def fix_cape(data_gl: dict, typec: str, lg: str) -> tuple:
    """
    Transcrit la cape GL dans GN.
    Args:
        data_gl: dictionnaire des données du personnage.
        typec: "1" pour la 1ère cape, "2" pour la 2nde.
        lg: langue du site web.
    Returns:
        tuple: valeur de la cape GN avec caractéristiques.
    """
    if typec == "1":
        a = data_gl.get("pcape")
    else:
        a = 0
    x, y, rotat = "0", "0", "0"
    xs, ys = "1", "1"
    main = fix_color(data_gl.get("pcapec"), lg)
    sub = fix_color(data_gl.get("pcapea"), lg)
    outline = "020202"

    z = a

    if a in [17, 28, 29, 36]:
        outline = sub

    try:
        return str(z), x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_cape, e))

def fix_tail(data_gl: dict, typet: str,  lg: str) -> tuple:
    """
    Transcrit la queue GL dans GN.
    Args:
        data_gl: dictionnaire des données du personnage.
        typet: "1" pour la 1ère queue, "2" pour la 2nde.
        lg: langue du site web.
    Returns:
        tuple: valeur de la queue GN avec caractéristiques.
    """
    if typet == "1":
        a = data_gl.get("ptail")
    else:
        a = 0

    z = a
    x, y, rotat = "0", "0", "0"
    xs, ys = "1", "1"
    main = fix_color(data_gl.get("ptailc"), lg)
    sub = fix_color(data_gl.get("ptaila"), lg)
    outline = "020202"

    try:
        return str(z), x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_tail, e))

def fix_wings(data_gl: dict, typew: str, lg: str) -> tuple:
    """
    Transcrit les ailes GL dans GN.
    Args:
        data_gl: dictionnaire des données du personnage.
        typew: "1" pour la 1ère paire d'ailes, "2" pour la 2nde.
        lg: langue du site web.
    Returns:
        tuple: valeur des ailes GN avec caractéristiques.
    """

    if typew == "1":
        a = data_gl.get("pwing")
    else:
        a = 0

    z1 = z2 = a
    main = main_r = fix_color(data_gl.get("pwinGN"), lg)
    sub = sub_r = fix_color(data_gl.get("pwinga"), lg)
    outline = outline_r = "020202"
    x, y, rotat = x_r, y_r, rotat_r = "0", "0", "0"
    xs, ys = xs_r, ys_r = "1", "1"

    try:
        return (str(z1), x, y, rotat, xs, ys, main, sub, outline, 
                str(z2), x_r, y_r, rotat_r, xs_r, ys_r, main_r, sub_r, outline_r)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_wings, e))

def fix_gloves(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit les gants GL dans GN.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur des gants GN avec caractéristiques.
    """
    a = data_gl.get("pglov")
    main = main_r = fix_color(data_gl.get("pglovc"), lg)
    sub = sub_r = fix_color(data_gl.get("pglova"), lg)
    outline = outline_r = "020202"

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
        raise Exception(erreur_fct(lg, fix_gloves, e))
    
###     Extra

def fix_shoulders(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit les manches avec accessoires d'épaule GL dans GN.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur de les accessoire d'épaules GN avec caractéristiques.
    """
    sleeves = data_gl.get("pslee")
    x, y, rotat = x_r, y_r, rotat_r = "0", "0", "0"
    xs, ys = xs_r, ys_r = "1", "1"
    main = main_r = fix_color(data_gl.get("psleec"), lg)
    sub = sub_r = fix_color(data_gl.get("psleea"), lg)
    outline = outline_r = "020202"

    if sleeves == 5:
        z1 = z2 = 4
        outline = outline_r = sub
    elif sleeves in [9, 10]:
        z1 = z2 = 2
        main = main_r = sub = sub_r = fix_color(data_gl.get("psleea"), lg)
    elif sleeves in [11, 26]:
        z1 = z2 = 2
        main = main_r = fix_color(data_gl.get("psleea"), lg)
        sub = sub_r = fix_color(data_gl.get("psleec"), lg)
    elif sleeves == 28:
        z1 = z2 = 7
    elif sleeves == 40:
        z1 = z2 = 8
    else:
        z1 = z2 = 0
    
    try:
        return (str(z1), x, y, rotat, xs, ys, main, sub, outline, 
            str(z2), x_r, y_r, rotat_r, xs_r, ys_r, main_r, sub_r, outline_r)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_shoulders, e))

def fix_wrists(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit les gants GL dans GN.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur de l'accessoire de poignets GN avec caractéristiques.
    """
    a = data_gl.get("pglov")
    z1 = z2 = 0
    x, y, rotat = x_r, y_r, rotat_r = '0', '0', '0'
    xs, ys, = xs_r, ys_r = '1', '1'
    main = main_r = fix_color(data_gl.get("pglovc"), lg)
    sub = sub_r = fix_color(data_gl.get("pglova"), lg)
    outline = outline_r = "020202"

    if a == 12:
        z1 = z2 = 52
    elif a == 14:
        z1 = z2 = 9
    elif 15 <= a <= 19:
        z1 = z2 = a - 14
    elif a == 20:
        z1 = 7
    elif a in [21, 22]:
        z1 = a + 28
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
        z2 = 6
    elif a == 33:
        z1 = z2 = 15
    elif a == 35:
        z2 = 16
    elif a == 36:
        z2 = 51

    try:
        return (str(z1), x, y, rotat, xs, ys, main, sub, outline, 
            str(z2), x_r, y_r, rotat_r, xs_r, ys_r, main_r, sub_r, outline_r)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_wrists, e))
    
def fix_knees(data_gl: dict, lg: str) -> tuple:
    """
    Transcrire les pantalons avec accessoires de genous GL dans GN.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur des accessoires de genous GN avec caractéristiques.
    """
    a = data_gl.get("ppant")
    x, y, rotat = x_r, y_r, rotat_r = "0", "0", "0"
    xs, ys = xs_r, ys_r = "1", "1"
    main = main_r = fix_color(data_gl.get("ppantc"), lg)
    sub = sub_r = fix_color(data_gl.get("ppanta"), lg)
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
        return (str(z1), x, y, rotat, xs, ys, main, sub, outline, 
            str(z2), x_r, y_r, rotat_r, xs_r, ys_r, main_r, sub_r, outline_r)
    except Exception as e:
        raise Exception(fix_knees)
    