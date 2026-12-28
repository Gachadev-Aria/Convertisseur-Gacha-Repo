### ----------------------------------------------------------------------- ###
                            ### Importations ###
### ----------------------------------------------------------------------- ###

    # Importations de fonctions
from app.services.gl_gl2.fct_fix import fix_trim1_jacket61, fix_colors
from app.services import erreur_fct

    # Importation d'un module externe
from random import choice

### ----------------------------------------------------------------------- ###
                ### Fonctions de convertion pour le haut ###
### ----------------------------------------------------------------------- ###

def fix_shirt_1(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit le haut GL dans "GC".
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur du haut "GC" avec caractéristiques.
    """

    a = data_gl.get("pshir")
    main, sub, _ = fix_colors(data_gl.get("pshirc"), lg, data_gl.get("pshira"))
    outline = "020202"

    if a in [68, 69, 74, 88, 97, 99]:
        z = 1
    elif a <= 14:
        z = a
    elif 15 <= a <= 18 or a in [34, 35, 36]:
        z = 12
    elif 19 <= a <= 22 or a == 84:
        z = 9
    elif 23 <= a <= 25 or a in [30, 31]:
        z = 6
    elif a in [26, 27, 28]:
        z = 27
    elif a in [29, 43]:
        z = 1
    elif a == 32:
        z = 15
    elif a == 33:
        z = 4
    elif 37 <= a <= 42:
        z = a - 21
    elif 44 <= a <= 47 or a in [49, 50]:
        z = a - 22
    elif a == 48:
        z = 2
    elif a == 51:
        z = 28
    elif a in [53, 93, 96]:
        z = 7
    elif a in [55, 56, 58]:
        z = 31
    elif a == 57:
        z = 32
    elif 59 <= a <= 67:
        z = a - 26
    elif 70 <= a <= 73:
        z = a - 27
    elif a in [75, 76]:
        z = a - 29
    elif a in [77, 78]:
        z = 54
    elif 79 <= a <= 83:
        z = a - 31
    elif 85 <= a <= 92 and a != 88:
        z = a - 32
    elif a == 94:
        z = 49
    elif a == 95:
        z = 61
    elif a == 98:
        z = 100
        sub = "FFF087"
    elif a == 100:
        z = 63
    elif a == 77:
        z = 3
    elif a == 84:
        z = 40
    elif a in [93, 94]:
        z = a - 52
    elif a == 98:
        z = 2
       
    if 15 <= a <= 25 or a in [29, 30, 31, 33, 53, 93, 98]:
        _, main, _ = fix_colors(data_gl.get("pshirc"), lg, data_gl.get("pshira"))
    elif a in [26, 76, 98]:
        sub, _, _ = fix_colors(data_gl.get("pshirc"), lg, data_gl.get("pshira"))

    try:
        return str(z), main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_shirt_1, e))

def fix_shirt_2(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit la valeur du haut "GC" dans GL2.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: liste des caractéristiques du haut en GL2.
    """
    (a, main, sub, outline) = fix_shirt_1(data_gl, lg)

    a = int(a)
    x2, y2, rotation2 = '0', '0', '0'
    xs2, ys2 = '20', '20'
    xskew2, yskew2 = '0', '0'
    base1, trim1, line1 = base2, trim2, line2 = main, sub, outline
    opacity1 = opacity2 = '1'
    shade1 = shade2 = '020202'

    if 1 <= a <= 5:
        z1, z2 = choice([a, a + 5]), 1
    elif 6 <= a <= 10:
        z1, z2 = a, 0
    elif a == 11:
        z1, z2 = a, 2
    elif a in [12, 13, 14, 15]:
        z1, z2 = a, 0
    elif a == 16:
        z1, z2 = a, 3
    elif a == 17:
        z1, z2 = a, 4
    elif a == 18:
        z1, z2 = a - 1, 5
    elif a in [19, 21, 22, 23, 25, 26, 28, 29, 30, 59] or 33 <= a <= 47 or 50 <= a <= 57:
        z1, z2 = a - 1, 0
    elif a == 20:
        z1, z2 = a - 1, 6
    elif a == 24:
        z1, z2 = a - 1, 7
    elif a == 27:
        z1, z2 = a - 1, 8
    elif a == 31:
        z1, z2 = a - 1, 9
    elif a == 32:
        z1, z2 = a - 1, 10
    elif a == 48:
        z1, z2 = a - 1, 11
    elif a == 49:
        z1, z2 = a - 1, 12
    elif a == 58:
        z1, z2 = a - 1, 13
    elif a == 60:
        z1, z2 = a - 1, 14
    elif a in [61, 62]:
        z1, z2 = a - 1, 0
    elif a == 64:
        z1, z2 = a - 2, 0
    elif a == 65:
        z1, z2 = a - 2, 15
    elif 66 <= a <= 98:
        z1, z2 = a - 2, 0

    if a in [1, 2, 55, 61]:
        trim1 = main
    elif a in [36, 42]:
        base1, trim1 = sub, main
    elif a == 48:
        trim2 = main
    elif a == 55:
        base1 = '425778'
        trim1 = main

    try:
        return (str(z1), str(z2), x2, y2, rotation2, xs2, ys2, xskew2, yskew2, base1, base2, trim1, 
            trim2, shade1, shade2, line1, line2, opacity1, opacity2
        )
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_shirt_2, e))

def fix_jacket_1(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit le haut GL dans GC en veste.
    Args:
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de la veste GC avec caractéristiques.
    """
    a = data_gl.get("pshir")
    main, sub, _ = fix_colors(data_gl.get("pshirc"), lg, data_gl.get("pshira"))
    outline = "020202"
    z = 0
    
    if a in [15, 19, 54]:
        sub = main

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
    elif a in [29, 30]:
        z = 29
    elif a == 31:
        z = 30
    elif a == 33:
        z = 12
    elif a in [34, 35, 36]:
        z = a - 13
        if a == 36:
           sub, main, _ = fix_colors(data_gl.get("pshirc"), lg, data_gl.get("pshira"))
    elif a == 54:
        z = 36
    elif a == 78:
        z = 3
        sub = main

    try:
        return str(z), main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_jacket_1, e))
    
def fix_jacket_2(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit la valeur de la veste GC dans GL2.
    Args: 
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: liste des caractéristiques de la veste en GL2.
    """
    (a, main, sub, outline) = fix_jacket_1(data_gl, lg)

    x2, y2, rotation2 = '0', '0', '0'
    xs2, ys2 = '20', '20'
    xskew2, yskew2 = '0', '0'
    base1, trim1, line1 = base2, trim2, line2 = main , sub, outline
    opacity1 = opacity2 = '1'
    shade1 = shade2 = '020202'
    a = int(a)

    if a == 0:
        z1, z2 = 0, 0
    elif a in [1, 2, 3, 4]:
        z1, z2 = 1, a
    elif 5 <= a <= 10:
        z1, z2 = a - 4, 0
    elif a in [11, 12, 13, 14]:
        z1, z2 = 7, a - 10
    elif 15 <= a <= 35 or 37 <= a <= 43 or a == 45 or 50 <= a <= 58:
        z1, z2 = a - 8, 0
    elif a == 36:
        z1, z2 = 28, 5
    elif a == 44:
        z1, z2 = 36, 6
    elif 46 <= a <= 49:
        z1, z2 = a - 8, a - 39
    elif a == 59:
        z1, z2 = a - 8, 11
    elif 60 <= a:
        z1, z2 = a - 8, 0

    if a in [1, 2, 3, 4]:
        trim1 = main
    elif a == 41:
        trim1 = '020202'
    elif a == 48:
        trim2 = outline
    elif a == 61:
        trim1 = fix_trim1_jacket61(base1, lg)

    try:
        return (str(z1), str(z2), x2, y2, rotation2, xs2, ys2, xskew2, yskew2, base1, base2, 
            trim1, trim2, shade1, shade2, line1, line2, opacity1, opacity2
        )
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_jacket_2, e))

def fix_sleeve(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit la valeur du manche (droit) GC dans GL2.
    Args:
        a: côté du manche ("sleeves" ou "r_sleeve") GC.
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: liste des caractéristiques du manche (droit) en GL2.
    """
    a = data_gl.get("pslee")
    base, trim, _ = fix_colors(data_gl.get("psleec"), lg, data_gl.get("psleea"))
    opacity = '1'
    shade = line = '020202'
    
    if a in [5, 11, 28, 40, 53]:
        za = 0

    if a <= 4:
        za = a
    elif 6 <= a <= 9:
        za = a - 1
    elif a == 10:
        za = 26
    elif 12 <= a <= 27:
        za = a - 3
    elif a == 29:
        za = 35
    elif 30 <= a <= 39 or (44 <= a and a != 53):
        za = a - 5
    elif a == 41:
        za = 48
    elif a == 42:
        za = 37
    elif a == 43:
        za = 36

    if za == 3:
        trim, _, _ = fix_colors(data_gl.get("psleec"), lg, data_gl.get("psleea"))

    try:
        return str(za), base, trim, shade, line, opacity
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_sleeve, e))

def fix_glove(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit la valeur du gant (droit) GL dans GL2.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: liste des caractéristiques du gant (droit) en GL2.
    """
    a = data_gl.get("pglov")
    base, trim, _ = fix_colors(data_gl.get("pglovc"), lg, data_gl.get("pglova"))
    line = "020202"
    opacity = '1'
    shade = '020202'

    if a <= 11:
        za = a
    elif a in [13, 14]:
        za = 12
    elif a in [26, 27, 28]:
        za = a - 13
    elif a == 30:
        za = 16
    elif a == 35:
        za = 17
    else:
        za = 0

    dico_gloves = {
        0: 0, 1: 8, 2: 4, 3: 5, 4: 1, 5: 6, 6: 2, 7: 5, 8: 1, 9: 7, 10: 3, 
        12: 4, 13: 8, 14: 8, 15: 8, 16: 4, 17: 8
    }

    z = dico_gloves.get(int(za))

    if za in [2, 4, 6, 7, 8, 10, 12]:
        trim = base

    try:
        return str(z), base, trim, shade, line, opacity
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_glove, e))

def fix_wrist(c: str, data_gl: dict, lg: str) -> tuple:
    """
    Transcrit la valeur de l'accessoire du poignet (droit) GC dans GL2.
    Args:
        a: côté du gant, "r", "l"
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: liste des caractéristiques de l'accessoire du poignet (droit) en GL2.
    """
    a = data_gl.get("pglov")
    x, y, rotation = '0', '0', '0'
    xs, ys = '20', '20'
    xskew, yskew = '0', '0'
    base, trim, _ = fix_colors(data_gl.get("pglovc"), lg, data_gl.get("pglova"))
    opacity = '1'
    shade = line = '020202'
    
    if a == 14:
        za = 9
    elif 15 <= a <= 19:
        za = a - 14
    elif a == 20:
        za = 7
    elif a == 23:
        za = 11
    elif a == 24:
        za = 10
    elif a == 25:
        za = 8
    elif a == 29:
        za = 12
    elif a == 31:
        if c == "r":
            za = 13
        else:
            za = 14
    elif a == 32:
        za = 6
    elif a in [33, 34]:
        za = a - 18
    else:
        za = 0

    if za in [1, 2]:
        z = 4
        base = trim
    elif za in [12, 16]:
        z = 1
        trim = base
    else:
        z = 0

    try:
        return str(z), x, y, rotation, xs, ys, xskew, yskew, base, trim, shade, line, opacity
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_wrist, e))

def fix_shoulder(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit la valeur de l'accessoire de l'épaule (droite) GL dans GL2.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: liste des caractéristiques de l'accessoire de l'épaule (droite) en GL2.
    """
    sleeves = data_gl.get("pslee")
    base, trim, _ = fix_colors(data_gl.get("psleec"), lg, data_gl.get("psleea"))
    shade = line = "020202"
    x, y, rotation = '0', '0', '0'
    xs, ys = '20', '20'
    xskew, yskew = '0', '0'
    opacity = '1'
    
    if sleeves == 5:
        za = 4
        line = trim
    elif sleeves in [9, 10, 11, 26]:
        za = 2
        trim, base, _ = fix_colors(data_gl.get("psleec"), lg, data_gl.get("psleea"))
    elif sleeves == 28:
        za = 7
    elif sleeves == 40:
        za = 8
    elif sleeves == 48:
        za = 9
        trim = base
    else:
        za = 0
    
    try:
        return str(za), x, y, rotation, xs, ys, xskew, yskew, base, trim, shade, line, opacity
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_shoulder, e))
        