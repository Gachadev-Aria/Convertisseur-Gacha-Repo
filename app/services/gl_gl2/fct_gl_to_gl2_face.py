### ----------------------------------------------------------------------- ###
                            ### Importations ###
### ----------------------------------------------------------------------- ###

    # Importations de fonctions
from app.services.gl_gl2.fct_fix import fix_xs_ys, fix_xs_ys_neg, fix_trim_iris1
from app.services.gl_gl2.fct_fix import fix_scelera, fix_shade_iris, fix_base_iris69
from app.services.gl_gl2.fct_fix import fix_line_iris80, fix_shade_mouth72, fix_colors
from app.services.gl_gl2.fct_fix import fix_shade_mouth102, fix_skin_colors
from app.services import erreur_fct

    # Importation d'un module externe
from random import choice

### ----------------------------------------------------------------------- ###
                ### Fonctions de convertion du visage ###
### ----------------------------------------------------------------------- ###

def fix_eyes(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit les yeux gauches GL dans GL2.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur des yeux GL2 et ses caractéristiques.
    """
    
    a = data_gl.get("peyes")
    x, y, rotat = 0, 0, 0
    xs, ys = 20, 20
    xskew, yskew = 0, 0
    base = trim = line = "020202"
    opacity = '0'
    scelera = 'FFFFFF'

    if 0 <= a <= 15:
        z = a
    elif a in [16, 28, 29, 47, 60]:
        z = 0
    elif 17 <= a <= 27:
        z = a - 1
    elif a == 30:
        z = 3
    elif a in [31, 32]:
        z = a + 90
    elif a in [34, 35]:
        z = a + 57
    elif a in [33, 36, 52]:
        z = 119
    elif 37 <= a <= 46:
        z = a + 56
    elif a == 48:
        z = 95
    elif 49 <= a <= 51:
        z = a + 54
    elif 53 <= a <= 59:
        z = a + 53
    elif a in [60, 91]:
        z = 120
    elif 61 <= a <= 88:
        z = a - 34
    elif a in [89, 90]:
        z = a + 27
    elif a == 92:
        z = 118

    if a in [11, 20, 23]:
        scelera = 'EDEDED'
    elif a == 24:
        scelera = "D0CBC6"
    elif a == 25:
        scelera = fix_colors(data_gl.get('peye1c'), lg)
    elif a == 26:
        base = trim = '202020'
    elif a == 27:
        scelera = '1E1E1E'
    elif a == 30:
        scelera = '191919'
    elif a == 33:
        scelera = fix_colors(data_gl.get('sub_eyes'), lg)
    elif a == 42:
        trim = '9FD2FF'
    elif a == 48:
        opacity = '20'
    elif a == 49:
        scelera = fix_colors(data_gl.get('main_skin'), lg)
    elif a == 81:
        scelera = fix_scelera(data_gl.get("pskinc"), lg)
    elif a == 79:
        base = trim = line = "27263A"
    elif a == 80:
        base = trim = line = "3A183A"
    elif a == 84:
        base = trim = line = "2E1F3C"

    if a == 1:
        x, ys = 1, 21
    elif a == 2:
        x, y = 2, 2
    elif a in [3, 30]:
        x = 2
    elif a == 4:
        x, y, ys = 2, -2, 21
    elif a == 5:
        y, xs, xskew = 1, 19, 1
    elif a == 6:
        x, y, xs, xskew = -1, -1, 19, 1
    elif a in [7, 8]:
        x = 1
    elif a in [9, 10]:
        ys = 21
    elif a == 11:
        x, y, xs, ys = -1, -3, 21, 22
    elif a == 12:
        y, xs, ys = -3, 21, 21
    elif a in [13, 41, 43]:
        x, y, xs, ys = 1, -2, 21, 21
    elif a == 14:
        x, y = 3, -3
    elif a in [15, 19, 23]:
        x, y, xs, ys = 2, -3, 21, 21
    elif a == 17:
        x, y, ys = 1, -3, 22
    elif a == 18:
        x, y, xs, ys = 4, -3, 21, 22
    elif a == 20:
        x, y, xs = 2, -2, 19
    elif a == 21:
        x, y, ys = 1, -2, 21
    elif a == 22:
        x, y = 2, -2
    elif a == 24:
        x, y, ys = 3, -3, 21
    elif a in [25, 57]:
        x, y, ys = 3, -1, 21
    elif a == 26:
        x, y, ys = 4, -2, 21
    elif a in [27, 37]:
        x, y, ys = 2, -4, 21
    elif a in [31, 52]:
        x, y, xs, ys = 1, -5, 21, 21
    elif a == 32:
        x, y = 2, -3
    elif a in [33, 36]:
        x, y, xs, ys = -1, -5, 21, 21
    elif a == 34:
        x, y, xs, ys = 3, -4, 21, 21
    elif a == 35:
        y, xs, ys = -4, 21, 21
    elif a == 38:
        x, y, ys = 5, -2, 21
    elif a == 39:
        x, y, xs, ys = 1, -2, 22, 24
    elif a == 40:
        x, y, xs, ys = 1, -2, 21, 22
    elif a == 42:
        y, xs, ys = -3, 22, 22
    elif a == 44:
        y, xs, ys = -2, 19, 19
    elif a == 45:
        x, y, ys = 3, -4, 21
    elif a == 46:
        x, ys = 2, 21
    elif a == 48:
        y, ys = -6, 36
    elif a == 49:
        x, y, ys = 1, -5, 21
    elif a == 50:
        x, y, xs, ys = -3, -3, 21, 22
    elif a == 51:
        x, y, ys = 1, -4, 21
    elif a == 53:
        y, xs, ys = 2, 9, 9
    elif a == 54:
        x, y = 4, 1
    elif a == 55:
        x, y, ys = -1, -1, 21
    elif a == 56:
        x, y, ys = 1, -3, 21
    elif a == 58:
        x, y, xs, ys = 3, -2, 21, 22
    elif a == 59:
        x, y, xs = 1, -1, 19
    elif a == 59:
        x, y, ys = 2, -3, 21
    if a in [79]:
        x, y, xs, ys = int(x) - 1, int(y) - 3, int(xs) + 2, int(ys) + 2
    if a in [80]:
        x, y, xs, ys = int(x) - 1, int(y) - 3, int(xs) + 2, int(ys) + 3  
    if a in [62, 63, 65, 66]:
        x, y, xs, ys = int(x) - 1, int(y) - 4, int(xs) + 3, int(ys) + 3
    if a in [68]:
        x, y, xs, ys = int(x) - 1, int(y) - 4, int(xs) + 3, int(ys) + 2
    if a == 60:
        x, y, xs, ys = 0, -2, 20, 20
    if a == 64:
        x, y, xs, ys = int(x) - 1, int(y) - 3, int(xs) + 3, int(ys) + 2
        opacity = '5'
        scelera = 'A898C9'
    if a == 67:
        x, y, xs, ys = int(x) - 1, int(y) - 4, int(xs) + 3, int(ys) + 3
        scelera = 'DEDEDE'
    if a == 69:
        x, y, xs, ys = int(x) - 1, int(y) - 4, int(xs) + 3, int(ys) + 2
        base = trim = line = '313131'
        opacity = '2'
    if a == 70:
        x, y, xs, ys = int(x) - 1, int(y) - 3, int(xs) + 2, int(ys) + 2
        base = '202020'
    if a == 71:
        x, y, xs, ys = int(x) - 1, int(y) - 3, int(xs) + 3, int(ys) + 3
        base = '202020'
        trim = '4E295E'
    if a in [72, 73, 74, 75]:
        x, y, xs, ys = int(x) - 1, int(y) - 3, int(xs) + 3, int(ys) + 3
    if a == 76:
        x, y, xs, ys = int(x) - 1, int(y) - 3, int(xs) + 3, int(ys) + 2
    if a in [77, 78]:
        x, y, xs, ys = int(x) - 1, int(y) - 2, int(xs) + 2, int(ys) + 3
    if a == 81:
        x, y, xs, ys = int(x) - 1, int(y) - 3, int(xs) + 2, int(ys) + 2
        scelera = '1F1F1F'
    if a == 82:
        x, y, xs, ys = int(x) - 1, int(y) - 2, int(xs) + 3, int(ys) + 2
    if a == 83:
        x, y, xs, ys = int(x) - 1, int(y) - 2, int(xs) + 3, int(ys) + 2
    if a == 87:
        y, xs, ys = int(y) - 2, int(xs) + 3, int(ys) + 1
    c = [84, 85, 86, 88, 89, 90, 91, 92]
    if a in c:
        y, xs, ys = int(y) - 2, int(xs) + 3, int(ys) + 2

    try:
        return (str(z), str(x), str(y), rotat, str(xs), str(ys), opacity, xskew,
            yskew, base, trim, line, scelera
        )
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_eyes, e))

def fix_r_eye(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit les yeux droits GL dans GL2.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur des yeux GL2 et ses caractéristiques.
    """
    a = data_gl.get("peyes")
    x, y, rotat = 10, 0, 0
    xs, ys = -13, 20
    xskew, yskew = 0, 0
    base = trim = line = "020202"
    opacity = '0'
    scelera = 'FFFFFF'

    if 0 <= a <= 15:
        z = a
    elif a in [16, 28, 29, 47, 60]:
        z = 0
    elif 17 <= a <= 27:
        z = a - 1
    elif a == 30:
        z = 3
    elif a in [31, 32]:
        z = a + 90
    elif a in [34, 35]:
        z = a + 57
    elif a in [33, 36, 52]:
        z = 119
    elif 37 <= a <= 46:
        z = a + 56
    elif a == 48:
        z = 95
    elif 49 <= a <= 51:
        z = a + 54
    elif 53 <= a <= 59:
        z = a + 53
    elif a in [60, 91]:
        z = 120
    elif 61 <= a <= 88:
        z = a - 34
    elif a in [89, 90]:
        z = a + 27
    elif a == 92:
        z = 118
    
    if a in [11, 20, 23]:
        scelera = 'EEEEEE'
    elif a == 24:
        scelera = 'D0CBC6'
    elif a == 25:
        scelera = fix_colors(data_gl.get('peye2c'), lg)
    elif a == 26:
        base = trim = '202020'
    elif a == 27:
        scelera = '1E1E1E'
    elif a == 30:
        scelera = '191919'
    elif a == 33:
        scelera = fix_colors(data_gl.get('sub_eyes'), lg)
    elif a == 42:
        trim = '9FD2FF'
    elif a == 48:
        opacity = '20'
    elif a == 49:
        scelera = fix_colors(data_gl.get('main_skin'), lg)
    elif a == 81:
        scelera = fix_scelera(data_gl.get("pskinc"), lg)
    elif a == 79:
        base = trim = line = "27263A"
    elif a == 80:
        base = trim = line = "3A183A"
    elif a == 84:
        base = trim = line = "2E1F3C"

    if a == 1:
        ys = 21
    elif a == 2:
        y, yskew = 2, 2
    elif a in [3, 30]:
        x, xs = 9, -14
    elif a == 4:
        x, y, xs, ys = 9, -2, -14, 21
    elif a == 5:
        x = 9
    elif a == 6:
        x, y, xs = 13, -1, -14
    elif a in [7, 8]:
        x, yskew = 11, 2
    elif a == 9:
        x, ys, yskew = 12, 21, 1
    elif a == 10:
        x, ys = 13, 21
    elif a == 11:
        x, y, xs, ys = 12, -3, -12, 22
    elif a == 12:
        x, y, xs, ys, yskew = 13, -3, -14, 21, 1
    elif a == 13:
        x, y, xs, ys = 12, -2, -14, 21
    elif a in [14, 32]:
        x, y, xs = 11, -3, -12
    elif a in [15, 17, 21]:
        x, y, ys, yskew = 12, -2, 21, 1
    elif a == 18:
        y, xs, ys, yskew = -2, -14, 21, 1
    elif a == 19:
        x, y, ys, yskew = 12, 2, -14, -1
    elif a == 20:
        x, y, xs = 12, 2, -13
    elif a == 22:
        y, xs = -2, -14
    elif a == 23:
        x, y, xs, ys = 9, -3, -15, 21
    elif a == 24:
        x, y, xs, ys, yskew = 12, -3, -14, 21, 2
    elif a == 25:
        x, y, xs, ys, yskew = 11, -1, -12, 21, 1
    elif a == 26:
        x, y, xs, ys, yskew = 11, -2, -12, 21, 1
    elif a == 27:
        x, y, xs, ys = 12, -4, -12, 21
    elif a == 31:
        x, y, xs, ys, yskew = 11, -5, -14, 21, 1
    elif a in [33, 36]:
        x, y, xs, ys = 14, -5, -16, 21
    elif a == 34:
        y, xs, ys = -3, 15, 21
    elif a == 35:
        x, y, xs, ys, rotat = 12, -3, -15, 21, 5
    elif a == 37:
        y, xs = -3, -15
    elif a == 38:
        x, y, xs = 9, -2, -16
    elif a == 39:
        x, y, xs, ys = 9, -2, -18, 24
    elif a == 40:
        x, y, xs, ys = 13, -2, -17, 22
    elif a == 41:
        x, y, xs, ys = 6, -2, 17, 21
    elif a == 42:
        x, y, xs, ys = 11, -3, -19, 21
    elif a == 43:
        x, y, xs, ys = 13, -2, -17, 21
    elif a == 44:
        x, y, xs, ys = 13, -2, -17, 19
    elif a == 45:
        x, y, xs, ys, yskew = 8, -4, -15, 21, 1
    elif a == 46:
        x, y, xs = 11, -1, -18
    elif a == 48:
        x, y, xs, ys = 11, -6, -17, 36
    elif a == 49:
        x, y, xs, ys = 7, -5, 17, 21
    elif a == 50:
        x, y, xs, ys = 12, -3, -18, 22
    elif a == 51:
        x, y, xs, ys = 13, -4, -17, 21
    elif a == 52:
        x, y, xs = 14, -5, -17
    elif a == 53:
        x, y, xs, ys = 12, 2, -7, 9
    elif a == 54:
        x, y, xs = 9, 1, -16
    elif a == 55:
        x, y, xs, ys = 11, -1, -17, 21
    elif a == 56:
        x, y, xs, ys = 11, -3, -15, 21
    elif a == 57:
        y, ys = -2, 21
    elif a == 58:
        x, y, xs, ys = 13, -2, -15, 22
    elif a == 59:
        x, y, xs = 14, -1, -16
    elif a == 61:
        x, y, xs = 9, -3, -14
    if a in [76]:
        y, xs, ys = int(y) - 2, int(xs) - 1, int(ys) + 1
    if a in [99]:
        y, xs, ys = int(y) - 3, int(xs) - 6, int(ys) + 2
    if a == 62:
        y, xs, ys = int(y) - 4, int(xs) - 3, int(ys) + 2
    if a == 63:
        x, y, xs, ys = int(x) + 2, int(y) - 4, int(xs) - 1, int(ys) + 2
    if a == 64:
        y, xs, ys = int(y) - 2, int(xs) - 1, int(ys) + 1
        opacity = '5'
        scelera = 'A898C9'
    if a == 65:
        y, xs, ys = int(y) - 4, int(xs) - 1, int(ys) + 3
    if a == 66:
        x, y, xs, ys = int(x) + 2, int(y) - 3, int(xs) - 3, int(ys) + 1
    if a == 67:
        x, y, xs, ys = int(x) + 2, int(y) - 4, int(xs) - 3, int(ys) + 1
        scelera = 'DEDEDE'
    if a in [68, 122]:
        x, y, xs, ys = int(x) + 1, int(y) - 3, int(xs) - 3, int(ys) + 1
    if a == 69:
        x, y, xs, ys = int(x) - 1, int(y) - 3, int(xs) - 1, int(ys) + 1
        base = trim = line = '313131'
        opacity = '2'
    if a == 70: 
        x, y, xs, ys, xskew = int(x) + 2, int(y) - 3, int(xs) - 2, int(ys) + 2, '-1'
        base = '202020'
    if a in [71, 97]:
        x, y, xs, ys = int(x) - 1, int(y) - 3, int(xs) - 3, int(ys) + 2
    if a == 71:
        base, trim = '202020', '4E295E'
    if a == 72:
        y, xs, ys = int(y) - 3, int(xs) - 3, int(ys) + 2
    if a in [73]:
        x, y, xs, ys = int(x) + 1, int(y) - 3, int(xs) - 3, int(ys) + 2
    if a in [74, 79]:
        x, y, xs, ys = int(x) - 1, int(y) - 3, int(xs) - 1, int(ys) + 2
    if a == 75:
        y, xs, ys = int(y) - 1, int(xs) - 2, int(ys) + 1
    if a in [77]:
        y, xs, ys = int(y) - 2, int(xs) - 3, int(ys) + 2
    if a == 78:
        y, xs, ys = int(y) - 2, int(xs) - 2, int(ys) + 2
    if a == 80:
        x, y, xs, ys = int(x) + 1, int(y) - 3, int(xs) - 2, int(ys) + 1
    if a == 81:
        x, y, xs, yskew = int(x) - 4, int(y) - 1, int(xs) - 1, '-2'
        scelera = '1F1F1F'
    if a == 82:
        y, xs, ys, yskew = int(y) - 1, int(xs) - 2, int(ys) + 1, "-1"
    if a in [83, 87]:
        y, xs, ys = int(y) - 2, int(xs) - 2, int(ys) + 1
    if a == 84:
        x, y, xs, ys = int(x) + 1, int(y) - 2, int(xs) - 2, int(ys) + 1
    if a == 85:
        x, y, xs, ys = int(x) + 2, int(y) + 2, int(xs) - 1, int(ys) + 1
    if a == 86:
        x, y, ys = int(x) - 1, int(y) - 2, int(ys) + 1
    if a == 88:
        x, y, xs, ys = int(x) + 1, int(y) - 2, int(xs) - 3, int(ys) + 1
    if a == 89:
       x, y, xs, yskew = int(x) - 1, int(y) - 3, int(xs) + 31, "2"
    if a == 90:
        x, y, xs = int(x) - 1, int(y) - 2, int(xs) + 31
    if a == 91:
        x, y, xs, ys = int(x) + 1, int(y) - 2, int(xs) - 5, int(ys) + 1
    if a == 92:
        y, xs, ys = int(y) - 3, int(xs) - 5, int(ys) + 2

    try:
        return (str(z), str(x), str(y), rotat, str(xs), str(ys), opacity, xskew,
            yskew, base, trim, line, scelera
        )
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_r_eye, e))

def fix_iris(formulaire: dict, data_gl: dict, lg: str) -> tuple:
    """
    Transcrit l'iris GL en GL2 en fonction des yeux GL.
    Args:
        formulaire: réponses aux questions du site web.
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de l'iris GL2 et ses caractéristiques.
    """
    a = data_gl.get("peyes")
    b = formulaire.get("view")
    z = 1
    x, y, rotat = 0, 0, 0
    xs, ys = 20, 20
    xskew, yskew = '0', '0'
    base, trim, line = fix_colors(data_gl.get("ppup1c"), lg)
    base1, trim1, _ = fix_colors(data_gl.get("ppup1c"), lg)
    shade = fix_shade_iris(base, lg)
    opacity = '20'

    if (a in [1, 11, 12, 13, 18, 19, 21, 22, 31, 62, 64, 65, 66, 70, 
              74, 75, 76, 77, 78, 79, 81, 82, 83, 84, 85, 86]):
        opacity = '0'

    if a in [3, 6, 7, 8, 15, 17, 20, 61, 63, 88]:
        z = 11
    elif a in [9, 21, 80]:
        z = 6
    elif a in [67]:
        z = 13
    elif a in [69]:
        z = 20
    elif a in [72, 73]:
        z = 10
    elif a in [84]:
        z = 9
    elif (52 <= a <= 60 or 33 <= a <= 45 or a in [16, 25, 26, 28, 29, 30, 47, 48, 50, 51, 60, 89, 90, 92]):
        z = 0

        try:
            return (str(z), str(x), str(y), str(rotat), str(xs), str(ys), opacity, xskew, yskew, base, trim,
                shade, line
            )
        except Exception as e:
            raise Exception(erreur_fct(lg, fix_iris, e))

    if a in [23, 32, 52]:
        base = trim = shade = line = 'FFFFFF'
    elif a == 27:
        base = trim = line = '1E1E1E' 
    elif a == 69:
        trim = base1
        base = fix_base_iris69(base1, trim1, lg)
    elif a == 71:
        base = trim1
        trim = base1

    if a == 1:
        x, y, xs, ys = -1, -2, 19, 23
        trim = fix_trim_iris1(base, lg)
    elif a == 2:
        y, xs, ys = -3, 18, 16
    elif a in [3, 30]:
        x, rotat, xs, ys = 1, 350, 18, 22
    elif a == 4:
        y, ys = 1, 18
    elif a == 5:
        x, xs, ys = -1, 18, 15
    elif a == 6:
        y, xs, ys = -2, 15, 17
    elif a == 7:
        y, xs, ys = -1, 18, 18
    elif a == 8:
        y, xs, ys = -3, 19, 17
    elif a == 9:
        x, xs, ys = 1, 17, 18
    elif a == 10:
        xs, ys = 18, 19
    elif a == 11:
        x, xs, ys, rotat = -1, 14, 13, 353
    elif a in [12, 15]:
        x, xs, ys = -1, 19, 15
    elif a == 13:
        y, xs, ys = -1, 14, 13
    elif a == 14:
        y, xs, ys = -1, 18, 19
    elif a == 17:
        x, y, xs, ys = -2, 1, 19, 39
    elif a == 18:
        x, y, xs, ys, yskew = 2, -1, 12, 16, 4
    elif a == 19:
        x, y, xs, ys = 2, -1, 12, 13
    elif a == 20:
        x, y, xs, ys = 2, 1, 13, 12
    elif a == 21:
        x, xs, ys = 1, 15, 14
    elif a == 22:
        x, y, xs, ys = 1, -2, 12, 11
    elif a == 24:
        x, y, xs, ys = 1, -1, 17, 16
    elif a == 31:
        x, y, xs, ys = -3, -1, 17, 14
    elif a == 61:
        x, xs = -1, 21
        shade = '80DFFF'
    elif a == 62:
        x, y, xs, ys = int(x) + 1, int(y) + 2, int(xs) - 4, int(ys) - 6
    elif a == 63:
        x, y, ys = int(x) - 2, int(y) + 4, int(ys) - 7
    elif a == 64:
        x, y, xs, ys = int(x) - 3, int(y) - 2, int(xs) + 2, int(ys) + 1
    elif a == 65:
        x, y, xs, ys = int(x) - 3, int(y) - 2, int(xs) + 1, int(ys) - 4
    elif a == 66:
        x, y, xs, ys = int(x) + 1, int(y) - 2, int(xs) - 5, int(ys) - 3
    elif a == 67:
        x, y, rotat, xs, ys = int(x) - 1, int(y) - 2, int(rotat) + 350, int(xs) - 1, int(ys) - 3
        shade = '202020'
    elif a == 68:
        y, ys = int(y) + 1, int(ys) + 1
    elif a == 69:
        x, y, xs, ys = int(x) - 2, int(y) - 2, int(xs) - 3, int(ys) - 7
        shade = '2E2E2E'
    elif a == 70:
        x, y, xs, ys, xskew = int(x) + 1, int(y) + 3, int(xs) - 3, int(ys) - 3, '1'
    elif a == 71:
        y, xs, ys = int(y) + 4, int(xs) - 1, int(ys) - 4
        opacity = '13'
    elif a == 72:
        x, y, xs, ys = int(x) - 1, int(y) + 4, int(xs) - 1, int(ys) - 1
    elif a == 73:
        x, y, ys = int(x) - 2, int(y) + 4, int(ys) - 1
    elif a == 74:
        x, y, xs, ys, xskew = int(x) - 1, int(y) - 2, int(xs) - 1, int(ys) - 1, '1'
    elif a == 75:
        x, y, ys = int(x) - 2, int(y) + 3, int(ys) - 3
        line = '202020'
    elif a == 76:
        x, y, ys = int(x) - 2, int(y) + 1, int(ys) - 2
        line = '202020'
    elif a == 77:
        x, y, xs = int(x) - 3, int(y) + 1, int(ys) - 5
    elif a == 78:
        x, y, xs, ys = int(x) - 1, int(y) + 3, int(xs) - 6, int(ys) - 8
    elif a == 79:
        x, y, ys = int(x) - 2, int(y) + 2, int(ys) - 1
    elif a == 80:
        x, y, xs, ys = int(x) - 3, int(y) + 2, int(xs) + 5, int(ys) - 1
        shade = 'FFFFFF'
        line = fix_line_iris80(line, lg)
    elif a == 81:
        x, xs, ys = int(x) - 3, int(y) + 3, int(ys) - 7
    elif a == 82:
        x, y, xs, ys = int(x) - 1, int(y) + 3, int(xs) - 2, int(ys) - 3
    elif a == 83:
        x, y, xs, ys = int(x) - 2, int(y) + 2, int(xs) - 4, int(ys) - 8
    elif a == 84:
        x = int(x) - 2
        shade = 'FFF18E'
        opacity = '17'
    elif a == 85:
        x, xs, ys = int(x) - 2, int(xs) - 5, int(ys) - 7
    if a == 86:
        x, y, xs, ys = int(x) - 1, int(y) + 3, int(xs) - 4, int(ys) + 3
    elif a == 87:
        x, y, xs, ys, rotat = int(x) - 1, int(y) - 1, int(xs) - 2, int(ys) + 3, "355"
    elif a == 88:
        x, y, xs, ys = int(x) - 4, int(y) + 5, int(xs) + 2, int(ys) - 2
    
    if b == "oui":
        if a in [1, 5, 9, 15, 61]:
            x = -4
        elif a in [2, 3, 12, 14, 17, 21, 22, 30, 32]:
            x = -3
        elif a in [4, 6, 7, 10, 20, 24, 31, 33]:
            x = -2
        elif a in [8, 19]:
            x = -1
        elif a in [11, 23]:
            x = -5
        elif a in [13]:
            x, y = -4, -2
        elif a in [18]:
            x = 0
        elif a in [27]:
            x = -6

        if a in [21]:
            y = -1

    try:
        return (str(z), str(x), str(y), str(rotat), str(xs), str(ys), opacity, xskew, yskew, base, trim,
            shade, line
        )
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_iris, e))

def fix_r_iris(formulaire: dict, data_gl: dict, lg: str) -> tuple:
    """
    Transcrit l'iris droit GL en GL2 en fonction de l'oeil droit GL.
    Args:
        formulaire: réponses aux questions du site web.
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de l'iris droit GL2 et ses caractéristiques.
    """
    a = data_gl.get("peyes")
    b = formulaire.get("view")
    z = 1
    x, y, rotat = 0, 0, 0
    xs, ys = -12, 20
    xskew, yskew = '0', '0'
    base, trim, line = fix_colors(data_gl.get("ppup2c"), lg)
    base1, trim1, _ = fix_colors(data_gl.get("ppup2c"), lg)
    shade = fix_shade_iris(base, lg)
    opacity = '20'
    
    if a in [1, 11, 12, 13, 18, 19, 21, 22, 31, 62, 64, 65, 66, 70, 74, 75, 76]:
        opacity = '0'
    elif a in [77, 78, 79, 81, 82, 83, 84, 85, 86]:
        opacity = '0'

    if a in [3, 6, 7, 8, 15, 17, 20, 61, 63, 88]:
        z = 11
    elif a in [9, 21, 80]:
        z = 6
    elif a in [67]:
        z = 13
    elif a in [69]:
        z = 20
    elif a in [72, 73]:
        z = 10
    elif a in [84]:
        z = 9
    elif (52 <= a <= 60 or 33 <= a <= 45 or a in [16, 25, 26, 28, 29, 30, 47, 48, 50, 51, 60, 89, 90, 92]):
        z = 0

        try:
            return (str(z), str(x), str(y), str(rotat), str(xs), str(ys), opacity, xskew, yskew, base, trim,
                shade, line
            )
        except Exception as e:
            raise Exception(erreur_fct(lg, fix_r_iris, e))
        
    if a in [23, 32, 52]:
        base = trim = shade = line = 'FFFFFF' 
    elif a == 27:
        base = trim = line = '1E1E1E'
    elif a == 69:
        trim = base1
        base = fix_base_iris69(base1, trim1, lg)
    elif a == 71:
        base = trim1
        trim = base1
        
    if a == 1:
        x, y, xs, ys = -3, -2, -13, 23
        trim = fix_trim_iris1(base, lg)
    elif a == 2:
        x, y, ys, yskew = -2, -3, 16, -2
    elif a in [3, 30]:
        x, rotat, ys = -3, 5, 22
    elif a == 4:
        x, y, xs, ys = -2, 1, -14, 18
    elif a == 5:
        x, ys = -3, 15
    elif a == 6:
        x, y, xs, ys, rotat = -1, -2, -11, 18, 2
    elif a == 7:
        x, y, ys, xskew, rotat = -1, -1, 19, 1, 3
    elif a == 8:
        x, y, ys = -1, -3, 18
    elif a == 9:
        x, xs, ys = -1, -11, 19
    elif a == 11:
        x, ys = -1, 14
    elif a == 12:
        x, xs, ys = 1, -13, 15
    elif a == 13:
        y, xs, ys = -1, -9, 13
    elif a == 14:
        y, xs, ys = -1, -10, 19
    elif a == 15:
        x, y, ys = 2, 1, 15
    elif a == 17:
        x, y, xs, ys = 1, 2, -11, 32
    elif a == 18:
        x, xs, ys = -1, -7, 15
    elif a == 19:
        x, xs, ys = -1, -8, 13
    elif a == 20:
        y, xs, ys = 1, -9, 12
    elif a == 21:
        x, xs, ys = -1, -9, 14
    elif a == 22:
        x, y, xs, ys = -2, -2, -8, 11
    elif a == 24:
        x, y, xs, ys = 1, -1, -12, 16
    elif a == 31:
        x, y, xs, ys = 1, -1, -11, 14
    elif a == 61:
        x, xs, ys = -1, -15, 19
        shade = '80DFFF'
    elif a == 62:
        x, y, xs, ys = int(x) - 3, int(y) + 2, int(xs) + 4, int(ys) - 5
    elif a == 63:
        y, xs, ys = int(y) + 4, int(xs) - 1, int(ys) - 7
    elif a == 64:
        x, y, xs, ys = int(x) - 1, int(y) - 2, int(xs) - 1, int(ys) + 1
    elif a == 65:
        x, y, xs, ys = int(x) - 2, int(y) - 2, int(xs) + 1, int(ys) - 4
    elif a == 66:
        x, y, rotat, xs, ys = int(x) - 1, int(y) - 1, int(rotat) + 10, int(xs) - 5, int(ys) - 3
    elif a == 67:
        x, y, xs, ys = int(x) - 2, int(y) - 2, int(xs) + 2, int(ys) - 3
        shade = '202020'
    elif a == 69:
        x, y, xs, ys = int(x) - 1, int(y) + 2, int(xs) + 2, int(ys) - 8
        shade = '2E2E2E'
    elif a == 70:
        x, y, xs, ys, xskew = int(x) - 3, int(y) + 3, int(xs) + 1, int(ys) - 4, '-1'
    elif a == 71:
        x, y, ys = int(x) - 1, int(y) + 4, int(ys) - 4 
        opacity = '13'
    elif a in [72, 73]:
        x, y, xs, ys = int(x) - 2, int(y) + 4, int(xs) + 1, int(ys) - 1
    elif a == 74:
        x, y, xs, ys, xskew = int(x) - 1, int(y) + 2, int(xs) + 1, int(ys) - 1, '1'
    elif a == 75:
        x, xs, ys = int(x) + 3, int(xs) - 1, int(ys) - 3
        line = '202020'
    elif a == 76:
        x, y, ys = int(x) - 1, int(y) + 1, int(ys) - 3
        line = '202020'
    elif a == 77:
        x, y, ys = int(x) - 1, int(y) + 1, int(ys) - 4
    elif a == 78:
        x, y, xs, ys = int(x) - 2, int(y) + 3, int(xs) + 4, int(ys) - 7
    elif a == 79:
        x, y = int(x) - 1, int(y) + 2
    elif a == 80:
        y, xs, rotat = int(y) + 2, int(xs) - 3, '3'
        shade = 'FFFFFF'
        line = fix_line_iris80(line)
    elif a == 81:
        y, ys = int(y) - 1, int(ys) - 6
    elif a == 82:
        x, y, xs, ys = int(x) - 2, int(y) + 3, int(xs) + 2, int(ys) - 2
    elif a == 83:
        x, y, xs, ys = int(x) - 3, int(y) - 2, int(xs) - 1, int(ys) - 5
    elif a == 84:
        x, xs, ys = int(x) - 1, int(xs) + 1, int(ys) + 1
        shade = 'FFF18E'
        opacity = '17'
    elif a == 85:
        x, y, xs, ys = int(x) - 1, int(y) - 4, int(xs) + 2, int(ys) - 6
    elif a == 86:
        y, xs, ys = int(y) + 3, int(xs) + 1, int(ys) + 4
    elif a == 87:
        x, y, ys, rotat = int(x) - 1, int(y) - 1, int(ys) + 3, "2"
    elif a == 88:
        y, xs, ys = int(y) + 4, int(xs) - 3, int(ys) - 1
    
    if b == "oui":
        if a in [1, 10, 12]:
           xs = -1
        elif a == 2:
            x, xs = -3, -11
        elif a in [3, 19, 27, 30, 61]:
            x = -4
        elif a in [4, 6, 8, 9, 11, 18, 20, 21]:
            x = -3
        elif a in [5, 23, 32]:
            x = -5
        elif a in [7, 24, 31, 33]:
            x = -2
        elif a in [17]:
            x = 0
        elif a in [22]:
            x = -6
            
    try:
        return str(z), str(x), str(y), str(rotat), str(xs), str(ys), opacity, xskew, yskew, base, trim, shade, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_r_iris, e))

def fix_eyes_highlight(formulaire: dict, data_gl: dict, lg: str) -> tuple:
    """
    Transcrit la lumière des yeux GL dans GL2 en fonction des yeux GL.
    Args:
        formulaire: réponses aux questions du site web.
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de la lumière des yeux GL2 et ses caractéristiques.
    """
    (a, _, _, _, _, _, _, _, _, _, _, _, _) = fix_eyes(data_gl, lg)
    b = formulaire.get("highlight")
    x, y, rotat = '0', '0', '0'
    xs, ys = '20', '20'
    xskew, yskew = '0', '0'
    base = 'FFFFFF'

    if b == 'oui':
        if a == 1:
            z, x, y, ys = 1, '-1', '-1', '21'
        elif a == 2:
            z, x, y, ys = 3, '1', '-1', '11'
        elif a == 3:
            z, x, y, xs, ys = 44, '8', '-5', '11', '13'
        elif a == 4:
            z, x, y, ys = 3, '-1', '-1', '18'
        elif a == 5:
            z, x, y, ys = 3, '-2', '-2', '12'
        elif a == 6:
            z, x, y, xs, ys = 6, '-3', '-2', '24', '16'
        elif a == 7:
            z, x, y, ys = 1, '-2', '-2', '17'
        elif a == 8:
            z, x, rotat, xs, ys = 3, '-1', '2', '21', '18'
        elif a == 9:
            z, ys = 1, '17'
        elif a == 10:
            z, x, y, ys = 1, '-1', '1', '19'
        elif a == 11:
            z, y, xs, ys = 3, '-1', '17', '14'
        elif a == 12:
            z, x, y = 3, '1', '-3'
        elif a == 13:
            z, x, y, xs, ys = 3, '-16', '-21', '22', '25'
        elif a == 14:
            z, y, ys = 3, '1', '16'
        elif a in [15, 16]:
            z, x, xs, ys = 1, '-5', '23', '14'
        elif a == 17:
            z, x, rotat, xs, ys = 4, '-3', '345', '25', '21'
        elif a == 18:
            z, x, y, rotat, xs, ys = 4, '1', '-5', '353', '21', '15'
        elif a == 19:
            z, x, y, ys = 3, '-1', '-3', '16'
        elif a == 20:
            z, ys = 3, '17'
        elif a == 21:
            z, y, ys = 3, '-3', '16'
        elif a in [22, 23, 26]:
            z, x, y, ys = 3, '-1', '-7', '16'
        elif a == 24:
            z, x, xs, ys = 3, '-8', '25', '17'
        elif a in [16, 25, 43, 44, 45, 56, 57, 58, 60] or 27 <= a <= 41 or 47 <= a <= 54:
            z = 0
        elif a == 42:
            z, x, xs, ys = 1, '10', '-19', '19'
        elif a == 46:
            z, x, y, xs, ys = 16, '10', '-1', '-20', '21'
        elif a == 55:
            z, x, y, xs, ys = 1, '-4', '-5', '25', '18'
        elif a == 59:
            z, x, y, xs, ys = 1, '-2', '-4', '16', '27'
        elif a == 61:
            z, x, y, xs, ys = 3, '-7', '-5', '27', '25'
        elif a == 62:
            z, x, xs, ys = 1, '-1', '18', '16'
        elif a == 63:
            z, x, y, xs, ys = 4, '-4', '2', '15', '14'
        elif a == 64:
            z, x, y, ys = 4, '-8', '9', '16'
        elif a == 65:
            z, x, y, ys = 4, '10', '8', '12'
        elif a == 66:
            z, x, y, xs, ys = 4, '9', '9', '16', '8'
        elif a == 67:
            z, x, y, xs, ys = 4, '13', '6', '19', '14'
        elif a == 68:
            z, x, xs, ys = 5, '-3', '21', '18'
        elif a == 69:
            z, x, y = 3, '-4', '-3'
        elif a == 70:
            z, y, xs, ys = 3, '1', '21', '16'
        elif a == 71:
            z, x, y, xs, ys = 3, '-9', '-1', '28', '21'
        elif a == 72:
            z, x, y, xs, ys = 3, '-20', '-5', '22', '17'
        elif a == 73:
            z, x, y, xs, ys = 1, '-5', '1', '22', '17'
        elif a == 74:
            z, x, y, xs, ys = 1, '-6', '-1', '23', '18'
        elif a == 75:
            z, x, y, xs, ys = 30, '-5', '4', '26', '-10'
        elif a == 76:
            z, x, y, xs, ys = 30, '-4', '3', '26', '-10'
        elif a == 77:
            z, x, y, xs, ys = 1, '-6', '-1', '22', '19'
        elif a == 78:
            z, x, y, xs, ys = 1, '-4', '-2', '21', '14'
        elif a == 79:
            z, x, y = 43, '-6', '-3'
        elif a == 80:
            z, x, y, xs = 1, '-7', '-1', '23'
        elif a == 81:
            z, x, y, xs, ys = 3, '-4', '-3', '23', '19'
        elif a == 82:
            z, x, y, xs, ys = 3, '-18', '-3', '22', '18'
        elif a == 83:
            z, x, y, xs, ys = 3, '-5', '-5', '21', '18'
        elif a == 84:
            z, x, y, xs = 4, '-4', '-1', '22'
        elif a == 85:
            z, x, y, xs, ys = 3, '-2', '-2', '19', '13'
        elif a == 86:
            z, x, y, rotat, xs = 3, '2', '16', '270', '19'
        elif a == 87:
            z, x, y, xs, ys = 16, '13', '-3', '-21', '21'
        elif a == 88:
            z, x, y, xs = 16, '11', '1', '-20'
        elif a in [89, 90, 91, 92]:
            z = 0
        
    else:
        z = 0

    try:
        return str(z), x, y, rotat, xs, ys, xskew, yskew, base
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_eyes_highlight, e))

def fix_r_eye_highlight(formulaire: dict, data_gl: dict, lg: str) -> tuple:
    """
    Transcrit la lumière de l'oeil droit GL dans GL2 en fonction de l'oeil droit GL.
    Args:
        formulaire: réponses aux questions du site web.
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de la lumière de l'oeil droit GL2 et ses caractéristiques.
    """
    (a, _, _, _, _, _, _, _, _, _, _, _, _) = fix_r_eye(data_gl, lg)
    b = formulaire.get("highlight")
    x, y, rotat = '0', '0', '0'
    xs, ys = '12', '20'
    xskew, yskew = '0', '0'
    base = 'FFFFFF'

    if b == "oui":
        if a == 1:
            z, x, xs = 1, '2', '11'
        elif a == 2:
            z, y, xs, ys = 3, '-1', '13', '11'
        elif a == 3:
            z, x, y, xs, ys = 44, '7', '-5', '9', '13'
        elif a == 4:
            z, x, xs, ys = 3, '2', '15', '17'
        elif a == 5:
            z, xs, ys = 3, '13', '12'
        elif a == 6:
            z, x, xs, ys = 6, '2', '13', '13'
        elif a == 7:
            z, x, xs, ys = 1, '1', '15', '16'
        elif a == 8:
            z, x, rotat, xs, ys = 3, '-1', '359', '19', '17'
        elif a == 9:
            z, xs, ys = 1, '15', '16'
        elif a == 10:
            z, x, y, xs = 1, '1', '1', '12'
        elif a == 11:
            z, x, y, xs, ys = 3, '-3', '-1', '12', '14'
        elif a == 12:
            z, x, y, xs, ys = 3, '-1', '-2', '14', '19'
        elif a == 13:
            z, x, y, rotat, xs, ys = 3, '-15', '-8', '330', '16', '21'
        elif a == 14:
            z, x, y, xs, ys = 3, '1', '1', '13', '15'
        elif a == 15:
            z, y, xs, ys = 1, '1', '16', '12'
        elif a == 17:
            z, x, y, rotat, xs, ys = 4, '3', '-2', '345', '19', '18'
        elif a == 18:
            z, x, y, rotat, xs, ys = 4, '5', '-3', '330', '15', '11'
        elif a == 19:
            z, x, y, xs, ys = 3, '-1', '-2', '12', '14'
        elif a == 20:
            z, x, y, xs, ys = 3, '-1', '1', '13', '15'
        elif a == 21:
            z, x, y, xs, ys = 3, '-1', '-2', '13', '14'
        elif a in [22, 23, 26]:
            z, x, y, xs, ys = 3, '-2', '-6', '13', '14'
        elif a == 24:
            z, x, y, xs, ys = 3, '-4', '2', '17', '13'
        elif a in [16, 25, 43, 44, 45, 56, 57, 58, 60] or 27 <= a <= 41 or 47 <= a <= 54:
            z = 0
        elif a == 42:
            z, y, xs, ys = 1, '1', '18', '17'
        elif a == 46:
            z, x, y, xs, ys = 16, '-1', '-1', '18', '21'
        elif a == 55:
            z, x, y, xs, ys = 1, '2', '-5', '21', '18'
        elif a == 59:
            z, x, y, xs, ys = 1, '5', '-4', '12', '26'
        elif a == 61:
            z, x, y, xs, ys = 3, '-2', '-3', '18', '23'
        elif a == 62:
            z, y, xs, ys = 1, '1', '12', '14'
        elif a == 63:
            z, x, y, xs, ys = 4, '2', '4', '12', '12'
        elif a == 64:
            z, x, y, xs, ys = 4, '-1', '11', '15', '14'
        elif a == 65:
            z, x, y, xs, ys = 4, '7', '7', '14', '10'
        elif a == 66:
            z, x, y, xs, ys = 4, '6', '10', '14', '8'
        elif a == 67:
            z, x, y, xs, ys = 4, '11', '7', '15', '12'
        elif a == 68:
            z, x, xs, ys = 4, '1', '13', '19'
        elif a == 69:
            z, x, y, xs = 3, '2', '-4', '13'
        elif a == 70:
            z, x, xs, ys = 3, '2', '13', '16'
        elif a == 71:
            z, x, xs, ys = 3, '-4', '18', '19'
        elif a == 72:
            z, x, y, xs, ys = 3, '-12', '-5', '15', '16'
        elif a == 73:
            z, x, y, xs, ys = 1, '1', '3', '15', '15'
        elif a == 74:
            z, y, xs, ys = 1, '-1', '15', '17'
        elif a == 75:
            z, x, y, xs, ys = 30, '1', '3', '16', '-11'
        elif a == 76:
            z, y, xs, ys = 30, '3', '16', '-11'
        elif a == 77:
            z, x, xs, ys = 1, '2', '14', '17'
        elif a == 78:
            z, x, y, xs, ys = 1, '-1', '-2', '14', '13'
        elif a == 79:
            z, x, y, xs = 43, '-2', '-1', '12'
        elif a == 80:
            z, x, y, xs = 1, '1', '-1', '15'
        elif a == 81:
            z, x, y, xs, ys = 3, '-6', '-2', '18', '17'
        elif a == 82:
            z, x, y, xs, ys = 3, '-13', '-1', '18', '16'
        elif a == 83:
            z, x, y, xs, ys = 3, '-4', '-3', '17', '15'
        elif a == 84:
            z, x, y, xs, ys = 4, '2', '-2', '16', '17'
        elif a == 85:
            z, y, xs, ys = 3, '-1', '14', '12'
        elif a == 86:
            z, x, y, rotat, xs, ys = 3, '-2', '14', '270', '16', '18'
        elif a == 87:
            z, x, y, xs, ys = 16, '12', '-2', '-14', '19'
        elif a == 88:
            z, x, y, xs = 16, '12', '1', '-12'
        elif a in [89, 90, 91, 92]:
            z = 0

    else:
        z = 0
    
    try:
        return str(z), x, y, rotat, xs, ys, xskew, yskew, base
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_r_eye_highlight, e))

def fix_pupils(type: str, formulaire: dict, data_gl: dict, lg: str) -> tuple:
    """
    Transcrit les pupilles (droites) GL dans GL2.
    Args:
        type: côté de la pupille: "r", "l".
        formulaire: réponses aux questions du site web.
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur des pupilles (droites) GL2 avec caractéristiques.
    """
    a = data_gl.get("ppupi")
    b = data_gl.get("eyes")
    c = formulaire.get("view")
    x, y, rotat = 0, 0, 0
    xs, ys = 20, 20
    xskew, yskew = 0, 0
    if type == "l":
        base, trim, line = base1, _, line1 = fix_colors(data_gl.get("ppup1c"), lg)
    else:
        base, trim, line = base1, _, line1 = fix_colors(data_gl.get("ppup2c"), lg)
    
    if a in [1, 2, 3, 4, 21, 22, 23, 24]:
        z1 = 1
    elif a in [5, 6, 25, 26]:
        z1 = 2
    elif a in [7, 8, 27, 28]:
        z1 = 3
    elif a in [9, 10, 29, 30]:
        z1 = 4
    elif a in [11, 12, 31, 32]:
        z1 = 5
    elif a in [13, 14, 33, 34]:
        z1 = 6
    elif a in [15, 16, 35, 36]:
        z1 = 7
    elif a in [17, 18, 37, 38]:
        z1 = 8
    elif a in [19, 20, 39, 20]:
        z1 = 9
    elif 41 <= a:
        z1 = a

    if 21 <= a <= 40:
        line = choice([base, trim])
    elif a == 42:
        base = 'BE0000'
    elif 49 <= a <= 60:
        line = base1
        base = line1
    elif a == 52:
        base = line = base1

    if type == "l":
        if b == 1:
            y, xs, ys = -1, 17, 19
            if a in [2, 22]:
                xs, ys = 23, 23
            elif a in [3, 23]:
                xs, ys = 4, 28
            elif a in [4, 24]:
                xs, ys = 9, 9
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = 14, 14
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = 23, 24
            elif a > 40:
                xs, ys = 20, 21

            if c == "oui":
                x = -3

        elif b == 2:
            xs, ys = 12, 12
            if a in [2, 22]:
                xs, ys = 16, 16
            elif a in [3, 23]:
                xs, ys = 4, 19
            elif a in [4, 24]:
                xs, ys = 7, 7
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = 11, 11
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = 17, 17
            elif a > 40:
                xs, ys = 14, 14

            if c == "oui":
                x = -3

        elif b in [3, 30]:
            x, xs, ys = 2, 13, 15
            if a in [2, 22]:
                xs, ys = 19, 19
            elif a in [3, 23]:
                xs, ys = 4, 23
            elif a in [4, 24]:
                xs, ys = 7, 8
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = 12, 12
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = 22, 19
            elif a > 40:
                xs, ys = 16, 17

            if c == "oui":
                x = 0

        elif b == 4:
            x, y, xs, ys = 1, 1, 13, 15
            if a in [2, 22]:
                xs, ys = 20, 19
            elif a in [3, 23]:
                xs, ys = 4, 23
            elif a in [4, 24]:
                xs, ys = 7, 8
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = 13, 13
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = 21, 20
            elif a > 40:
                xs, ys = 17, 17

            if c == "oui":
                x = -2

        elif b == 5:
            xs, ys = 14, 14
            if a in [2, 22]:
                xs, ys = 18, 18
            elif a in [3, 23]:
                xs, ys = 4, 20
            elif a in [4, 24]:
                xs, ys = 7, 7
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = 12, 13
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = 19, 19
            elif a > 40:
                xs, ys = 14, 16

            if c == "oui":
                x = -4

        elif b == 6:
            x, xs, ys, rotat = 1, 11, 13, 2
            if a in [2, 22]:
                xs, ys = 16, 16
            elif a in [3, 23]:
                xs, ys = 3, 19
            elif a in [4, 24]:
                xs, ys = 6, 6
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = 11, 10
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = 17, 16
            elif a > 40:
                xs, ys = 14, 14

            if c == "oui":
                x = -1

        elif b == 7:
            x, y, xs, ys = 1, -1, 14, 13
            if a in [2, 22]:
                xs, ys = 19, 18
            elif a in [3, 23]:
                xs, ys = 4, 22
            elif a in [4, 24]:
                xs, ys = 7, 7
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = 12, 11
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = 18, 19
            elif a > 40:
                xs, ys = 16, 16

            if c == "oui":
                x = -1

        elif b == 8:
            x, y, xs, ys = 1, -2, 11, 13
            if a in [2, 22]:
                xs, ys = 15, 17
            elif a in [3, 23]:
                xs, ys, y = 3, 18, -1
            elif a in [4, 24]:
                xs, ys, y = 6, 6, -1
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys, y = 10, 9, -1
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys, y = 18, 17, -1
            elif a > 40:
                xs, ys, y = 15, 14, -1

            if c == "oui":
                x = -1

        elif b == 9:
            x, xs, ys = 1, 12, 13
            if a in [2, 22]:
                xs, ys = 16, 16
            elif a in [3, 23]:
                xs, ys = 3, 20
            elif a in [4, 24]:
                xs, ys = 6, 7
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = 10, 11
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                x, xs, ys = 2, 17, 18
            elif a > 40:
                x, xs, ys = 2, 13, 15

            if c == "oui":
                x = x - 3

        elif b == 10:
            x, y, xs, ys = 1, 1, 14, 15
            if a in [2, 22]:
                xs, ys = 18, 20
            elif a in [3, 23]:
                xs, ys = 4, 23
            elif a in [4, 24]:
                xs, ys = 7, 8
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = 12, 12
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = 20, 20
            elif a > 40:
                xs, ys = 16, 17

            if c == "oui":
                x = -1

        elif b == 11:
            y, xs, ys = 1, 10, 10
            if a in [2, 22]:
                xs, ys = 15, 24
            elif a in [3, 23]:
                xs, ys = 3, 16
            elif a in [4, 24]:
                xs, ys = 6, 6
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                ys = 9
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys, rotat = 15, 14, 10
            elif a > 40:
                xs, ys = 13, 11

            if c == "oui":
                x, y = -4, -1

        elif b == 12:
            y, xs, ys = 1, 13, 13
            if a in [2, 22]:
                xs, ys = 19, 16
            elif a in [3, 23]:
                xs, ys = 4, 20
            elif a in [4, 24]:
                xs, ys = 7, 7
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = 12, 10
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = 21, 18
            elif a > 40:
                xs, ys = 16, 14

            if c == "oui":
                x = -4

        elif b == 13:
            x, y, xs, ys = 1, -1, 11, 12
            if a in [2, 22]:
                xs, ys = 17, 15
            elif a in [3, 23]:
                xs, ys = 4, 18
            elif a in [4, 24]:
                xs, ys = 7, 6
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                ys = 10
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = 18, 16
            elif a > 40:
                xs, ys = 14, 13

            if c == "oui":
                x, y = -4, -2

        elif b == 14:
            x, y, xs, ys = 1, 1, 10, 10
            if a in [2, 22]:
                xs, ys = 13, 12
            elif a in [3, 23]:
                xs, ys = 4, 15
            elif a in [4, 24]:
                xs, ys = 6, 5
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = 9, 8
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = 15, 14
            elif a > 40:
                xs, ys = 12, 11

            if c == "oui":
                x = -3
                  
        elif b == 15:
            x, xs, ys = -1, 14, 14
            if a in [2, 22]:
                xs, ys = 19, 17
            elif a in [3, 23]:
                xs, ys = 5, 20
            elif a in [4, 24]:
                xs, ys = 8, 7
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = 12, 12
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = 21, 18
            elif a > 40:
                xs, ys = 17, 15

            if c == "oui":
                x = -4

        elif b == 17:
            x, y, xs, ys = -2, 1, 15, 15
            if a in [2, 22]:
                xs, ys = 21, 19
            elif a in [3, 23]:
                xs, ys = 5, 23
            elif a in [4, 24]:
                xs, ys = 8, 8
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                ys = 14
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = 22, 20
            elif a > 40:
                xs, ys = 18, 17

            if c == "oui":
                x = -3

        elif b == 18:
            x, y, xs, ys, yskew = 2, -1, 10, 11, -4
            if a in [2, 22]:
                xs, ys = 14, 13
            elif a in [3, 23]:
                xs, ys = 4, 17
            elif a in [4, 24]:
                xs, ys = 6, 6
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = 10, 9
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = 15, 15
            elif a > 40:
                xs, ys = 13, 13

            if c == "oui":
                x = 0

        elif b == 19:
            x, y, xs, ys = 2, -1, 10, 10
            if a in [2, 22]:
                xs, ys = 14, 14
            elif a in [3, 23]:
                xs, ys = 3, 16
            elif a in [4, 24]:
                xs, ys = 6, 6
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = 9, 9
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = 15, 15
            elif a > 40:
                xs, ys = 12, 12

            if c == "oui":
                x = -1

        elif b == 20:
            x, y, xs, ys = 2, 1, 8, 8
            if a in [2, 22]:
                xs, ys = 12, 11
            elif a in [3, 23]:
                xs, ys = 2, 13
            elif a in [4, 24]:
                xs, ys = 4, 5
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = 7, 7
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = 11, 12
            elif a > 40:
                xs, ys = 9, 9

            if c == "oui":
                x = -2

        elif b == 21:
            x, xs, ys = 2, 10, 10
            if a in [2, 22]:
                xs, ys = 13, 12
            elif a in [3, 23]:
                xs, ys = 3, 14
            elif a in [4, 24]:
                xs, ys = 5, 5
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = 9, 8
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = 14, 13
            elif a > 40:
                xs, ys = 12, 11

            if c == "oui":
                x = -3

        elif b == 22:
            x, y, xs, ys = 1, -2, 12, 11
            if a in [2, 22]:
                xs, ys = 13, 11
            elif a in [3, 23]:
                xs, ys = 12, 13
            elif a in [4, 24]:
                xs, ys = 5, 4
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = 9, 7
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = 13, 11
            elif a > 40:
                xs, ys = 11, 10

            if c == "oui":
                x = -3

        elif b == 23:
            x, y, xs, ys = 2, -1, 12, 13
            if a in [2, 22]:
                xs, ys = 16, 17
            elif a in [3, 23]:
                xs, ys = 4, 20
            elif a in [4, 24]:
                xs, ys = 6, 7
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = 11, 11
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = 17, 18
            elif a > 40:
                xs, ys = 15, 15

            if c == "oui":
                x = -3

        elif b == 24:
            x, xs, ys = 2, 10, 12
            if a in [2, 22]:
                xs, ys = 15, 16
            elif a in [3, 23]:
                xs, ys = 3, 18
            elif a in [4, 24]:
                xs, ys = 5, 7
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = 9, 10
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = 15, 17
            elif a > 40:
                xs, ys = 12, 14

            if c == "oui":
                x = -2

        elif b == 27:
            y, xs, ys = 1, -7, 13
            if a in [2, 22]:
                xs, ys = 17, 18
            elif a in [3, 23]:
                xs = 4
            elif a in [4, 24]:
                xs, ys = 7, 7
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = 12, 11
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = 18, 18
            elif a > 40:
                xs, ys = 14, 14

            if c == "oui":
                x = -8

        elif b == 31:
            x, y, xs, ys = -2, -1, 11, 12
            if a in [2, 22]:
                xs, ys = 15, 15
            elif a in [3, 23]:
                xs, ys = 3, 17
            elif a in [4, 24]:
                xs, ys = 5, 6
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = 10, 10
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = 16, 16
            elif a > 40:
                xs, ys = 13, 13

            if c == "oui":
                x = -3

        elif b == 32:
            y, xs, ys = 1, -7, 13
            if a in [2, 22]:
                ys = 14
            elif a in [3, 23]:
                xs, ys = 6, 16
            elif a in [4, 24]:
                xs, ys = 7, 5
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = 13, 9
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = 21, 15
            elif a > 40:
                xs, ys = 17, 17

            if c == "oui":
                x = -2

        elif b == 33:
            x, y, xs, ys = -3, -2, 12, 13
            if a in [2, 22]:
                xs, ys = 17, 17
            elif a in [3, 23]:
                xs, ys = 3, 20
            elif a in [4, 24]:
                xs, ys = 6, 7
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = 11, 12
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = 18, 19
            elif a > 40:
                xs, ys = 15, 15

            if c == "oui":
                x = -5

        elif b == 52:
            y, xs, ys = -2, 16, 10

        elif b == 61:
            xs, ys = 15, 16
            if a in [2, 22]:
                xs, ys = 20, 20
            elif a in [3, 23]:
                xs, ys = 6, 24
            elif a in [4, 24]:
                xs, ys = 8, 9
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = 14, 13
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = 22, 22
            elif a > 40:
                xs, ys = 18, 18

            if c == "oui":
                x = -3
        
    elif type == "r":
        if b == 1:
            x, y, xs, ys = -3, -1, -11, 19
            if a in [2, 22]:
                xs, ys = -15, 23
            elif a in [3, 23]:
                xs, ys = -1, 28
            elif a in [4, 24]:
                xs, ys = 9, 9
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = -11, 14
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = -15, 24
            elif a > 40:
                xs, ys = -12, 21

            if c == "oui":
                x = -4
                xs = xs - 1

        elif b == 2:
            x, xs, ys, yskew = -2, -8, 12, -2
            if a in [2, 22]:
                xs, ys = -12, 16
            elif a in [3, 23]:
                xs, ys = -2, 19
            elif a in [4, 24]:
                xs, ys = -5, 7
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = -7, 11
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = -13, 17
            elif a > 40:
                xs, ys = -13, 20

            if c == "oui":
                x = -4
                xs = xs - 1

        elif b in [3, 30]:
            x, xs, ys = -4, -9, 15
            if a in [2, 22]:
                xs, ys = -13, 19
            elif a in [3, 23]:
                xs, ys = -2, 23
            elif a in [4, 24]:
                xs, ys = -5, 8
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = -9, 12
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = -14, 19
            elif a > 40:
                xs, ys = -11, 17

            if c == "oui":
                x = -5

        elif b == 4:
            x, y, xs, ys = -3, 1, -9, 15
            if a in [2, 22]:
                xs, ys = -14, 19
            elif a in [3, 23]:
                xs, ys = -2, 23
            elif a in [4, 24]:
                xs, ys = -5, 8
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = -9, 13
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = -14, 20
            elif a > 40:
                xs, ys = -12, 17

            if c == "oui":
                x = -4

        elif b == 5:
            x, xs, ys = -3, -9, 14
            if a in [2, 22]:
                xs, ys = -12, 18
            elif a in [3, 23]:
                xs, ys = -2, 20
            elif a in [4, 24]:
                xs, ys = -5, 7
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = -8, 12
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = -12, 19
            elif a > 40:
                xs, ys = -10, 16

            if c == "oui":
                x = -3

        elif b == 6:
            x, xs, ys = -2, -6, 13
            if a in [2, 22]:
                xs, ys = -11, 16
            elif a in [3, 23]:
                xs, ys = -2, 19
            elif a in [4, 24]:
                xs, ys = -5, 6
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = -7, 10
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = -12, 16
            elif a > 40:
                xs, ys = -10, 14

            if c == "oui":
                x = -4

        elif b == 7:
            x, y, xs, ys, rotat = -2, -1, -8, 13, 2
            if a in [2, 22]:
                xs, ys = -12, 19
            elif a in [3, 23]:
                xs, ys = -2, 21
            elif a in [4, 24]:
                xs, ys = -5, 7
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = -8, 11
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = -12, 19
            elif a > 40:
                xs, ys = -10, 16

            if c == "oui":
                x = -3

        elif b == 8:
            x, y, xs, ys = -1, -2, -7, 13
            if a in [2, 22]:
                xs, ys, y = -10, 17, -1
            elif a in [3, 23]:
                xs, ys, y = -1, 28, -1
            elif a in [4, 24]:
                xs, ys, y = -4, 6, 1
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys, y = -7, 9, -1
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys, y = -11, 17, -1
            elif a > 40:
                xs, ys, y = -10, 14, -1

            if c == "oui":
                x = -3

        elif b == 9:
            x, xs, ys = -1, -6, 13
            if a in [2, 22]:
                xs, ys = -10, -16
            elif a in [3, 23]:
                xs, ys = -2, 20
            elif a in [4, 24]:
                xs, ys = -5, 7
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = -7, 11
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = -11, 18
            elif a > 40:
                xs, ys = -9, 15

            if c == "oui":
                x = -3

        elif b == 10:
            y, xs, ys = 1, -10, 15
            if a in [2, 22]:
                xs, ys = -12, 20
            elif a in [3, 23]:
                xs, ys = -2, 23
            elif a in [4, 24]:
                xs, ys = -5, 8
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = -8, 12
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = -13, 20
            elif a > 40:
                xs, ys = -11, 17

            if c == "oui":
                x = -1

        elif b == 11:
            xs, ys = -5, 10
            if a in [2, 22]:
                xs, ys = -9, 14
            elif a in [3, 23]:
                xs, ys = -1, 16
            elif a in [4, 24]:
                xs, ys = -4, 6
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys, y = -6, 9, 1
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys, yskew, y = -8, 14, 9, 1
            elif a > 40:
                xs, ys, yskew, y = -8, 12, 9, 1

            if c == "oui":
                x = -3

        elif b == 12:
            y, xs, ys = 1, -9, 13
            if a in [2, 22]:
                xs, ys = -12, 16
            elif a in [3, 23]:
                xs, ys = -2, 20
            elif a in [4, 24]:
                xs, ys = -5, 7
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = -8, 10,
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = -12, 18
            elif a > 40:
                xs, ys = -10, 15

            if c == "oui":
                x = -2

        elif b == 13:
            y, xs, ys = -1, -7, 12
            if a in [2, 22]:
                xs, ys = -11, 15
            elif a in [3, 23]:
                xs, ys = -2, 18
            elif a in [4, 24]:
                xs, ys = -5, 6
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = -7, 10
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = -12, 16
            elif a > 40:
                xs, ys = -9, 13

            if c == "oui":
                x = -1

        elif b == 14:
            x, y, xs, ys = -1, 1, -6, 10
            if a in [2, 22]:
                xs, ys = -8, 12
            elif a in [3, 23]:
                xs, ys = -1, 14
            elif a in [4, 24]:
                xs, ys = -3, 5
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = -5, 8
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = -9, 13
            elif a > 40:
                xs, x = -7, 0

            if c == "oui":
                x = x - 3

        elif b == 15:
            x, y, xs, ys = 2, 1, -8, 13
            if a in [2, 22]:
                xs, ys = -12, 17
            elif a in [3, 23]:
                xs, ys = -2, 20
            elif a in [4, 24]:
                xs, ys = -5, 7
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = -8, 12
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = -14, 18
            elif a > 40:
                xs, ys = -10, 15

            if c == "oui":
                x = -1

        elif b == 17:
            x, y, xs, ys = 1, 1, -5, 14
            if a in [2, 22]:
                xs, ys = -13, 19
            elif a in [3, 23]:
                xs, ys = -2, 22
            elif a in [4, 24]:
                ys = 7
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = -10, 13
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = -12, 20
            elif a > 40:
                xs, ys = -10, 17

            if c == "oui":
                x = 0

        elif b == 18:
            x, y, xs, ys, yskew = -1, -1, -6, 11, -4
            if a in [2, 22]:
                xs, ys = -8, 13
            elif a in [3, 23]:
                xs, ys = -2, 17
            elif a in [4, 24]:
                xs, ys = -4, 6
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = -6, 9
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = -10, 15
            elif a > 40:
                xs, ys = -8, 12

            if c == "oui":
                x = -3

        elif b == 19:
            x, xs, ys = -1, -5, 11
            if a in [2, 22]:
                xs, ys = -8, 15
            elif a in [3, 23]:
                xs, ys = -1, 17
            elif a in [4, 24]:
                xs, ys = -4, 6
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = -7, 9
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = -9, 15
            elif a > 40:
                xs, ys = -8, 12

            if c == "oui":
                x = -4

        elif b == 20:
            y, xs, ys = 1, -6, 8
            if a in [2, 22]:
                xs, ys = -8, 11
            elif a in [3, 23]:
                xs, ys = -1, 12
            elif a in [4, 24]:
                xs, ys = -3, 5
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = -5, 7
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = -7, 12
            elif a > 40:
                xs, ys = -7, 9

            if c == "oui":
                x = -3

        elif b == 21:
            x, xs, ys = -1, -7, 9
            if a in [2, 22]:
                xs, ys = -10, 12
            elif a in [3, 23]:
                xs, ys = -2, 14
            elif a in [4, 24]:
                xs, ys = -3, 5
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = -6, 8
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = -9, 13
            elif a > 40:
                xs, ys = -7, 11

            if c == "oui":
                x = -4

        elif b == 22:
            x, y, xs, ys = -2, -2, -6, 9
            if a in [2, 22]:
                xs, ys = -8, 11
            elif a in [3, 23]:
                xs, ys = -1, 13
            elif a in [4, 24]:
                xs, ys = -3, 4
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = -6, 7
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = -8, 11
            elif a > 40:
                xs, ys = -7, 10

            if c == "oui":
                x = -7

        elif b == 23:
            x, y, xs, ys = -4, -1, -8, 13
            if a in [2, 22]:
                xs, ys = -12, 17
            elif a in [3, 23]:
                xs, ys = -2, 20
            elif a in [4, 24]:
                xs, ys = -4, 7
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = -8, 11
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = -12, 18
            elif a > 40:
                xs, ys = -10, 15

            if c == "oui":
                x = -9

        elif b == 24:
            xs, ys = -7, 12
            if a in [2, 22]:
                xs, ys = -10, 16
            elif a in [3, 23]:
                xs, ys = -2, 18
            elif a in [4, 24]:
                xs, ys = -4, 7
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                ys = 10
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = -11, 17
            elif a > 40:
                xs, ys = -8, 14

            if c == "oui":
                x = -3

        elif b == 27:
            y, xs, ys = 1, -7, 13
            if a in [2, 22]:
                xs, ys = -12, 17
            elif a in [3, 23]:
                xs, ys = -1, 20
            elif a in [4, 24]:
                xs, ys = -5, 7
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = -8, 11
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = -12, 18
            elif a > 40:
                xs, ys = -8, 14

            if c == "oui":
                x = -4

        elif b == 31:
            x, y, xs, ys = 1, -1, -6, 12
            if a in [2, 22]:
                xs, ys = -10, 15
            elif a in [3, 23]:
                xs, ys = -2, 17
            elif a in [4, 24]:
                xs, ys = -4, 6
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = -6, 10
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = -12, 16
            elif a > 40:
                xs, ys = -9, 13

            if c == "oui":
                x = -2

        elif b == 32:
            x, y, xs, ys = -1, -2, -8, 11
            if a in [2, 22]:
                xs, ys = -13, 14
            elif a in [3, 23]:
                xs, ys = -3, 16
            elif a in [4, 24]:
                xs, ys = 4, 5
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = -8, 9
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = -12, 15
            elif a > 40:
                xs, ys = -10, 13

            if c == "oui":
                x = -6

        elif b == 33:
            x, y, xs, ys = 2, -2, -8, 13
            if a in [2, 22]:
                xs, ys = -13, 17
            elif a in [3, 23]:
                xs, ys = -2, 20
            elif a in [4, 24]:
                xs, ys = -5, 7
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = -9, 11
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = -13, 18
            elif a > 40:
                xs, ys = -12, 15

            if c == "oui":
                x = 0

        elif b == 52:
            x, y, xs, ys = 5, -2, -12, 10

        elif b == 61:
            xs, ys, rotat = -10, 15, 357
            if a in [2, 22]:
                xs, ys = -15, 19
            elif a in [3, 23]:
                xs, ys = -3, 23
            elif a in [4, 24]:
                xs, ys = -5, 8
            elif a in [5, 7, 9, 11, 13, 15, 17, 19, 25, 27, 29, 31, 33, 35, 37, 39]:
                xs, ys = -9, 12
            elif a in [6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 30, 32, 34, 36, 38, 40]:
                xs, ys = -17, 21
            elif a > 40:
                xs, ys = -13, 17

            if c == "oui":
                x = -4

    try:
        return (str(z1), str(x), str(y), str(rotat), str(xs), str(ys), xskew, yskew, base, line)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_pupils, e))
    
def fix_eyebrows_1(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit les sourcils GL dans GL2.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur des sourcils GC avec caractéristiques.
    """
    z1 = z2 = 0
    a = data_gl.get("pbrow")
    x, y, rotat = x_r, y_r, rotat_r ="0", "0", "0"
    xs, ys = xs_r, ys_r = "1", "1"
    main, _, outline = main_r, _, outline_r = fix_colors(data_gl.get("haircolor"), lg)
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

    if a in [2, 17, 32]:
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
        raise Exception(erreur_fct(lg, fix_eyebrows_1, e))

def fix_eyebrows_2(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit le sourcil gauche GL dans GL2.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur des sourcils GL2 et ses caractéristiques.
    """
    (a, x1, y1, rotat1, xs1, ys1, main, outline, _, _, _, _, _, _, 
        _, _) = fix_eyebrows_1(data_gl, lg)

    x, y, rotation = x1, y1, rotat1
    xs = str(int(fix_xs_ys(xs1, lg)) - 3)
    ys = fix_xs_ys(ys1, lg)
    xskew, yskew = '0', '0'
    base, line = main, outline

    if int(a) == 0:
        z = 0
    elif 1 <= int(a) <= 10:
        z = int(a) + 1
    elif int(a) == 11:
        z = 1
    elif 12 <= int(a):
        z = int(a)
    
    try:
        return str(z), x, y, rotation, xs, ys, xskew, yskew, base, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_eyebrows_2, e))

def fix_r_eyebrow_2(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit le sourcil droit GL dans GL2.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur du sourcil droit GL2 et ses caractéristiques.
    """
    (_, _, _, _, _, _, _, _, a, x1, y1, rotat1, xs1, ys1, main, outline
        ) = fix_eyebrows_1(data_gl, lg)
    
    x, y, rotation = str(int(x1) + 3), y1, rotat1
    #print("xs_r_eyebrow_gc:", data_gl.get('xs_r_eyebrow'))
    xs = fix_xs_ys_neg(xs1, lg)
    #print("xs_r_eyebrow_gl2_init:", fix_xs_ys(data_gl.get('xs_r_eyebrow'), lg))
    #print("xs_r_eyebrow_gl2:", xs)
    ys = fix_xs_ys(ys1, lg)
    xskew, yskew = '0', '0'
    base, line = main, outline

    if int(a) == 0:
        z = 0
    elif 1 <= int(a) <= 10:
        z = int(a) + 1
    elif int(a) == 11:
        z = 1
    elif 12 <= int(a):
        z = int(a)
    
    try:
        return str(z), x, y, rotation, xs, ys, xskew, yskew, base, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_r_eyebrow_2, e))

def fix_mouth_1(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit la bouche GL dans GL2.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de la bouche GC avec caractéristiques.
    """
    a = data_gl.get("pmout")
    x, y, rotat = "1", "0", "0"
    xs, ys = "4", "4"
    main = "EC839A"
    sub = "FFFFFF"
    outline = "020202"
    
    if a <= 63 or 65 <= a <= 75:
        z = a
    elif a in [64, 76, 77, 84, 100, 147, 148, 149, 150, 160, 164, 171, 202] or 180 <= a <= 199:
        z = 0
    elif a in [200, 201]:
        z = a + 6
    else:
        z = a - 1

    if a == 44:
        sub = "D5D3E7"
    elif a == 57:
        y, xs, ys = "-1", "17", "16"
    elif a == 71:
        y, xs, ys = "-1", "19", "18"
    elif a == 72:
        sub = "FCDF76"
    elif a == 74:
        sub = "FFF574"
    elif a == 73:
        main = "ECB3AC"
    elif a == 75:
        main = "F27387"
        sub = "3A1D0F"
    elif a == 78:
        main = "460F0F"
    elif a == 80:
        main = "0A050B"
    elif a in [82, 88, 94, 117]:
        main = "#000000"
    elif a == 83:
        xs, ys = "20", "19"
    elif a == 85:
        sub = "A99F95"
    elif a == 95:
        sub = "ECECEC"
    elif a == 101:
        main = "2A2522"
    elif a == 102:
        main = "BB203A"
    elif a == 103:
        main = "B61F38"
        outline = "3C090A"
    elif a == 104:
        main = "E72847"
        outline = "5D0F10"
    elif a == 105:
        main = "F8F6F7"
        sub = "E5F58A"
    elif a == 106:
        main = "FFF9AA"
    elif a == 107:
        main = "421009"
        sub = choice(["B8824D", "7B4A2C"])
    elif a == 108:
        main = "E0B8F4"
    elif a == 109:
        main = "28140A"
        sub = "8D7C68"
    elif a == 110:
        main = "F9EC9E"
        sub = "613C21"
    elif a == 112:
        main = "EE0C4E"
        sub = "F3C89E"
    elif a == 113:
        main = "FFB1E4"
    elif a == 114:
        main = "3A1818"
    elif a == 115:
        main = "512729"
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
    
    try:
        return str(z), x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_mouth_1, e))
    
def fix_mouth_2(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit la bouche GC en GL2.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de la bouche GL2 et ses caractéristiques.
    """
    (a, x1, y1, rotat1, xs1, ys1, main, sub, outline) = fix_mouth_1(data_gl, lg)

    a = int(a)

    x, y, rotation = x1, y1, rotat1
    xs = fix_xs_ys(xs1, lg)
    ys = fix_xs_ys(ys1, lg)
    xskew, yskew = '0', '0'
    base, trim, line = main, sub, outline
    shade = '020202'
    opacity = '20'

    if a in [0, 217, 218, 219, 223, 236]:
        z = 0
    elif 1 <= a <= 47:
        z = a + 1
    elif a == 48:
        z = 1
    elif 49 <= a <= 216:
        z = a
    elif 220 <= a <= 221:
        z = a - 3
    elif a == 221:
        z = choice([40, 53, 0])
    elif a == 223:
        z = choice([42, 46])
    elif a == 224:
        z = choice([14, 54])
    elif a == 225:
        z = choice([10, 52])
    elif a == 226:
        z = 50
    elif a == 227:
        z = 60
    elif a == 228:
        z = choice([18, 47])
    elif a == 229:
        z = 43
    elif a == 230:
        z = 57
    elif a == 231:
        z = 56
    elif a == 232:
        z = choice([40, 61])
    elif a == 233:
        z = choice([23, 68])
    elif a == 234:
        z = 41
    elif a == 235:
        z = 71
    elif a == 237:
        z = 82
    elif a == 238:
        z = 39
    elif a == 239:
        z = 163
    elif a == 240:
        z = choice([117, 118])
    elif 241 <= a:
        z = a - 23

    if a == 72:
        shade = fix_shade_mouth72(base, lg)
    elif a == 102:
        shade = fix_shade_mouth102(base, lg)
    elif 104 <= a <= 107:
        base = sub
        trim = main
    elif a == 114:
        shade = trim
    elif a == 159:
        opacity = '20'
    elif a == 192:
        base = line
    elif a in [194, 195, 199]:
        base = trim
    elif a in [221, 223, 224, 225, 226, 227, 228, 229, 230, 231, 232,
             233, 234, 235, 237, 238, 239, 240]:
        line = "020202"
        base = "EC839A"
        
    try:
        return (str(z), x, y, rotation, xs, ys, xskew, yskew, opacity, base, trim,
            shade, line
        )
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_mouth_2, e))

def fix_nose(data_gl: dict,  lg: str) -> tuple:
    """
    Transcrit le nez GC en GL2.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur du nez GL2 et ses caractéristiques.
    """
    x, y, rotat = "0", "0", "0"
    xs, ys = "1", "1"
    xskew, yskew = '0', '0'
    base, _, _ = fix_skin_colors(data_gl, lg)
    line = "020202"
    accessory = data_gl.get("pacce")

    z = 0

    if accessory in [56, 57, 58, 68]:
        z = 6
        base = "020202"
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
        base = "020202"

    xs, ys = fix_xs_ys(xs, lg), fix_xs_ys(ys, lg)

    try:
        return str(z), x, y, rotat, xs, ys, xskew, yskew, base, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_nose, e))
