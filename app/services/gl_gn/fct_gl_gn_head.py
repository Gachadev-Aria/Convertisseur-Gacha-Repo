### ----------------------------------------------------------------------- ###
                    ### Importations de fonctions ###
### ----------------------------------------------------------------------- ###

from app.services import erreur_fct
from app.services.gl_gn.fct_fix import fix_color, fix_sub_hair, fix_outline
from app.services.gl_gn.fct_fix import fix_skin_color
from app.services.gc_gn.fct_fix import fix_xs_ys

### ----------------------------------------------------------------------- ###
                ### Fonctions de convertion pour la tête ###
### ----------------------------------------------------------------------- ###

###     Hair

def fix_front_hair(formulaire: dict, data_gl: dict, lg: str) -> tuple:
    """
    Transcrit les cheveux de devant GL dansGN.
    Args:
        formulaire: réponses au formulaire du site web.
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur des cheveux de devant GN avec caractéristiques.
    """
    a = data_gl.get("pfron")

    x, y, rotat1, rotat2 = "0", "0", "0", "1"
    xs, ys = "1", "1"
    main = fix_color(data_gl.get("haircolor"), lg)
    sub = fix_sub_hair(formulaire, data_gl, lg)
    outline = fix_outline(data_gl.get("haircolor"), lg)

    if a < 157:
        z = a
    else:
        z = a - 45

    if a == 296:
        y = "-7"
    
    try:
        return str(z), x, y, rotat1, rotat2, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_front_hair, e))
    
def fix_rear_hair(formulaire: dict, data_gl: dict, lg: str) -> tuple:
    """
    Transcrit les cheveux de vue de derrière GL dans GN.
    Args:
        formulaire: réponses au formulaire du site web.
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur des cheveux de vue derrière GN avec caractéristiques.
    """
    a = data_gl.get("prear")
    x, y, rotat = '0', '0', '0'
    xs, ys = '1', '1'

    main = fix_color(data_gl.get("haircolor"), lg)
    sub = fix_sub_hair(formulaire, data_gl, lg)
    outline = fix_outline(data_gl.get("haircolor"), lg)

    if a < 128 and a not in [91, 95]:
        z = a
    elif a in [91, 95]:
        z = 0
    elif 127 < a < 208 or 208 < a < 236:
        z = a - 73
    elif 235 < a:
        z = a + 59
    else:
        z = 132
    
    try:
        return str(z), x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_rear_hair, e))
    
def fix_back_hair(formulaire: dict, typeb: str, data_gl: dict, lg: str) -> tuple:
    """
    Transcrit les cheveux de derrière GL dans GN.
    Args:
        formulaire: réponses au formulaire du site web.
        data_gl: dictionnaire des données du personnage.
        typeb: '1' pour les 1ers cheveux de derrière, '2' pour les 2nds.
        lg: langue du site web.
    Returns:
        tuple: valeur des cheveux de derrière GN avec caractéristiques.
    """
    if typeb == "1":
        a = data_gl.get("pback")
        if int(a) == 59:
            a = '0'

        x, y, rotat = "0", "0", "1"
        xs, ys = "1", "1"
        main = fix_color(data_gl.get("haircolor"), lg)
        sub = fix_sub_hair(formulaire, data_gl, lg)
        outline = fix_outline(data_gl.get("haircolor"), lg)

    else:
        a = '0'
        x, y, rotat = '0', '0', '0'
        xs, ys = '1', '1'
        main = sub = 'FFFFFF'
        outline = '020202'

    try:
        return a, x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_back_hair, e))
    
def fix_ponytail(formulaire: dict, cote: str, data_gl: dict, lg: str) -> tuple:
    """
    Transcrit les queues de cheval GL dans GN.
    Args:
        formulaire: réponses au formulaire du site web.
        cote: côté de la queue de cheval ("l", "r")
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur des queues de cheval GN avec caractéristiques.
    """
    a = data_gl.get("ppony")
    x, y , rotat = "0", "0", "0"
    xs, ys = "1", "1"
    main = fix_color(data_gl.get("haircolor"), lg)
    sub = fix_sub_hair(formulaire, data_gl, lg)
    outline = fix_outline(data_gl.get("haircolor"), lg)

    if cote == "l" and int(a) != 62:
        pass
    elif cote == "r" and int(a) != 62:
        if (int(a) in 
            [5, 8, 12, 13, 15, 16, 17, 20, 21, 27, 32, 34, 35, 36, 
                37, 38, 41, 42, 43, 44, 45, 56, 58, 59, 60, 61, 66]):
            pass
        elif int(a) in [67, 68]:
            a = str(a + 41)
    else:
        a = '0'

    try:
        return a, x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_ponytail, e))
    
def fix_ahoge(formulaire: dict, typeb: str, data_gl: dict, lg: str) -> tuple:
    """
    Transcrit la mèche rebelle GL dans GN.
    Args:
        formulaire: réponses au formulaire du site web.
        data_gl: dictionnaire des données du personnage.
        typeb: '1' pour la 1ère mèche rebelle, '2' pour la 2nde.
        lg: langue du site web.
    Returns:
        tuple: valeur de la mèche rebelle GN avec caractéristiques.
    """
    if typeb == "1":
        a = int(data_gl.get("pahog"))

        x, y, rotat = "0", "0", "0"
        xs = fix_xs_ys("6", lg)
        ys = fix_xs_ys("6", lg)
        main = fix_color(data_gl.get("haircolor"), lg)
        sub = fix_sub_hair(formulaire, data_gl, lg)
        outline = fix_outline(data_gl.get("haircolor"), lg)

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
    else:
        a = '0'
        x, y, rotat = '0', '0', '0'
        xs, ys = '1', '1'
        main = sub = 'FFFFFF'
        outline = '020202'

    try:
        return str(a), x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_ahoge, e))

def fix_acc_color(data_gl: dict, lg: str) -> str:
    """
    Transcrit la couleur de l'accessoire des cheveux GL dans GN.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        couleur de l'accessoire des cheveux GN.
    """
    acc_color = fix_color(data_gl.get("acccolor"), lg)

    try:
        return acc_color
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_acc_color, e))

###     Eyes

def fix_eyes(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit les yeux GL dans GN.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur des yeux GN avec caractéristiques.
    """
    a = data_gl.get("peyes")
    x, y, rotat = x_r, y_r, rotat_r ="0", "0", "0"
    xs = xs_r = fix_xs_ys("20", lg)
    ys = ys_r = fix_xs_ys("20", lg)
    x_eb, y_eb, rotat_eb = x_r_eb, y_r_eb, rotat_r_eb = '0', '0', '0'
    xs_eb, ys_eb = xs_r_eb, ys_r_eb = '1', '1'
    main = fix_color(data_gl.get("peye1c"), lg)
    main_r = fix_color(data_gl.get("peye2c"), lg)
    sub = sub_r = "020202"
    outline = fix_outline(data_gl.get("peye1c"), lg)
    outline_r = fix_outline(data_gl.get("peye2c"), lg)
    scelera = r_scelera = 'FFFFFF'

    if a == 5:
        ys = ys_r = "5"
    elif a in [6, 8]:
        xs = xs_r = "19"
    elif a == 7:
        xs = xs_r = "18"
    elif a == 9:
        xs = "19"
    elif a in [10, 11]:
        x, xs_r = "2", "1"
    elif a == 12:
        xs, x_r = "19", "2"
    elif a == 13:
        x, xs, ys = "3", "19", "19"
        x_r, ys_r = "3", "19"
    elif a == 14:
        x, x_r = "2", "3"
    elif a == 15:
        ys = ys_r = "19"
    elif a in [16, 17]:
        x = x_r = "2"
    elif a == 20:
        x, xs, ys = "2", "19", "19"
        x_r, xs_r, ys_r = "2", "19", "19"
    elif a == 21:
        x, xs, ys = "1", "19", "19"
        x_r, xs_r, ys_r = "1", "19", "19"
    elif a == 22:
        x, xs, ys == "1", "19", "19"
        x_r, xs_r = "1", "19"
    elif a == 23:
        x, xs, ys = "2", "19", "19"
        x_r, xs_r = "-1", "1"
    elif a == 24:
        x, xs, ys = "2", "19", "19"
        x_r = "2"
    elif a == 25:
        x, y, xs = "2", "1", "19"
        x_r, y_r, xs_r = "2", "1", "1"
    elif a == 26:
        x, y, xs, ys = "2", "1", "19", "19"
        x_r, y_r, xs_r, ys_r = "1", "1", "19", "19"
    elif a == 27:
        x, y, xs = "1", "-1", "19"
        x_r, y_r = "1", "-1"
    elif a in [28, 29]:
        x, xs = "2", "19"
        xs_r = "19"
    elif a == 30:
        x, y, xs = "4", "-1", "19"
        x_r, y_r, xs_r = "2", "-1", "1"
    elif a == 31:
        x, y, xs = "1", "-1", "19"
        x_r, y_r, xs_r, ys_r = "2", "-1", "1", "1"
    elif a == 32:
        x, xs, ys = "3", "19", "19"
        x_r = "1"
    elif a == 33:
        y, xs, ys = "-2", "19", "19"
        x_r, y_r = "1", "-2"
    elif a == 34:
        y, xs = "-1", "18"
        x_r, y_r, ys_r = "1", "-1", "19"
    elif a == 35:
        y, xs = "-1", "18"
        y_r, xs_r = "-1", "1"
    elif a == 36:
        xs_r = "19"
    elif a == 37:
        y, xs, ys = "1", "19", "19"
        xs_r, ys_r = "19", "19"
    elif a == 38:
        x_r, y_r = "1", "1"
        x, y, xs, ys = "3", "1", "19", "19"
    elif a == 39:
        x, y = "1", "2"
        y_r, ys = "2", "2"
    elif a == 40:
        x, y = "1", "2"
        x_r, y_r = "1", "2"
    elif a == 41:
        x, xs, ys = "1", "19", "20"
        xs_r, ys_r = "1", "1"
    elif a == 42:
        x, xs, ys = "1", "1", "1"
        xs_r, ys_r = "1", "1"
    elif a == 43:
        x, xs = "1", "19"
        x_r, xs_r = "1", "19"
    elif a == 44:
        y, xs, ys = "1", "18", "18"
        x_r, y_r, xs_r, ys_r = "1", "1", "18", "18"
    elif a == 45:
        x, y, xs = "3", "-1", "19"
        x_r, y_r, xs_r, ys_r = "2", "-1", "19", "1"
    elif a == 46:
        x, y, xs, ys = "2", "2", "19", "19"
        x_r, y_r, xs_r, ys_r = "1", "1", "19", "19"
    elif a == 47:
        x, y, xs = "1", "1", "19"
        x_r, y_r, ys_r = "1", "1", "1"
    elif a == 48:
        ys, xs = "1", "1"
        x_r, y_r, ys_r = "1", "1", "1"
    elif a == 49:
        x, y, xs = "2", "-2", "19"
        x_r, y_r, xs_r, ys_r = "2", "-3", "1", "2"
    elif a == 50:
        x = "-2"
    elif a == 51:
        x, y, xs = "1", "-1", "19"
        x_r, y_r, ys_r = "1", "-1", "1"
    elif a == 52:
        xs, ys = "18", "19"
        xs_r, ys_r = "18", "19"
    elif a == 53:
        x, y, xs, ys = "-2", "1", "18", "19"
        x_r, y_r, xs_r, ys_r = "2", "1", "18", "19"
    elif a == 54:
        x, y, xs, ys = "3", "3", "19", "19"
        y_r, xs_r, ys_r = "3", "19", "19"
    elif a == 55:
        x, y, xs = "-1", "1", "19"
        y_r = "1"
    elif a == 56:
        x, xs, ys = "1", "19", "19"
        x_r, xs_r = "1", "19"
    elif a == 57:
        x, y, xs, ys = "3", "1", "18", "19"
        x_r = "2"
    elif a == 58:
        x, y = "3", "1"
        x_r, y_r, ys_r = "2", "1", "1"
    elif a == 59:
        x, y, xs, ys = "1", "2", "19", "19"
        x_r, y_r, xs_r, ys_r = "2", "2", "19", "19"
    elif a == 61:
        x, xs = "3", "19"
        ys_r = "1"
        sub = sub_r = "2E263F"
    elif a == 62:
        y, xs = "-2", "19"
        x_r, y_r, xs_r = "1", "-2", "19"
    elif a == 63:
        y, xs, ys = "-1", "19", "19"
        x_r = "-1"
    elif a == 64:
        x, y, xs = "-1", "1", "19",
        x_r, xs_r, ys_r = "2", "19", "1"
    elif a == 65:
        x = "-2"
        x_r, ys_r = "1", "1"
    elif a == 66:
        xs, ys = "19", "19"
        x_r, y_r = "1", "-1"
    elif a == 67:
        x, xs, ys = "-1", "19", "19"
        x_r = "1"
    elif a == 68:
        y, xs, ys = "1", "19", "19"
        y_r = "1"
    elif a == 69:
        y, xs = "1", "19"
        x_r, y_r, xs_r, ys_r = "-1", "1", "1", "1"
        sub = sub_r = "AA7860"
    elif a in [70, 71]:
        x, y, xs, ys = "-1", "-1", "19", "19"
        x_r, xs_r, ys_r = "-1", "19", "1"
        if a == 70:
            sub = sub_r = "A6434C"
        else:
            sub = sub_r = "924ABE"
    elif a == 72:
        x, xs = "1", "19"
        x_r, ys_r = "1", "1"
    elif a == 73:
        x = "1"
        x_r, xs_r, ys_r = "1", "1", "1"    
    elif a == 74:
        x, y, xs = "1", "-1", "19"
        x_r, y_r, xs_r = "1", "-1", "19"
    elif a == 75:
        x, xs = "2", "19"
        y_r, ys_r = "1", "1"
    elif a == 76:
        x, xs = "1", "19"
        ys_r = "1"
    elif a == 77:
        x, xs = "1", "19"
        x_r, y_r = "2", "1"
    elif a == 78:
        y, xs = "-1", "19"
        x_r = "1"
    elif a == 79:
        y, xs = "1", "19"
        x_r = "1"
        outline = outline_r = "24253A"
    elif a == 80:
        x, y = "1", "-1"
        ys_r = "1"
        sub = sub_r = "2E263F"
    elif a == 81:
        x, y, xs, ys = "2", "-1", "18", "19"
        x_r, y_r = "2", "-1"
    elif a == 82:
        x, y, xs = "1", "-1", "19"
        x_r, y_r, xs_r = "1", "-1", "19"
    elif a == 83:
        x, xs= "1", "19"
        x_r, xs_r, ys_r = "-1", "1", "1"
    elif a == 84:
        y = "1"
        y_r = "1"
    elif a == 85:
        x, y, xs = "1", "-1", "19"
        y_r, xs_r, ys_r = "-1", "19", "1"
    elif a == 86:
        y, xs, ys = "1", "19", "19"
        y_r = "1"
    elif a == 87:
        y, xs = "2", "19"
        x_r, y_r = "-1", "2"
    elif a == 88:
        y, xs = "1", "19"
        x_r = "1"
    elif a == 89:
        x, y, xs = "1", "-1", "19"
        x_r, y_r, xs_r, ys_r = "-1", "-1", "1", "2"
    elif a == 90:
        x, ys = "2", "1"
        x_r, xs_r, ys_r = "1", "1", "2"
    elif a in [91, 92]:
        x, y, ys = "1", "1", "1"
        x_r, y_r, ys_r = "2", "1", "1"
   
    if 0 <= a and a != 29:
        z1 = z2 = a
    else:
        z1, z2 = 28, 29

    if a == 23:
        scelera = r_scelera = 'D4D4D4'
        outline = fix_skin_color(data_gl.get("pskinc"), lg)
    elif a == 24:
        scelera = r_scelera = 'D4D4D4'
    elif a in [27, 28, 30]:
        scelera = r_scelera = '191919'
    elif a == 29:
        scelera = '191919'
    elif a == 67:
        scelera = r_scelera = 'ECECEC'

    try:
        return (z1, x, y, rotat, xs, ys, main, sub, outline, x_eb, y_eb, xs_eb, ys_eb, rotat_eb, 
                z2, x_r, y_r, rotat_r, xs_r, ys_r, main_r, sub_r, outline_r, x_r_eb, y_r_eb, xs_r_eb, ys_r_eb, rotat_r_eb,
                scelera, r_scelera)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_eyes, e))
    
def fix_eyebrows(data_gl: dict, lg: str) -> tuple:
    """
    Transcrire les sourcils GL dans GN.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur des sourcils GN avec caractéristiques.
    """
    z1 = z2 = 0
    a = int(data_gl.get("pbrow"))
    x, y, rotat = x_r, y_r, rotat_r ="0", "0", "0"
    xs = xs_r = fix_xs_ys("1", lg)
    ys = ys_r = fix_xs_ys("1", lg)
    main = main_r = fix_color(data_gl.get("haircolor"), lg)    
    outline = outline_r = "020202"

    if a in [1, 2, 3, 7, 8, 16, 17, 18, 22, 23, 31, 32, 33, 37, 38, 46, 47]:
        z1 = z2 = 1
    elif a in [4, 6, 19, 21, 34, 36]:
        z1 = z2 = 2
    elif a in [5, 10, 20, 35, 40]:
        z1 = z2 = 3
    elif a in [9, 24, 39]:
        z1 = z2 = 4
    elif a in [11, 26, 41]:
        z1 = z2 = 6
    elif a in [12, 27, 42]: 
        z1 = z2 = 7
    elif a in [13, 28, 43]:
        z1 = z2 = 8
    elif a in [14, 29, 44]:
        z1 = z2 = 9
    elif a in [15, 30, 45]:
        z1 = z2 = 9
    elif a == 48:
        z1 = z2 = 29
    elif a == 49:
        z1 = z2 = 25
    elif a == 50:
        z1 = z2 = 26
    elif a in [51, 53, 54]:
        z1 = z2 = 27
    elif a == 52:
        z1 = z2 = 36
    elif a == 55:
        z1 = z2 = 30
    elif a in [56, 57]:
        z1 = z2 = 31
    elif a == 58:
        z1 = z2 = 32
    elif a == 59:
        z1 = z2 = 33
    elif a == 60:
        z1 = z2 = 34
    elif a == 61:
        z1 = z2 = 35
    
    if 16 <= a <= 30:
        z2 = 0
    elif 31 <= a <= 45:
        z1 = 0

    if a in[2, 17, 32]:
        y = y_r = "-4"
        rotat, rotat_r = "-12", "12"
    elif a in [3, 18, 33]:
        y = y_r = "3"
    elif a in [4, 19, 34]:
        y, y_r = "6", "8"
        xs = xs_r = "4"
        rotat, rotat_r = "24", "-24"
    elif a in [5, 20, 35]:
        y = y_r = "5"
    elif a in [6, 21, 36]:
        y = y_r = "3"
    elif a in [7, 22, 37]:
        x, xs, ys, rotat = "1", "3", "3", "-3"
        x_r, xs_r, ys_r, rotat_r = "1", "3", "3", "3"
    elif a in [8, 23, 38]:
        x, y, xs, rotat = "-1", "1", "5", "12"
        x_r, y_r, xs_r, rotat_r = "1", "1", "5", "-12"
    elif a in [9, 24, 39]:
        x, xs, rotat = "1", "3", "3"
        x_r, xs_r, rotat_r = "1", "3", "-3"
    elif a in [10, 25, 40]:
        xs, ys = xs_r, ys_r = "13", "12"
    elif a in [12, 27, 42]:
        y = y_r = "2"
    elif a in [13, 28, 43]:
        x, y, ys = "1", "1", "17"
        y_r, ys_r = "1", "17"
    elif a in [14, 29, 44]:
        x, y, ys = "-2", "2", "18"
        x_r, y_r, ys_r = "2", "2", "18"
    elif a in [15, 30, 45]:
        y, ys, rotat = "7", "18", "3"
        y_r, ys_r, rotat_r = "7", "18", "-3"
    elif a == 46:
        x, y, xs, rotat = "2", "4", "19", "12"
        x_r, y_r, xs_r, rotat_r = "1", "-3", "3", "-15"
    elif a == 47:
        x, y, rotat = "-1", "-3", "9"
        y_r, xs_r, rotat_r = "3", "3", "-18"
    elif a == 48:
        y = "-3"
        x_r, y_r = "3", "-3"
    elif a == 49:
        x, y, xs, rotat = "6", "14", "2", "3"
        x_r, y_r, rotat_r = "-2", "15", "6"
    elif a == 50:
        y, rotat = "-4", "-15"
        x_r, y_r, xs_r, rotat_r = "2", "-4", "5", "18"
    elif a == 51:
        y, rotat = "1", "-9"
        x_r, y_r, xs_r, rotat_r = "2", "1", "5", "9"
    elif a == 52:
        y, xs = "-1", "2"
        x_r, xs_r, rotat_r = "2", "3", "3"
    elif a == 53:
        x, y, xs = "1", "7", "15"
        x_r, y_r, xs_r, rotat_r = "1", "7", "5", "-18"
    elif a == 54:
        y, xs = "-5", "15"
        x_r, y_r, xs_r, rotat_r = "1", "-5", "5", "-18"
    elif a == 55:
        x, y = "5", "2"
        x_r, y_r, rotat_r = "-1", "2", "3"
    elif a == 56:
        x, y = "6", "6"
        x_r, y_r, xs_r = "-1", "6", "6"
    elif a == 57:
        x, y = "6", "-5"
        x_r, y_r, xs_r = "-1", "-5", "6"
    elif a == 58:
        x, y = "1", "3"
        x_r, y_r, xs_r, ys_r, rotat_r = "1", "3", "3", "19", "3"
    elif a == 59:
        x, y = "1", "9"
        x_r, y_r, xs_r, rotat_r = "1", "10", "3", "3"
    elif a == 60:
        x, y, ys = "11", "5", "2"
        x_r, y_r, xs_r, ys_r, rotat_r = "-7", "5", "5", "2", "3"
    elif a == 60:
        x, y, ys = "11", "5", "2"
        x_r, y_r, ys_r, rotat_r = "-7", "11", "19", "3"

    try:
        return (str(z1), x, y, rotat, xs, ys, main, outline, str(z2), x_r, 
                y_r, rotat_r, xs_r, ys_r, main_r, outline_r)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_eyebrows, e))
    
def fix_pupils(data_gl: dict, lg: str) -> tuple:
    """
    Transcrire les pupilles GL dans GN.
    Args:
        formulaire: réponses au formulaire du site web.
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur des pupilles GN avec caractéristiques.
    """
    a = data_gl.get("ppupi")
    x, y, rotat = x_r, y_r, rotat_r ="0", "0", "0"
    xs, ys = xs_r, ys_r = "1", "1"
    main = fix_color(data_gl.get("ppup1c"), lg)
    main_r = fix_color(data_gl.get("ppup2c"), lg)
    outline = fix_outline(data_gl.get("ppup1c"), lg)
    outline_r = fix_outline(data_gl.get("ppup2c"), lg)
    
    if a in [1, 2, 3, 4, 21, 22, 23, 24]:
        z1 = z2 = 1
    elif a in [5, 6, 25, 26]:
        z1 = z2 = 2
    elif a in [7, 8, 27, 28]:
        z1 = z2 = 3
    elif a in [9, 10, 29, 30]:
        z1 = z2 = 4
    elif a in [11, 12, 31, 32]:
        z1 = z2 = 5
    elif a in [13, 14, 33, 34]:
        z1 = z2 = 6
    elif a in [15, 16, 35, 36]:
        z1 = z2 = 7
    elif a in [17, 18, 37, 38]:
        z1 = z2 = 8
    elif a in [19, 20, 39, 20]:
        z1 = z2 = 9
    elif 41 <= a:
        z1 = z2 = a

    if a in [2, 22]:
        xs, ys = "8", "8"
    elif a in [3, 23]:
        xs, ys = "12", "11"
    elif a in [4, 24]:
        xs, ys = "12", "12"
    elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
        xs, ys = "19", "19"
    elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 50]:
        xs, ys = "9", "9"
    
    if 21 <= a <= 40:
        outline = fix_outline(data_gl.get("peye1c"), lg)
        outline_r = fix_outline(data_gl.get("peye2c"), lg)
        
    if int(data_gl.get("peyes")) == 60:
        xs, ys = "18", "18"
        x_r, xs_r, ys_r = "-2", "18", "18"

    try:
        return (str(z1), x, y, rotat, xs, ys, main, outline, str(z2), x_r, y_r, 
                rotat_r, xs_r, ys_r, main_r, outline_r)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_pupils, e))
    
###     Face

def fix_nose(data_gl: dict,  lg: str) -> tuple:
    """
    Transcrit le nez provenant des accessoires du visage GL dans GN.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur du nez GN avec caractéristiques.
    """
    x, y, rotat = "0", "0", "0"
    xs, ys = "1", "1"
    main = fix_skin_color(data_gl.get("pskinc"), lg)
    outline = "020202"
    accessory = data_gl.get("pacce")

    z = 0

    if accessory in [56, 57, 58, 68]:
        z = 6
        main = "020202"
    elif accessory == 56:
        x, y, xs, ys = "-2", "-2", "14", "16"
    elif accessory == 57:
        x, y, xs, ys = "-2", "-2", "14", "16"
    elif accessory == 58:
        x, y, xs, ys = "-2", "1", "14", "16"
    elif accessory == 65:
        z = 13
        x, y, xs, ys = "-2", "1", "12", "12"
    elif accessory == 66:
        z = 12
        x, y, xs, ys, rotat = "-4", "2", "3", "2", "6"
    elif accessory == 67:
        z = 4
        x, y, ys, rotat = "-1", "-3", "4", "318"
    elif accessory == 68:
        x, y, xs, ys = "-2", "3", "19", "4"
    elif accessory == 69:
        z = 8
        x, y, xs, ys = "-3", "2", "12", "19"
        main = "020202"

    xs, ys = fix_xs_ys(xs, lg), fix_xs_ys(ys, lg)

    try:
        return str(z), x, y, rotat, xs, ys, main, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_nose, e))

def fix_highlight(data_gl: dict, lg: str) -> str:
    """
    Transcrit les mèches de cheveux de la frange GL dans GN.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        valeur du type de mèches de cheveux GN.
    """
    tips = data_gl.get("haircoloralt")

    if tips != 121:
        front_hair = data_gl.get("pfron")
        high_color = fix_color(tips, lg)

        if 1 <= front_hair <= 262 or 264 <= front_hair:
            highlight = 4
        else:
            highlight = 0
    else:
        high_color = "FFFFFF"
        highlight = 0

    try:
        return str(highlight), high_color
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_highlight, e))

def fix_chin(formulaire: dict, lg: str) -> str:
    """
    Transcrit le menton GL dans GN.
    Args:
        formulaire: réponses au formulaire du site web.
        lg: langue du site web.
    Returns:
        valeur du menton GN.
    """
    a = formulaire.get("chin")
    
    dict_chin = {1: 1, 2: 4, 3: 5, 4: 7, 5: 8}

    try:
        return str(dict_chin.get(a, 1))
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_chin, e))

def fix_mouth(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit la bouche GL dans GN.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur de la bouche GN avec caractéristiques.
    """
    a = data_gl.get("pmout")
    x, y, rotat = "1", "0", "0"
    xs, ys = "4", "4"
    main = "FF8383"
    sub = "FFFFFF"
    outline = "020202"
    
    if a <= 63 or 65 <= a <= 75:
        z = a
    elif a in [64, 76, 77, 84, 100, 147, 148, 149, 150, 160, 164, 171, 202]:
        z = 0
    elif 180 <= a <= 199:
        z = a + 41
    elif a in [200, 201]:
        z = a + 6
    else:
        z = a - 1

    if a == 44:
        sub = "D4D4D4"
    elif a == 57:
        y, xs, ys = "-1", "17", "16"
    elif a == 71:
        y, xs, ys = "-1", "19", "18"
    elif a in [72, 74]:
        sub = "FFEB58"
    elif a == 73:
        main = "DBB0B0"
    elif a == 75:
        main = "FF8383"
        sub = "3A1F17"
    elif a in [78, 114]:
        main = "3A1E1E"
    elif a in [80, 101]:
        main = "191919"
    elif a in [82, 88, 94, 117]:
        main = "020202"
    elif a == 83:
        xs, ys = "20", "19"
    elif a == 85:
        sub = "AF9988"
    elif a == 95:
        sub = "ECECEC"
    elif a == 102:
        main = "D00447"
    elif a == 103:
        main = "D00447"
        outline = "2A000D"
    elif a == 104:
        main = "A30336"
        outline = "540000"
    elif a == 105:
        main = "FFFFFF"
        sub = "FFF087"
    elif a == 106:
        main = "FFF087"
    elif a == 107:
        main = "9F7554"
        sub = "27170F"
    elif a == 108:
        main = "EDBDFF"
    elif a == 109:
        main = "27170F"
        sub = "796D68"
    elif a == 110:
        main = "664430"
        sub = "FFFAB6"
    elif a == 112:
        main = "D00447"
        sub = "DEA275"
    elif a == 113:
        main = "FF93EC"
    elif a == 115:
        main = "582E2E"
    elif a == 117:
        x, xs, ys = "0", "19", "20"
    elif a == 139:
        xs, ys = "17", "17"
    elif a == 152:
        xs = "11"
    elif a == 153:
        xs, ys = "19", "19"
    elif a == 154:
        y, xs, ys = "-1", "20", "15"
    elif a == 173:
        y, xs, ys = "-1", "20", "17"
    elif a == 174:
        sub = "FFBBDC"
    elif a == 177:
        xs, ys = "20", "18"
    elif a == 178:
        xs, ys = "20", "20"
    elif a == 201:
        x, xs = "0", "16"

    xs, ys = fix_xs_ys(xs, lg), fix_xs_ys(ys, lg)
    
    try:
        return str(z), x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_mouth, e))
    
def fix_blush(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit l'accessoire du visage qui est un blush GL dans GN.
    Args:
        data_gl: dictionnaire des éléments du personnage.
        lg: langue du site web.
    Returns:
        tuple: valeur du blush GN et ses caractéristiques.
    """

    a = data_gl.get("pblus")
    x, y, rotat = '0', '0', '0'
    xs, ys = "1", '1'
    
    if a == 5:
        main = "FFFFFF"
    else:
        main = "FF8383"

    dico_blush = { 
        0: 0, 1: 1, 2: 1, 3: 1, 4: 3, 5: 5, 6: 6, 7: 7, 8: 8, 9: 9, 10: 9
    }

    blush = dico_blush.get(a)

    try:
        return str(blush), x, y, rotat, xs, ys, main
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_blush, e))

def fix_face_shadow(data_gl: dict, lg: str) -> str:
    """
    Transcrit les lunettes qui sont une ombre du visage GL dans GN.
    Args:
        data_gl: dictionnaire des éléments du personnage.
        lg: langue du site web.
    Returns:
        valeur de l'ombre du visage GN.
    """

    a = data_gl.get("pacce")
    x, y, rotat = '0', '0', '0'
    xs, ys = '1', '1'
    main_shadow = data_gl.get("")
    dico_face_shadow = {27: 6, 28: 7, 29: 8, 30: 9}
    face_shadow = dico_face_shadow.get(a, 0)

    try:
        return str(face_shadow), x, y, rotat, xs, ys, main_shadow
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_face_shadow, e))

def fix_ears(lg: str) -> tuple:
    """
    Définit les caractéristiques de l'oreille dans GN.
    Args:
        lg: langue du siteweb.
    Returns:
        tuple: valeur de l'oreille GN avec caractéristiques.
    """
    z = '0'
    x, y, rotat = '0', '0', '0'
    xs, ys = '1', '1'
    main = sub = 'FFFFFF'
    outline = '020202'

    try:
        return z, x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_ears, e))
    
###     Presets

def fix_preset(formulaire: dict, lg: str) -> str:
    """
    Transcrit les yeux prédéfinis GL dans GN.
    Args:
        formulaire: réponses au formulaire du site web.
        lg: langue du site web.
    Returns:
        valeur des yeux prédéfinis GN.
    """

    a = formulaire.get("preset")

    dico_preset = {
        1: 7, 2: 4, 3: 8, 4: 9, 5: 29, 6: 6, 7: 3, 8: 8, 9: 9, 10: 29
    }

    preset = dico_preset.get(a, 1)

    try:
        return str(preset)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_preset, e))  
