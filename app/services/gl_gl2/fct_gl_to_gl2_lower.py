### ----------------------------------------------------------------------- ###
                            ### Importations ###
### ----------------------------------------------------------------------- ###

    # Importations de fonctions
from app.services.gl_gl2.fct_fix import fix_colors
from app.services import erreur_fct

    # Importation d'un module externe
from random import choice

### ----------------------------------------------------------------------- ###
                ### Fonctions de convertion pour le bas ###
### ----------------------------------------------------------------------- ###

def fix_pants(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit la valeur du pantalon (du côté droit) GC dans GL2.
    Args:
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur du pantalon (coté droit) GL2 et ses caractéristiques.
    """
    a = data_gl.get("ppant")
    base, trim, _ = fix_colors(data_gl.get("ppantc"), lg, data_gl.get("ppantc"))
    line = shade =  "020202"
    opacity = '1'
    
    if a in [0, 1, 2]:
        za = a
    elif 3 <= a <= 10 or a in [21, 23, 24, 27, 28, 29, 30, 33, 35, 37, 40, 41, 44, 51, 52]:
        za = 22
    elif a in [11, 12]:
        za = 16
    elif a in [13, 14]:
        za = 17
    elif a in [15, 16, 17]:
        za = a + 3
    elif a in [18, 19, 20]:
        za = a - 15
    elif a == 26:
        za = 6
    elif a in [22, 25, 43]:
        za = 26
    elif a in [31, 32, 36, 46]:
        za = 23
    elif a == 34:
        za = 7
    elif a == 38:
        za = 21
    elif a == 39:
        za = 25
    elif a == 42:
        za = 14
    elif a in [47, 48]:
        za = a - 35
    elif a in [49, 50]:
        za = a - 39
    elif a == 52:
        za = 9
    elif a == 54:
        za = 27
    
    if (a in [1, 33, 34, 35, 37, 38, 40, 41, 44, 51, 52, 54] or 21 <= a <= 30 or 
        (3 <= a <= 13 and a not in [9, 12]) or za == 14):
        trim = base

    if za in [10, 12]:
        trim = '020202'
    elif za == 29:
        trim = '26252C'

    try:
        return str(za), base, trim, shade, line, opacity
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_pants, e))

def fix_sock(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit la valeur de la chaussette (droite) GC dans GL2.
    Args:
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de la chaussette (droite) GL2 et ses caractéristiques.
    """
    
    opacity = '1'
    a = data_gl.get("ppant")
    shoes = data_gl.get("pshoe")
    base, trim, _ = fix_colors(data_gl.get("ppantc"), lg, data_gl.get("ppanta"))
    line = shade =  "020202"
    
    za = 0
    
    if a in [1, 2, 20, 34, 49, 50]:
        za = 5
    elif a in [3, 17, 25, 32, 47, 48]:
        za = 3
    elif a in [4, 13, 35, 39]:
        za = 2
    elif a == 5:
        za = 18
    elif a in [6, 41]:
        za = 17
    elif a == 7:
        za = 33
    elif a == 8:
        za = 32
    elif a == 9:
        za = 42
    elif a == 10:
        za = 52
    elif a in [11, 26, 27, 54]:
        za = 4
    elif a in [22, 30, 46]:
        za = 1
    elif a == 23:
        za = 7
    elif a == 24:
        za = 57
    elif a in [28, 29]:
        za = a - 6
    elif a in [33, 53]:
        za = 118
    elif a == 36:
        za = 122
    elif a == 37:
        za = 61
    elif a == 40:
        za = 121
    elif a == 44:
        za = 106
    elif a == 45:
        za = choice([22, 23])
    elif a == 51:
        za = 78
    
    if za == 0 and shoes in [18, 19]:
        za = 5
        main, _, _ = fix_colors(data_gl.get("pshoec"), lg)
    
    if a in [1, 2, 13, 24, 27, 30, 36, 53]:
        trim = base
    elif a in [11, 20, 26, 34, 39, 46, 47, 48, 49, 50]:
        base = trim

    if za == 123:
        base = choice(['FFA29D', 'FFCC9D', 'FFF39D', 'D5EBAB', 'AAEBE5', 'D2ABEA'])

    try:
        return str(za), base, trim, shade, line, opacity
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_sock, e))

def fix_shoe(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit la valeur de la chaussure (droite) GC dans GL2.
    Args:
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de la chaussure (droite) GL2 et ses caractéristiques.
    """
    x, y, rotation = '0', '0', '0'
    xs, ys = '20', '20'
    xskew, yskew = '0', '0'
    base, trim, _ = fix_colors(data_gl.get("pshoec"), lg, data_gl.get("pshoea"))
    opacity = '1'
    shade = line = '020202'

    a = data_gl.get("pshoe")
    
    if a <= 4:
        za = a
    elif a in [5, 6]:
        za = a + 49
    elif 7 <= a:
        za = a - 2

    if za in [32, 33, 35, 45, 48, 53, 58]:
        trim, base, _ = fix_colors(data_gl.get("pshoec"), lg, data_gl.get("pshoea"))
    elif za == 66:
        trim = '26252C'

    try:
        return str(za), x, y, rotation, xs, ys, xskew, yskew, base, trim, shade, line, opacity
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_shoe, e))

def fix_belt_skirt(type: str, data_gl: dict, lg: str) -> tuple:
    """
    Transcrit la valeur de la ceinture/jupe (de devant ou de derrière) GL dans GL2.
    Args:
        type: type de ceinture/jupe ('top' ou 'bottom') GC.
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de la ceinture/jupe (de devant ou de derrière) GL2 et ses
            caractéristiques.
    """

    a = data_gl.get("pbelt")
    base, trim, _ = fix_colors(data_gl.get("pbeltc"), lg, data_gl.get("pbelta"))
    x, y, rotation = '0', '0', '0'
    xs, ys = '20', '20'
    xskew, yskew = '0', '0'
    opacity = '1'
    shade = line ='020202'
    
    if type == "top":
        za = 0
        shirt = data_gl.get("pshir")
    
        if shirt in [15, 19, 60, 62, 76]:
            base, trim, _ = fix_colors(data_gl.get("pshirc"), lg, data_gl.get("pshira"))
    
        elif shirt in [15, 19, 62, 100]:
            za = 35
        elif shirt == 60:
            za = 73
        elif shirt == 76:
            za = 72
        elif shirt in [93, 95]:
            za = shirt - 25
            sub = "EEE9FF"
        elif shirt == 94:
            za = 69
            sub = "FFFFFF"
        elif shirt == 96:
            za = 42
    
    else:
        za = a
        pants = data_gl.get("ppant")
    
        if a == 58:
            trim = base
    
        elif a == 0 and pants == 42:
            za = 93
            base, trim, _ = fix_colors(data_gl.get("ppantc"), lg, data_gl.get("ppanta"))


    if za == 0:
        z = 0
    elif za in [1, 2]:
        z = za + 2
    elif za == 3:
        z = 2
    elif za == 4:
        z = 1
    elif 5 <= za:
        z = za

    if za in [63, 73, 90]:
        trim, base, _ = fix_colors(data_gl.get("pbeltc"), lg, data_gl.get("pbelta"))

    try:
        return str(z), x, y, rotation, xs, ys, xskew, yskew, base, trim, shade, line, opacity
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_belt_skirt, e))

def fix_thigh_acc(lg: str) -> tuple:
    """
    Donne les valeurs de l'accessoire de cuisse (droite et gauche) par défault dans GL2.
    Args:
        lg: langue du siteweb.
    Returns:
        tuple: valeur de l'accessoire de cuisse (droite et gauche) GL2 et ses caractéristiques.
    """
    z1 = z2 = '0'
    x1, y1, rotation1 = '0', '0', '0'
    x2, y2, rotation2 = '0', '0', '0'
    xs1, ys1 = '20', '20'
    xs2, ys2 = '20', '20'
    xskew1, yskew1 = '0', '0'
    xskew2, yskew2 = '0', '0'
    base1 = trim1 = line1 = shade1 = 'FFFFFF'
    base2 = trim2 = line2 = shade2 = 'FFFFFF'
    opacity1 = opacity2 = '1'

    try:
        return (z1, z2, x1, x2, y1, y2, rotation1, rotation2, xs1, xs2, ys1, ys2,
            xskew1, xskew2, yskew1, yskew2, base1, base2, trim1, trim2, shade1,
            shade2, line1, line2, opacity1, opacity2
        )
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_thigh_acc, e))

def fix_foot_acc(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit la valeur de l'accessoire de genou (droit ou gauche) GC dans GL2.
    Args:
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Return:
        tuple: valeur de l'accessoire de pied (droit ou gauche) GL2 et ses
            caractéristiques.
    """

    a = data_gl.get("ppant")
    base, trim, _ = fix_colors(data_gl.get("ppantc"), lg, data_gl.get("ppanta"))
    x, y, rotation = '0', '0', '0'
    xs, ys = '20', '20'
    xskew, yskew = '0', '0'
    opacity = '1'
    shade = line = '020202'

    if a == 22:
        z = 2
        trim = base
    elif a == 17:
        base = choice(['FFFA9A', 'FF9B4B', 'F9514A'])
    elif a == 53:
        z = 3
        base = trim
    else:
        z = 0

    try:
        return str(z), x, y, rotation, xs, ys, xskew, yskew, base, trim, shade, line, opacity
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_foot_acc, e))
