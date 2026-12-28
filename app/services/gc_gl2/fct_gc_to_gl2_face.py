### ----------------------------------------------------------------------- ###
                            ### Importations ###
### ----------------------------------------------------------------------- ###

    # Importations de fonctions
from app.services.gc_gl2.fct_fix import fix_xs_ys, fix_xs_ys_neg
from app.services.gc_gl2.fct_fix import fix_trim_iris1, fix_shade_iris
from app.services.gc_gl2.fct_fix import fix_base_iris69, fix_line_iris80
from app.services.gc_gl2.fct_fix import fix_base_iris93, fix_trim_iris123
from app.services.gc_gl2.fct_fix import fix_shade_mouth72, fix_rotation 
from app.services.gc_gl2.fct_fix import fix_shade_mouth102
from app.services import erreur_fct

    # Importation de module externe
from random import choice

### ----------------------------------------------------------------------- ###
                ### Fonctions de convertion du visage ###
### ----------------------------------------------------------------------- ###

def fix_eyes(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Transcrit les yeux GC en GL2.
    Args:
        a: valeur des yeux GC.
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur des yeux GL2 et ses caractéristiques.
    """
    x = data_gc.get('x_eyes')
    y = data_gc.get('y_eyes')
    rotat = data_gc.get('rotat_eyes')
    xs = fix_xs_ys(data_gc.get('xs_eyes'), lg)
    ys = fix_xs_ys(data_gc.get('ys_eyes'), lg)
    xskew, yskew = '0', '0'
    base = trim = line = data_gc.get('sub_eyes')
    opacity = '1'
    scelera = 'FFFFFF'

    if 0 <= int(a) <= 15:
        z = a
    elif int(a) in [16, 28, 29, 47, 60, 95, 98, 102, 106]:
        z = 0
    elif 17 <= int(a) <= 27:
        z = int(a) - 1
    elif int(a) == 30:
        z = 3
    elif int(a) in [31, 32]:
        z = int(a) + 90
    elif int(a) in [34, 35]:
        z = int(a) + 57
    elif int(a) in [33, 36, 52]:
        z = 119
    elif 37 <= int(a) <= 46:
        z = int(a) + 56
    elif int(a) == 48:
        z = 95
    elif 49 <= int(a) <= 51:
        z = int(a) + 54
    elif 53 <= int(a) <= 59:
        z = int(a) + 53
    elif 61 <= int(a) <= 88:
        z = int(a) - 34
    elif int(a) in [89, 90]:
        z = int(a) + 27
    elif int(a) == 91:
        z = 120
    elif int(a) == 92:
        z = 118
    elif int(a) in [93, 94]:
        z = int(a) - 38
    elif int(a) in [96, 97]:
        z = int(a) - 39
    elif int(a) in [99, 100, 101]:
        z = int(a) - 40
    elif int(a) == 103:
        z = 113
    elif 104 <= int(a) <= 119 and int(a) != 106:
        z = int(a) - 42
    elif int(a) == 120:
        z = 114
    elif int(a) == 121:
        z = 78
    elif int(a) == 122:
        z = 115
    elif 123 <= int(a) <= 127:
        z = int(a) - 44
    elif int(a) == 128:
        z = 83
    elif 129 <= int(a) <= 135:
        z = int(a) - 45

    if int(a) in [11, 20, 23]:
        scelera = 'EEEEEE'

    if int(a) == 2:
        y, ys = int(y) + 2, int(ys) + 1
    elif int(a) == 3:
        y, ys = int(y) - 1, int(ys) + 1
    elif int(a) == 4:
        x, y, xs, ys = int(x) + 1, int(y) - 3, int(xs) + 2, int(ys) + 2
    elif int(a) == 5:
        x, y, xs, ys = int(x) + 2, int(y) + 1, int(xs) - 2, int(ys) - 3
    elif int(a) == 6:
        x, y, xs, ys = int(x) - 2, int(y) - 1, int(xs) + 2, int(ys) + 1
    elif int(a) == 7:
        x, xs, ys = int(x) - 1, int(xs) + 2, int(ys) + 2
    elif int(a) == 8:
        y, xs, ys = int(y) + 2, int(xs) + 2, int(ys) + 2
    elif int(a) == 9:
        x, xs, ys = int(x) - 2, int(xs) + 2, int(ys) + 2
    elif int(a) == 10:
        xs, ys = int(xs) + 2, int(ys) + 1
    elif int(a) in [11, 18, 61, 79]:
        x, y, xs, ys = int(x) - 1, int(y) - 3, int(xs) + 2, int(ys) + 2
    elif int(a) in [12, 13, 14, 15, 80]:
        x, y, xs, ys = int(x) - 1, int(y) - 3, int(xs) + 2, int(ys) + 3
    elif int(a) == 17:
        x, y, xs, ys = int(x) - 1, int(y) - 4, int(xs) + 2, int(ys) + 2
    elif int(a) == 19:
        x, y, xs, ys = int(x) - 2, int(y) - 3, int(xs) + 3, int(ys) + 2    
    elif int(a) in [20, 21, 23, 38, 39, 40, 41, 50, 54]:
        y, xs, ys = int(y) - 4, int(xs) + 3, int(ys) + 2
    elif int(a) == 22:
        y, xs, ys = int(y) - 3, int(xs) + 3, int(ys) + 3
    elif int(a) == 24:
        y, xs, ys = int(y) - 4, int(xs) + 3, int(ys) + 3
        scelera = 'D0CBC6'
    elif int(a) == 25:
        x, y, xs, ys = int(x) - 1, int(y) - 4, int(xs) + 3, int(ys) + 2
        scelera = data_gc.get('main_eyes')
    elif int(a) == 26:
        x, y, xs, ys = int(x) - 1, int(y) - 4, int(xs) + 3, int(ys) + 3
        base = trim = '202020'
    elif int(a) == 27:
        x, y, xs, ys = int(x) - 1, int(y) - 4, int(xs) + 3, int(ys) + 3
        scelera = '1E1E1E'
    elif int(a) == 30:
        x, y, xs, ys = int(x) - 3, int(y) + 1, int(xs) + 2, int(ys) + 2
        scelera = '191919'
    elif int(a) in [31, 32]:
        x, y, xs, ys = int(x) - 1, int(y) - 4, int(xs) + 2, int(ys) + 3
    elif int(a) == 33:
        x, y, xs, ys = int(x) - 1, int(y) - 4, int(xs) + 3, int(ys) + 3
        scelera = data_gc.get('sub_eyes')
    elif int(a) in [34, 35, 62, 63, 65, 66]:
        x, y, xs, ys = int(x) - 1, int(y) - 4, int(xs) + 3, int(ys) + 3
    elif int(a) == 36:
        x, y, xs, ys = int(x) - 1, int(y) - 6, int(xs) + 3, int(ys) + 2
    elif int(a) in [37, 55, 59, 68]:
        x, y, xs, ys = int(x) - 1, int(y) - 4, int(xs) + 3, int(ys) + 2
    elif int(a) == 42:
        y, xs, ys = int(y) - 4, int(xs) + 3, int(ys) + 3
        trim = '9FD2FF'
    elif int(a) in [43, 44, 45, 51]:
        y, xs, ys = int(y) - 5, int(xs) + 3, int(ys) + 3
    elif int(a) == 46:
        y, xs, ys = int(y) - 4, int(xs) + 3, int(ys) + 3
    elif int(a) == 48:
        x, y, xs, ys = int(x) + 1, int(y) - 8, int(xs) + 1, min(int(ys) + 17, 40)
        opacity = '20'
    elif int(a) == 49:
        x, y, xs, ys = int(x) - 1, int(y) - 5, int(xs) + 3, int(ys) + 3
    elif int(a) == 52:
        y, xs, ys = int(y) - 6, int(xs) + 2, int(ys) + 3
    elif int(a) == 53:
        x, y, xs, ys = int(x) + 2, int(y) - 2, int(xs) - 6, int(ys) - 6
    elif int(a) == 56:
        y, xs, ys = int(y) - 5, int(xs) + 3, int(ys) + 2
    elif int(a) in [57, 58]:
        x, y, xs, ys = int(x) - 1, int(y) - 5, int(xs) + 3, int(ys) + 2
    elif int(a) == 60:
        x, y, xs, ys = 0, -2, 20, 20
    elif int(a) == 64:
        x, y, xs, ys = int(x) - 1, int(y) - 3, int(xs) + 3, int(ys) + 2
        opacity = '5'
        scelera = 'A898C9'
    elif int(a) == 67:
        x, y, xs, ys = int(x) - 1, int(y) - 4, int(xs) + 3, int(ys) + 3
        scelera = 'DEDEDE'
    elif int(a) == 69:
        x, y, xs, ys = int(x) - 1, int(y) - 4, int(xs) + 3, int(ys) + 2
        base = trim = line = '313131'
        opacity = '2'
    elif int(a) == 70:
        x, y, xs, ys = int(x) - 1, int(y) - 3, int(xs) + 2, int(ys) + 2
        base = '202020'
    elif int(a) == 71:
        x, y, xs, ys = int(x) - 1, int(y) - 3, int(xs) + 3, int(ys) + 3
        base = '202020'
        trim = '4E295E'
    elif int(a) in [72, 73, 74, 75]:
        x, y, xs, ys = int(x) - 1, int(y) - 3, int(xs) + 3, int(ys) + 3
    elif int(a) == 76:
        x, y, xs, ys = int(x) - 1, int(y) - 3, int(xs) + 3, int(ys) + 2
    elif int(a) in [77, 78]:
        x, y, xs, ys = int(x) - 1, int(y) - 2, int(xs) + 2, int(ys) + 3
    elif int(a) == 81:
        x, y, xs, ys = int(x) - 1, int(y) - 3, int(xs) + 2, int(ys) + 2
        scelera = '1F1F1F'
    elif int(a) == 82:
        x, y, xs, ys = int(x) - 1, int(y) - 2, int(xs) + 3, int(ys) + 2
    elif int(a) == 83:
        x, y, xs, ys = int(x) - 1, int(y) - 2, int(xs) + 3, int(ys) + 2
    elif int(a) == 87:
        y, xs, ys = int(y) - 2, int(xs) + 3, int(ys) + 1
    elif int(a) in [84, 85, 86, 88, 89, 90, 91, 92, 93, 94, 96, 97, 99, 
        100, 101, 103, 104, 105, 107, 108, 109, 110, 111, 112, 113, 114, 
        115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 
        128, 129, 130, 131, 132, 133, 134, 135]:
        y, xs, ys = int(y) - 2, int(xs) + 3, int(ys) + 2
    elif int(a) == 94:
        scelera = 'ECECEC'
    elif int(a) == 96:
        scelera = data_gc.get("main_eyes")
        trim = data_gc.get("outline_eyes")
    elif int(a) == 97:
        scelera = data_gc.get('main_skin')
    elif int(a) == 100:
        base = data_gc.get('outline_eyes')
        scelera = 'FFFFFF'
    elif int(a) == 103:
        scelera = data_gc.get('main_skin')
    elif int(a) in [116, 117]:
        base = trim = line = data_gc.get('outline_eyes')
    elif int(a) == 119:
        base = trim = line = data_gc.get('outline_eyes')
        scelera = data_gc.get('main_eyes')
    elif int(a) == 123:
        trim = '0A1258'
    elif int(a) == 124:
        choice = choice(data_gc.get('sub_eyes'), data_gc.get('outline_eyes'))
        base = trim = line = choice
        scelera = data_gc.get('main_eyes')
    elif int(a) == 128:
        scelera = '1D1E1E'
    elif int(a) in [129, 130]:
        scelera = 'FFF0F0'
    elif int(a) == 132:
        scelera = 'ECECEC'

    try:
        return (str(z), str(x), str(y), fix_rotation(str(rotat), lg), str(xs), str(ys), opacity, xskew,
            yskew, base, trim, line, scelera
        )
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_eyes, e))

def fix_r_eye(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Transcrit l'oeil droit GC en GL2.
    Args:
        a: valeur de l'oeil droit GC.
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de l'oeil droit GL2 et ses caractéristiques.
    """
    x = str(int(data_gc.get('x_r_eye')) + 10)
    y = data_gc.get('y_r_eye')
    rotat = data_gc.get('rotat_r_eye')
    xs = min(int(fix_xs_ys(data_gc.get('xs_r_eye'), lg)) - 33, -1)
    ys = fix_xs_ys(data_gc.get('ys_r_eye'), lg)
    xskew, yskew = '0', '0'
    base = trim = line = data_gc.get('sub_r_eye')
    opacity = '1'
    scelera = 'FFFFFF'
    
    if 0 <= int(a) <= 15:
        z = int(a)
    elif int(a) in [16, 28, 29, 47, 60, 95, 98, 102, 106]:
        z = 0
    elif 16 <= int(a) <= 27:
        z = int(a) - 1
    elif int(a) == 30:
        z = 3
    elif int(a) in [31, 32]:
        z = int(a) + 90
    elif int(a) == 33:
        z = 119
    elif int(a) in [34, 35]:
        z = int(a) + 57
    elif int(a) in [36, 52]:
        z = 119
    elif 37 <= int(a) <= 46:
        z = int(a) + 56
    elif int(a) == 48:
        z = 95
    elif 49 <= int(a) <= 51:
        z = int(a) + 54
    elif 61 <= int(a) <= 88:
        z = int(a) - 34
    elif int(a) in [89, 90]:
        z = int(a) + 27
    elif int(a) == 91:
        z = 120
    elif int(a) == 92:
        z = 118
    elif int(a) in [93, 94]:
        z = int(a) - 38
    elif int(a) in [96, 97]:
        z = int(a) - 39
    elif int(a) in [99, 100, 101]:
        z = int(a) - 40
    elif int(a) == 103:
        z = int(a) + 113
    elif 104 <= int(a) <= 119 and int(a) != 106:
        z = int(a) - 42
    elif int(a) == 120:
        z = 114
    elif int(a) == 121:
        z = 78
    elif int(a) == 122:
        z = 115
    elif 123 <= int(a) <= 127:
        z = int(a) - 44
    elif int(a) == 128:
        z = 83
    elif 129 <= int(a) <= 135:
        z = int(a) - 45
    
    if int(a) in [11, 20, 23]:
        scelera = 'EEEEEE'

    if int(a) == 1:
        x, xs = int(x) + 1, int(xs) + 1
    elif int(a) == 2:
        y, ys = int(y) + 2, int(ys) + 1
    elif int(a) == 3:
        y, ys = int(y) - 1, int(ys) + 1
    elif int(a) == 4:
        y, xs, ys = int(y) - 2, int(xs) - 2, int(ys) + 2
    elif int(a) == 5:
        x, y, ys = int(x) - 1, int(y) - 1, int(ys) - 5
    elif int(a) == 6:
        x, y, xs, ys = int(x) + 3, int(y) - 1, int(xs) - 1, int(ys) + 1
    elif int(a) == 7:
        xs, ys = int(xs) - 1, int(ys) + 1
    elif int(a) == 8:
        x, y, xs, ys = int(x) + 2, int(y) + 2, int(xs) - 2, int(ys) + 2
    elif int(a) == 9:
        x, xs, ys = int(x) + 2, int(xs) - 1, int(ys) + 2
    elif int(a) == 10:
        xs, ys =int(xs) - 1, int(ys) + 1
    elif int(a) == 11:
        x, y, xs, ys = int(x) - 1, int(y) - 2, int(xs) - 1, int(ys) + 2
    elif int(a) in [12, 23]:
        y, xs, ys = int(y) - 3, int(xs) - 1, int(ys) + 2
    elif int(a) in [13, 76]:
        y, xs, ys = int(y) - 2, int(xs) - 1, int(ys) + 1
    elif int(a) == 14:
        x, y, xs, ys = int(x) - 2, int(y) - 2, int(xs) + 1, int(ys) + 1
    elif int(a) == 15:
        x, y, ys = int(x) - 1, int(y) - 3, int(ys) + 2
    elif int(a) == 17:
        x, y, xs, ys = int(x) + 1, int(y) - 4, int(xs) - 1, int(ys) + 1
    elif int(a) == 18:
        x, y, xs, ys = int(x) - 2, int(y) - 3, int(xs) - 1, int(ys) + 1
    elif int(a) == 19:
        y, xs, ys = int(y) - 3, int(xs) - 1, int(ys) + 1
    elif int(a) in [20, 21]:
        y, xs, ys = int(y) - 4, int(xs) - 1, int(ys) + 1
    elif int(a) == 22:
        y, xs, ys = int(y) - 4, int(xs) - 1, int(ys) + 2
    elif int(a) == 24:
        y, xs, ys = int(y) - 4, int(xs) - 1, int(ys) + 2
        scelera = 'D0CBC6'
    elif int(a) == 25:
        x, y, ys = int(x) - 2, int(y) - 4, int(ys) + 1
        scelera = data_gc.get('main_r_eye')
    elif int(a) == 26:
        y, ys = int(y) - 4, int(ys) + 2
        base = trim = '202020'
    elif int(a) == 27:
        y, ys = int(y) - 3, int(ys) + 2
        scelera = '1E1E1E'
    elif int(a) == 30:
        x, y, xs, ys = int(x) - 1, int(y) + 2, int(xs) + 1, int(ys) + 1
        scelera = '191919'
    elif int(a) in [31, 32]:
        y = int(y) - 3
    elif int(a) == 33:
        x, y, xs, ys = int(x) + 2, int(y) - 3, int(xs) - 3, int(ys) + 2
    elif int(a) in [34, 103, 113, 118, 120]:
        y, xs, ys = int(y) - 3, int(xs) - 3, int(ys) + 2
    elif int(a) == 35:
        x, y, xs, ys = int(x) + 2, int(y) - 4, int(xs) - 3, int(ys) + 3
    elif int(a) == 36:
        x, y, xs, ys = int(x) + 2, int(y) - 5, int(xs) - 6, int(ys) + 1
    elif int(a) == 37:
        y, xs, ys = int(y) - 3, int(xs) - 4, int(ys) + 1
    elif int(a) == 38:
        x, y, xs, ys = int(x) - 3, int(y) - 3, int(xs) - 4, int(ys) + 1
    elif int(a) == 39:
        x, y, xs, ys = int(x) - 2, int(y) - 4, int(xs) - 4, int(ys) + 2
    elif int(a) == 40:
        x, y, xs, ys = int(x) + 2, int(y) - 4, int(xs) - 4, int(ys) + 2
    elif int(a) == 41:
        x, y, xs, ys = int(x) - 5, int(y) - 4, -int(xs) + 5, int(ys) + 5
    elif int(a) == 42:
        x, y, xs, ys = int(x) + 1, int(y) - 4, int(xs) - 6, int(ys) + 2
        trim = '9FD2FF'
    elif int(a) == 43:
        x, y, xs, ys = int(x) + 1, int(y) - 4, int(xs) - 6, int(ys) + 3
    elif int(a) == 44:
        x, y, xs, ys = int(x) + 1, int(y) - 5, int(xs) - 6, int(ys) + 3
    elif int(a) == 45:
        x, y, xs, ys = int(x) - 3, int(y) - 4, int(xs) - 5, int(ys) + 2
    elif int(a) in [46, 99]:
        y, xs, ys = int(y) - 3, int(xs) - 6, int(ys) + 2
    elif int(a) == 48:
        x, y, xs, ys = int(x) - 2, int(y) - 8, int(xs) - 2, min(int(ys) + 17, 40)
        opacity = '20'
    elif int(a) == 49:
        x, y, xs, ys = int(x) - 3, int(y) - 4, -int(xs) + 2, int(ys) + 1
        scelera = data_gc.get('main_skin')
    elif int(a) == 50:
        x, y, xs, ys = int(x) + 2, int(y) - 4, int(xs) - 6, int(ys) + 2
    elif int(a) == 51:
        x, y, xs, ys = int(x) + 2, int(y) - 5, int(xs) - 5, int(ys) + 2
    elif int(a) == 52:
        x, y, xs, ys = int(x) + 4, int(y) - 6, int(xs) - 7, int(ys) + 2
    elif int(a) == 53:
        x, y, xs, ys = int(x) + 1, int(y) - 2, int(xs) + 5, int(ys) - 9
    elif int(a) == 54:
        x, y, xs, ys = int(x) - 1, int(y) - 4, int(xs) - 6, int(ys) + 1
    elif int(a) == 55:
        x, y, xs, ys = int(x) + 1, int(y) - 4, int(xs) - 5, int(ys) + 1
    elif int(a) == 56:
        x, y, xs, ys = int(x) - 1, int(y) - 5, int(xs) - 2, int(ys) + 1
    elif int(a) == 57:
        y, xs, ys = int(y) - 5, int(xs) - 2, int(ys) + 1
    elif int(a) == 58:
        x, y, xs, ys = int(x) + 1, int(y) - 5, int(xs) - 2, int(ys) + 2
    elif int(a) == 59:
        x, y, xs, ys = int(x) + 3, int(y) - 4, int(xs) - 5, int(ys) + 2
    elif int(a) == 60:
        x, y, xs, ys = 0, -1, -13, 16
    elif int(a) == 61:
        y, xs = int(y) - 2, int(xs) - 2
    elif int(a) == 62:
        y, xs, ys = int(y) - 4, int(xs) - 3, int(ys) + 2
    elif int(a) == 63:
        x, y, xs, ys = int(x) + 2, int(y) - 4, int(xs) - 1, int(ys) + 2
    elif int(a) == 64:
        y, xs, ys = int(y) - 2, int(xs) - 1, int(ys) + 1
        opacity = '5'
        scelera = 'A898C9'
    elif int(a) == 65:
        y, xs, ys = int(y) - 4, int(xs) - 1, int(ys) + 3
    elif int(a) == 66:
        x, y, xs, ys = int(x) + 2, int(y) - 3, int(xs) - 3, int(ys) + 1
    elif int(a) == 67:
        x, y, xs, ys = int(x) + 2, int(y) - 4, int(xs) - 3, int(ys) + 1
        scelera = 'DEDEDE'
    elif int(a) in [68, 122]:
        x, y, xs, ys = int(x) + 1, int(y) - 3, int(xs) - 3, int(ys) + 1
    elif int(a) == 69:
        x, y, xs, ys = int(x) - 1, int(y) - 3, int(xs) - 1, int(ys) + 1
        base = trim = line = '313131'
        opacity = '2'
    elif int(a) == 70: 
        x, y, xs, ys, xskew = int(x) + 2, int(y) - 3, int(xs) - 2, int(ys) + 2, '-1'
        base = '202020'
    elif int(a) in [71, 97, 123]:
        x, y, xs, ys = int(x) - 1, int(y) - 3, int(xs) - 3, int(ys) + 2
    elif int(a) == 71:
        base, trim = '202020', '4E295E'
    elif int(a) == 72:
        y, xs, ys = int(y) - 3, int(xs) - 3, int(ys) + 2
    elif int(a) in [73, 101]:
        x, y, xs, ys = int(x) + 1, int(y) - 3, int(xs) - 3, int(ys) + 2
    elif int(a) in [74, 79, 129]:
        x, y, xs, ys = int(x) - 1, int(y) - 3, int(xs) - 1, int(ys) + 2
    elif int(a) == 75:
        y, xs, ys = int(y) - 1, int(xs) - 2, int(ys) + 1
    elif int(a) in [77, 110]:
        y, xs, ys = int(y) - 2, int(xs) - 3, int(ys) + 2
    elif int(a) == 78:
        y, xs, ys = int(y) - 2, int(xs) - 2, int(ys) + 2
    elif int(a) == 80:
        x, y, xs, ys = int(x) + 1, int(y) - 3, int(xs) - 2, int(ys) + 1
    elif int(a) == 81:
        x, y, xs, yskew = int(x) - 4, int(y) - 1, int(xs) - 1, '-2'
        scelera = '1F1F1F'
    elif int(a) == 82:
        y, xs, ys, yskew = int(y) - 1, int(xs) - 2, int(ys) + 1, "-1"
    elif int(a) in [83, 87]:
        y, xs, ys = int(y) - 2, int(xs) - 2, int(ys) + 1
    elif int(a) == 84:
        x, y, xs, ys = int(x) + 1, int(y) - 2, int(xs) - 2, int(ys) + 1
    elif int(a) == 85:
        x, y, xs, ys = int(x) + 2, int(y) + 2, int(xs) - 1, int(ys) + 1
    elif int(a) == 86:
        x, y, ys = int(x) - 1, int(y) - 2, int(ys) + 1
    elif int(a) == 88:
        x, y, xs, ys = int(x) + 1, int(y) - 2, int(xs) - 3, int(ys) + 1
    elif int(a) == 89:
       x, y, xs, yskew = int(x) - 1, int(y) - 3, int(xs) + 31, "2"
    elif int(a) == 90:
        x, y, xs = int(x) - 1, int(y) - 2, int(xs) + 31
    elif int(a) == 91:
        x, y, xs, ys = int(x) + 1, int(y) - 2, int(xs) - 5, int(ys) + 1
    elif int(a) == 92:
        y, xs, ys = int(y) - 3, int(xs) - 5, int(ys) + 2
    elif int(a) == 93:
        x, y, xs, ys = int(x) + 2, int(y) - 3, int(xs) - 4, int(ys) + 2
    elif int(a) == 94:
        x, y, xs, ys = int(x) + 1, int(y) - 3, int(xs) - 6, int(ys) + 2
        scelera = 'ECECEC'
    elif int(a) == 96:
        x, y, xs, ys = int(x) - 2, int(y) - 3, int(xs) - 3, int(ys) + 2
        scelera = data_gc.get("main_r_eye")
        trim = data_gc.get("outline_r_eye")
    elif int(a) == 97:
        scelera = data_gc.get('main_skin')
    elif int(a) in [100, 108, 109]:
        y, xs, ys = int(y) - 3, int(xs) - 4, int(ys) + 2
    elif int(a) == 100:
        base = data_gc.get('outline_r_eye')
        scelera = 'FFFFFF'
    elif int(a) == 103:
        scelera = data_gc.get('main_skin')
    elif int(a) == 104:
        x, y, ys = int(x) + 2, int(y) - 3, int(ys) + 2
    elif int(a) in [105, 107, 121]:
        x, y, xs, ys = int(x) + 1, int(y) - 3, int(xs) - 2, int(ys) + 2
    elif int(a) == 111:
        x, y, xs, ys = int(x) - 2, int(y) - 2, int(xs) - 4, int(ys) + 2
    elif int(a) == 112:
        x, y, xs, ys = int(x) - 1, int(y) - 3, int(xs) - 4, int(ys) + 2
    elif int(a) == 114:
        x, y, xs, ys = int(x) - 4, int(y) - 3, int(xs) - 3, int(ys) + 2
    elif int(a) == 115:
        x, y, xs, ys = int(x) - 3, int(y) - 3, int(xs) - 2, int(ys) + 2
    elif int(a) == 116:
        x, y, xs, ys = int(x) - 3, int(y) - 3, int(xs) - 4, int(ys) + 2
        base = trim = line = data_gc.get('outline_r_eye')
    elif int(a) == 117:
        x, y, xs, ys = int(x) - 2, int(y) - 3, int(xs) - 4, int(ys) + 2
        base = trim = line = data_gc.get('outline_r_eye')
    elif int(a) == 119:
        x, y, xs, ys = int(x) + 1, int(y) - 3, int(xs) - 4, int(ys) + 2
        base = trim = line = data_gc.get('outline_r_eye')
        scelera = data_gc.get('main_r_eye')
    elif int(a) == 123:
        trim = '0A1258'
    elif int(a) == 124:
        x, y, xs, ys = int(x) - 1, int(y) - 3, int(xs) - 7, int(ys) + 2
        choice = choice(data_gc.get('sub_r_eye'), data_gc.get('outline_r_eye'))
        base = trim = line = choice
        scelera = data_gc.get('main_r_eye')
    elif int(a) == 125:
        x, y, xs, ys = int(x) - 1, int(y) - 3, int(xs) - 2, int(ys) + 2
    elif int(a) == 126:
        x, y, xs, ys = int(x) - 3, int(y) - 2, int(xs) - 3, int(ys) + 2
    elif int(a) in [127, 128, 132]:
        x, y, xs, ys = int(x) + 2, int(y) - 2, int(xs) - 2, int(ys) + 2
    elif int(a) == 128:
        scelera = '1D1E1E'
    elif int(a) in [129, 130]:
        scelera = 'FFF0F0'
    elif int(a) in [130, 133, 134]:
        x, y, xs, ys = int(x) + 3, int(y) - 2, int(xs) - 3, int(ys) + 2
    elif int(a) == 131:
        x, y, xs, ys = int(x) - 4, int(y) - 2, int(xs) - 3, int(ys) + 2
    elif int(a) == 132:
        scelera = 'ECECEC'
    elif int(a) == 135:
        x, y, xs, ys = int(x) - 5, int(y) - 2, int(xs) - 2, int(ys) + 2

    rotation = fix_rotation(rotat, lg)

    try:
        return (str(z), str(x), str(y), rotation, str(xs), str(ys), opacity, xskew,
            yskew, base, trim, line, scelera
        )
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_r_eye, e))

def fix_iris(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Transcrit l'iris GC en GL2 en fonction des yeux GC.
    Args:
        a: valeur des yeux GC.
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de l'iris GL2 et ses caractéristiques.
    """
    (eyes, x_eyes, y_eyes, rotat_eyes, xs_eyes, ys_eyes, opacity_eyes,
        xskew_eyes, yskew_eyes, base_eyes, trim_eyes, line_eyes, scelera_eyes
    ) = fix_eyes(data_gc.get('eyes'), data_gc, lg)

    a = int(a)
    #print("Valeur des yeux GC:", a)
    b = int(data_gc.get('eyes_view'))
    z = 1
    x, y, rotat = x_eyes, y_eyes, rotat_eyes
    #print("Coordonnées des yeux initiales:", x, y)
    xs, ys = str(int(xs_eyes) - 1), ys_eyes
    xskew, yskew = '0', '0'
    trim = base = data_gc.get('main_eyes')
    line = data_gc.get('outline_eyes')
    shade = fix_shade_iris(base, lg)
    opacity = '20'

    if a in [1, 11, 12, 13, 18, 19, 21, 22, 31, 62, 64, 65, 66, 70, 74, 75, 76,
             77, 78, 79, 81, 82, 83, 84, 85, 86, 101, 104, 105, 107, 108, 109,
             110, 112, 113, 114, 115, 117, 118, 121, 123, 125, 126, 127, 128,
             129, 130, 131, 132, 133, 134, 135]:
        opacity = '0'

    if a in [3, 6, 7, 8, 15, 17, 20, 61, 63, 88, 97]:
        z = 11
    elif a in [9, 21, 80, 93]:
        z = 6
    elif a in [67]:
        z = 13
    elif a in [69, 116]:
        z = 20
    elif a in [72, 73]:
        z = 10
    elif a in [84]:
        z = 9
    elif a in [111]:
        z = 14
    elif a in [71, 117]:
        z = 19
    elif a in [131]:
        z = 21
    elif (53 <= a <= 60 or 33 <= a <= 45 
        or a in [16, 25, 26, 28, 29, 30, 47, 48, 50, 51, 60, 89, 90, 92, 93, 
                 95, 96, 98, 99, 100, 102, 103, 106, 119, 120, 122, 124]):
        z = 0

        try:
            return (str(z), str(x), str(y), str(rotat), str(xs), str(ys), opacity, xskew, yskew, base, trim,
                shade, line
            )
        except Exception as e:
            raise Exception(erreur_fct(lg, fix_iris, e))


    if a in [23, 32, 52]:
        base = trim = shade = line = 'FFFFFF' 
    elif a == 69:
        trim = data_gc.get('main_eyes')
        base = fix_base_iris69(trim, data_gc.get('sub_eyes'), lg)
    elif a in [116, 117, 71]:
        base = data_gc.get('sub_eyes')
        trim = data_gc.get('main_eyes')


    if b == 1:
        if a == 1:
            y, xs, ys = int(y) - 2, int(xs) - 1, int(ys) + 2
            trim = fix_trim_iris1(base, lg)
        elif a == 2:
            x, y, xs, ys = int(x) - 1, int(y) - 3, int(xs) - 1, int(ys) - 5
        elif a == 3:
            y, rotat, xs, ys = int(y) + 1, int(rotat) - 9, int(xs) - 2, int(ys) + 1
        elif a == 4:
            x, y, xs, ys = int(x) - 1, int(y) + 2, int(xs) - 1, int(ys) - 2
        elif a == 5:
            x, y, xs, ys = int(x) - 1, int(y) - 1, int(xs) - 2, int(ys) - 5
        elif a == 6:
            x, rotat, xs, ys = int(x) + 3, int(rotat) - 5, int(xs) - 5, int(ys) - 3
        elif a == 7:
            x, y, xs, ys = int(x) + 1, int(y) - 1, int(xs) - 2, int(ys) - 3
        elif a == 8:
            x, y, xs, ys = int(x) - 1, int(y) - 2, int(xs) - 2, int(ys) - 5
        elif a == 9:
            x, y, xs, ys = int(x) + 2, int(y) - 1, int(xs) - 4, int(ys) - 3
        elif a == 10:
            xs, ys = int(xs) - 3, int(ys) - 1
        elif a == 11:
            x, y, xs, ys = int(x) + 1, int(y) + 3, int(xs) - 7, int(ys) - 12
        elif a == 12:
            y, xs, ys = int(y) + 3, int(xs) - 2, int(ys) - 6
        elif a == 13:
            x, y, xs, ys = int(x) - 1, int(y) + 1, int(xs) - 6, int(ys) - 8
        elif a == 14:
            x, y, xs, ys = int(x) - 1, int(y) + 3, int(xs) - 2, int(ys) - 2
        elif a == 15:
            x, y, xs, ys = int(x) - 3, int(y) + 4, int(xs) + 2, int(ys) - 5
        elif a == 17:
            x, y, xs, ys = int(x) - 2, int(y) + 1, int(xs) - 1, int(ys) + 6
        elif a == 18:
            x, y, xs, ys = int(x) - 2, int(y) - 2, int(xs) - 6, int(ys) - 3
        elif a == 19:
            x, y, xs, ys = int(x) + 1, int(y) - 2, int(xs) - 9, int(ys) - 8
        elif a == 20:
            y, xs, ys = int(y) + 4, int(xs) - 8, int(ys) - 8
        elif a == 21:
            x, y, xs, ys = int(x) + 1, int(y) + 2, int(xs) - 6, int(ys) - 7
        elif a == 22:
            xs, ys = int(xs) - 9, int(ys) - 11
        elif a in [23, 52]:
            x, y, xs, ys = 0, 0, 20, 20
        elif a == 24:
            x, y, xs, ys = int(x) - 1, int(y) + 2, int(xs) - 4, int(ys) - 5
        elif a == 27:
            x, y, xs, ys = 0, 0, 20, 20
            base = trim = line = '1E1E1E'
        elif a == 30:
            y, rotat, xs, ys = int(y) + 1, int(rotat) + 350, int(xs) - 2, int(ys) + 1
        elif a == 31:
            x, y, xs, ys = int(x) - 3, int(y) + 5, int(xs) - 4, int(ys) - 9
        elif a == 32:
            x, y, xs, ys = 0, 0, 20, 20
            base = trim = line = 'FFFFFF'
        elif a == 60:
            x, y, xs, ys = int(x) - 1, int(y) - 1, int(xs) - 3, int(ys) - 4 
        elif a == 61:
            x, y, xs, ys = int(x) - 3, int(y) + 2, int(xs) + 2, int(ys) + 1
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
        elif a == 86:
            x, y, xs, ys = int(x) - 1, int(y) + 3, int(xs) - 4, int(ys) + 3
        elif a == 87:
            x, y, xs, ys, rotat = int(x) - 1, int(y) - 1, int(xs) - 2, int(ys) + 3, "355"
        elif a == 88:
            x, y, xs, ys = int(x) - 4, int(y) + 5, int(xs) + 2, int(ys) - 2
        elif a == 91:
            x, y, xs, ys = int(x) + 2, int(y) + 1, int(xs) - 17, int(ys) - 17
            base = trim = line = data_gc.get('sub_eyes')
        elif a == 93:
            x, y, xs, ys = int(x) + 1, int(y) + 2, int(xs) - 2, int(ys) - 1
            base = fix_base_iris93(data_gc.get('main_eyes'), lg)
            shade = '020202'
        elif a == 97:
            y, xs, ys = int(y) - 3, int(xs) - 4, int(ys) - 4
        elif a == 100:
            y, xs, ys = int(y) + 3, int(xs) - 3, int(ys) - 2
            base = trim = line = shade = data_gc.get('main_skin')
        elif a == 101:
            x, xs, ys = int(x) - 1, int(xs) - 14, int(ys) - 12
        elif a == 104:
            x, xs, ys = int(x) + 2, int(xs) - 4, int(ys) - 3
        elif a == 105:
            y, xs, ys = int(y) + 2, int(xs) - 2, int(ys) - 4
        elif a == 107:
            x, y, xs, ys = int(x) - 1, int(y) + 2, int(xs) - 1, int(ys) - 4
        elif a == 108:
            x, y, xs, ys = int(x) - 1, int(y) + 3, int(xs) - 2, int(ys) - 8
        elif a == 109:
            x, y, xs, ys = int(x) - 4, int(y) + 3, int(xs) + 3, int(ys) - 8
        elif a == 110:
            x, y, xs, ys = int(x) - 3, int(y) + 1, int(xs) - 2, int(ys) - 8
        elif a == 111:
            x, y, xs, ys = int(x) - 2, int(y) + 3, int(xs) - 5, int(ys) - 10
            shade = line
        elif a == 112:
            x, y, xs = int(x) - 2, int(y) + 1, int(xs) - 2
        elif a == 113:
            x, y, ys = int(x) - 1, int(y) + 1, int(ys) - 4
        elif a == 114:
            x, y, xs, ys = int(x) - 4, int(y) + 2, int(xs) - 3, int(ys) + 3
        elif a == 115:
            x, y, xs, ys = int(x) + 11, int(y) + 6, int(xs) - 3, int(ys) - 9
            line = trim
        elif a == 116:
            x, y, xs, ys = int(x) + 1, int(y) + 1, int(xs) - 4, int(ys) - 7
            shade = '4D7383'
            line = '332424'
        elif a == 117:
            y, xs, ys = int(y) + 1, int(xs) - 2, int(ys) - 3
            line = '3C2439'
        elif a == 118:
            x, y, xs = int(x) - 1, int(y) - 1, int(xs) - 3
        elif a == 119:
            x, y, xs, ys = 0, 0, 20, 20
            base = trim = line = scelera_eyes
        elif a == 121:
            x, xs, ys = int(x) + 3, int(xs) - 3, int(ys) - 4
        elif a == 123:
            x, y, xs, ys = int(x) - 2, int(y) + 5, int(xs) - 2, int(ys) - 3
            trim = fix_trim_iris123(base, lg)
        elif a == 125:
            x, y, xs, ys = int(x) - 4, int(y) + 2, int(xs) - 4, int(ys) + 8
        elif a == 126:
            x, y, xs, ys = int(x) + 1, int(y) + 4, int(xs) - 3, int(ys) - 6
        elif a in [127, 128]:
            y, xs, ys = int(y) + 2, int(xs) + 1, int(ys) - 8
        elif a == 129:
            x, y, xs, ys = int(x) + 1, int(y) - 2, int(xs) - 1, int(ys) - 5
        elif a == 130:
            x, y, ys = int(x) - 1, int(y) + 5, int(ys) - 4
        elif a == 131:
            x, y, xs, ys = int(x) - 4, int(y) + 3, int(xs) - 1, int(ys) - 2
        elif a == 132:
            x, y, xs, ys, rotat = int(x) + 3, int(y) - 3, int(xs) - 1, int(ys) - 2, '346'
        elif a == 133:
            x, xs, ys = int(x) + 2, int(xs) - 1, int(ys) - 4
        elif a == 134:
            y, xs, ys, rotat = int(y) + 6, int(xs) - 3, int(ys) - 5, '345'
        elif a == 135:
            x, y, ys = int(x) - 2, int(y) + 7, int(ys) - 8

    elif b == 2:
        if a == 1:
            x, y, xs, ys = int(x) - 2, int(y) - 2, int(xs) - 1, int(ys) + 2
            trim = fix_trim_iris1(base, lg)
        elif a == 2:
            x, y, xs, ys = int(x) - 5, int(y) - 3, int(xs) - 1, int(ys) - 5
        elif a == 3:
            x, y, rotat, xs, ys = int(x) - 2, int(y) + 1, int(rotat) - 9, int(xs) - 2, int(ys) + 1
        elif a == 4:
            x, y, xs, ys = int(x) - 4, int(y) + 2, int(xs) - 1, int(ys) - 2
        elif a == 5:
            x, y, xs, ys = int(x) - 5, int(y) - 1, int(xs) - 2, int(ys) - 5
        elif a == 6:
            x, rotat, xs, ys = int(x) + 1, int(rotat) - 5, int(xs) - 5, int(ys) - 3
        elif a == 7:
            x, y, xs, ys = int(x) - 2, int(y) - 1, int(xs) - 2, int(ys) - 2
        elif a == 8:
            x, y, xs, ys = int(x) - 3, int(y) - 2, int(xs) - 2, int(ys) - 5
        elif a == 9:
            y, xs, ys = int(y) - 1, int(xs) - 4, int(ys) - 3
        elif a == 10:
            x, xs, ys = int(x) - 2, int(xs) - 3, int(ys) - 1
        elif a == 11:
            x, y, xs, ys = int(x) - 4, int(y) - 1, int(xs) - 7, int(ys) - 12
        elif a == 12:
            x, y, xs, ys = int(x) - 3, int(y) + 3, int(xs) - 2, int(ys) - 6
        elif a == 13:
            x, xs, ys = int(x) - 4, int(xs) - 6, int(ys) - 8
        elif a == 14:
            x, y, xs, ys = int(x) - 5, int(y) + 3, int(xs) - 2, int(ys) - 2
        elif a == 15:
            x, y, xs, ys = int(x) - 6, int(y) + 4, int(xs) + 2, int(ys) - 5
        elif a == 17:
            x, y, xs, ys = int(x) - 5, int(y) + 3, int(xs) - 2, int(ys) + 13
        elif a == 18:
            x, y, xs, ys = int(x) - 7, int(y) - 2, int(xs) - 6, int(ys) - 3
        elif a == 19:
            x, y, xs, ys = int(x) - 4, int(y) - 2, int(xs) - 9, int(ys) - 8
        elif a == 20:
            x, y, xs, ys = int(x) - 4, int(y) + 4, int(xs) - 8, int(ys) - 8
        elif a == 21:
            x, y, xs, ys = int(x) - 3, int(y) + 2, int(xs) - 6, int(ys) - 7
        elif a == 22:
            x, y, xs, ys = int(x) - 4, int(y) + 4, int(xs) - 8, int(ys) - 8
        elif a in [23, 52]:
            x, y, xs, ys = 0, 0, 20, 20
        elif a == 24:
            x, y, xs, ys = int(x) - 5, int(y) + 2, int(xs) - 4, int(ys) - 5
        elif a == 27:
            x, y, xs, ys = 0, 0, 20, 20
            base = trim = line = '1E1E1E'
        elif a == 30:
            x, rotat, xs, ys = int(x) - 2, int(rotat) + 350, int(xs) - 2, int(ys) + 1
        elif a == 31:
            x, y, xs, ys = int(x) - 4, int(y) + 5, int(xs) - 4, int(ys) - 9
        elif a == 32:
            x, y, xs, ys = -1, 0, 20, 20
            base = trim = line = 'FFFFFF'
        elif a == 60:
            x, y, xs, ys = int(x) - 1, int(y) - 1, int(xs) - 3, int(ys) - 4 
        elif a == 61:
            x, y, xs, ys = int(x) - 5, int(y) + 2, int(xs) + 2, int(ys) + 1
            shade = '80DFFF'
        elif a == 62:
            x, y, xs, ys = int(x) - 2, int(y) + 2, int(xs) - 4, int(ys) - 6
        elif a == 63:
            x, y, ys = int(x) - 6, int(y) + 4, int(ys) - 7
        elif a == 64:
            x, y, xs, ys = int(x) - 6, int(y) - 2, int(xs) + 2, int(ys) + 1
        elif a == 65:
            x, y, xs, ys = int(x) - 5, int(y) - 2, int(xs) + 1, int(ys) - 4
        elif a == 66:
            x, y, xs, ys = int(x) - 3, int(y) - 2, int(xs) - 5, int(ys) - 3
        elif a == 67:
            x, y, xs, ys = int(x) - 5, int(y) - 5, int(xs) - 1, int(ys) - 2
            shade = '202020'
        elif a == 68:
            x, y, ys = int(x) - 2, int(y) + 1, int(ys) + 1
        elif a == 69:
            x, y, xs, ys = int(x) - 4, int(y) - 2, int(xs) - 3, int(ys) - 7
            shade = '2E2E2E'
        elif a == 70:
            x, y, xs, ys, xskew = int(x) - 3, int(y) + 3, int(xs) - 3, int(ys) - 3, '1'
        elif a == 71:
            x, y, xs, ys = int(x) - 4, int(y) + 4, int(xs) - 1, int(ys) - 4
            opacity = '13'
        elif a == 72:
            x, y, xs, ys = int(x) - 3, int(y) + 4, int(xs) - 1, int(ys) - 1
        elif a == 73:
            x, y, ys = int(x) - 4, int(y) + 4, int(ys) - 1
        elif a == 74:
            x, y, xs, ys, xskew = int(x) - 4, int(y) - 2, int(xs) - 1, int(ys) - 1, '1'
        elif a == 75:
            x, y, ys = int(x) - 5, int(y) + 3, int(ys) - 3
            line = '202020'
        elif a == 76:
            x, y, ys = int(x) - 5, int(y) + 1, int(ys) - 2
            line = '202020'
        elif a == 77:
            x, y, xs = int(x) - 5, int(y) + 1, int(ys) - 5
        elif a == 78:
            x, y, xs, ys = int(x) - 5, int(y) + 3, int(xs) - 6, int(ys) - 8
        elif a == 79:
            x, y, ys = int(x) - 4, int(y) + 2, int(ys) - 1
        elif a == 80:
            x, y, xs, ys = int(x) - 5, int(y) + 2, int(xs) + 5, int(ys) - 1
            shade = 'FFFFFF'
            line = fix_line_iris80(line, lg)
        elif a == 81:
            x, xs, ys = int(x) - 3, int(y) + 1, int(ys) - 7
        elif a == 82:
            x, y, xs, ys = int(x) - 3, int(y) + 3, int(xs) - 2, int(ys) - 3
        elif a == 83:
            x, y, xs, ys = int(x) - 5, int(y) + 2, int(xs) - 4, int(ys) - 8
        elif a == 84:
            x = int(x) - 4
            shade = 'FFF18E'
            opacity = '17'
        elif a == 85:
            x, xs, ys = int(x) - 4, int(xs) - 5, int(ys) - 7
        elif a == 86:
            x, y, xs, ys = int(x) - 4, int(y) + 3, int(xs) - 4, int(ys) + 3
        elif a == 87:
            x, y, xs, ys, rotat = int(x) - 3, int(y) - 1, int(xs) - 2, int(ys) + 3, "355"
        elif a == 88:
            x, y, xs, ys = int(x) - 5, int(y) + 5, int(xs) + 2, int(ys) - 2
        elif a == 91:
            x, y, xs, ys = int(x) + 2, int(y) + 1, int(xs) - 17, int(ys) - 17
            base = trim = line = data_gc.get('sub_eyes')
        elif a == 93:
            y, xs, ys = int(y) + 2, int(xs) - 2, int(ys) - 1
            base = fix_base_iris93(data_gc.get('main_eyes'), lg)
            shade = '020202'
        elif a == 97:
            x, y, xs, ys = int(x) - 2, int(y) - 3, int(xs) - 4, int(ys) - 4
        elif a == 100:
            x, y, xs, ys = int(x) - 3, int(y) + 3, int(xs) - 3, int(ys) - 2
            base = trim = line = shade = data_gc.get('main_skin')
        elif a == 101:
            x, xs, ys = int(x) - 4, int(xs) - 14, int(ys) - 12
        elif a == 104:
            x, xs, ys = int(x) - 1, int(xs) - 5, int(ys) - 3
        elif a == 105:
            x, y, xs, ys = int(x) - 2, int(y) + 2, int(xs) - 2, int(ys) - 4
        elif a == 107:
            x, y, xs, ys = int(x) - 3, int(y) + 2, int(xs) - 1, int(ys) - 4
        elif a == 108:
            x, y, xs, ys = int(x) - 3, int(y) + 3, int(xs) - 2, int(ys) - 8
        elif a == 109:
            x, y, xs, ys = int(x) - 6, int(y) + 3, int(xs) + 3, int(ys) - 8
        elif a == 110:
            x, y, xs, ys = int(x) - 5, int(y) + 1, int(xs) - 2, int(ys) - 8
        elif a == 111:
            x, y, xs, ys = int(x) - 5, int(y) + 3, int(xs) - 5, int(ys) - 10
            shade = line
        elif a == 112:
            x, xs = int(x) - 4, int(xs) - 2
        elif a == 113:
            x, y, ys = int(x) - 3, int(y) + 1, int(ys) - 4
        elif a == 114:
            x, y, xs, ys = int(x) - 7, int(y) + 2, int(xs) - 3, int(ys) + 3
        elif a == 115:
            x, y, xs, ys = int(x) - 22, int(y) + 6, int(xs) - 3, int(ys) - 9
            line = trim
        elif a == 116:
            x, y, xs, ys = int(x) - 2, int(y) + 1, int(xs) - 4, int(ys) - 7
            shade = '4D7383'
            line = '332424'
        elif a == 117:
            x, y, xs, ys = int(x) - 4, int(y) + 1, int(xs) - 2, int(ys) - 3
            line = '3C2439'
        elif a == 118:
            x, y, xs = int(x) - 8, int(y) - 1, int(xs) - 3
        elif a == 119:
            x, y, xs, ys = 0, 0, 20, 20
            base = trim = line = scelera_eyes
        elif a == 121:
            x, xs, ys = int(x) - 1, int(xs) - 3, int(ys) - 4
        elif a == 123:
            x, y, xs, ys = int(x) - 4, int(y) + 5, int(xs) - 2, int(ys) - 3
            trim = fix_trim_iris123(base, lg)
        elif a == 125:
            x, y, xs, ys = int(x) - 7, int(y) + 2, int(xs) - 4, int(ys) + 8
        elif a == 126:
            x, y, xs, ys = int(x) - 5, int(y) + 4, int(xs) - 3, int(ys) - 6
        elif a in [127, 128]:
            y, xs, ys = int(y) - 2, int(xs) + 1, int(ys) - 8
        elif a == 129:
            x, y, xs, ys = int(x) - 4, int(y) - 1, int(xs) - 1, int(ys) - 5
        elif a == 130:
            x, y, ys = int(x) - 4, int(y) + 5, int(ys) - 4
        elif a == 131:
            x, y, xs, ys = int(x) - 8, int(y) + 3, int(xs) - 1, int(ys) - 2
        elif a == 132:
            x, y, xs, ys, rotat = int(x) + 1, int(y) - 3, int(xs) - 1, int(ys) - 2, '346'
        elif a == 133:
            y, ys = int(xs) - 1, int(ys) - 4
        elif a == 134:
            x, y, xs, ys, rotat = int(x) - 2, int(y) + 6, int(xs) - 3, int(ys) - 5, '345'
        elif a == 135:
            x, y, ys = int(x) - 4, int(y) + 7, int(ys) - 8

    try:
        return (str(z), str(x), str(y), str(rotat), str(xs), str(ys), opacity, xskew, yskew, base, trim,
            shade, line)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_iris, e))

def fix_r_iris(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Transcrit l'iris droit GC en GL2 en fonction de l'oeil droit GC.
    Args:
        a: valeur de l'oeil droit GC.
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de l'iris droit GL2 et ses caractéristiques.
    """
    (_, x_r_eye, y_r_eye, rotat_r_eye, xs_r_eye, ys_r_eye, _, _, _, 
        _, _, _, scelera_r_eye) = fix_r_eye(data_gc.get('r_eye'), data_gc, lg)

    a = int(a)
    b = int(data_gc.get('eyes_view'))
    z = 1
    x, y, rotat = str(int(x_r_eye) - 10), y_r_eye, rotat_r_eye
    xs, ys = str(int(xs_r_eye) + 1), ys_r_eye
    xskew, yskew = '0', '0'
    trim = base = data_gc.get('main_r_eye')
    line = data_gc.get('outline_r_eye')
    shade = fix_shade_iris(base, lg)
    opacity = '20'
    
    if a in [1, 11, 12, 13, 18, 19, 21, 22, 31, 62, 64, 65, 66, 70, 74, 75, 76,
            77, 78, 79, 81, 82, 83, 84, 85, 86, 101, 104, 105, 107, 108, 109,
            110, 112, 113, 114, 115, 117, 118, 121, 123, 125, 126, 127, 128,
            129, 130, 131, 132, 133, 134, 135]:
        opacity = '0'

    if a in [3, 6, 7, 8, 15, 17, 20, 61, 63, 88, 97]:
        z = 11
    elif a in [9, 21, 80, 93]:
        z = 6
    elif a in [67]:
        z = 13
    elif a in [69, 116]:
        z = 20
    elif a in [72, 73]:
        z = 10
    elif a in [84]:
        z = 9
    elif a in [111]:
        z = 14
    elif a in [17, 119]:
        z = 19
    elif a in [131]:
        z = 21
    elif (53 <= a <= 60 or 33 <= a <= 45 
        or a in [16, 25, 26, 28, 29, 30, 47, 48, 50, 51, 60, 89, 90, 92, 93, 
                 95, 96, 98, 99, 100, 102, 103, 106, 119, 120, 122, 124]):
        z = 0

        try:
            return (str(z), str(x), str(y), str(rotat), str(xs), str(ys), opacity, xskew, yskew, base, trim,
                shade, line
            )
        except Exception as e:
            raise Exception(erreur_fct(lg, fix_r_iris, e))
        
    if a in [23, 32, 52]:
        base = trim = shade = line = 'FFFFFF'
    elif a == 69:
        trim = data_gc.get('main_r_eye')
        base = fix_base_iris69(trim, data_gc.get('sub_r_eye'), lg)
    elif a in [116, 117, 71]:
        base = data_gc.get('sub_r_eye')
        trim = data_gc.get('main_r_eye')
        
    if b == 1:
        if a == 1:
            x, y, ys = int(x) - 2, int(y) - 2, int(ys) + 2
            trim = fix_trim_iris1(base, lg)
        elif a == 2:
            x, y, xs, ys = int(x) - 1, int(y) - 3, int(xs) + 1, int(ys) - 5
        elif a == 3:
            x, y, rotat, xs, ys = int(x) - 2, int(y) + 1, int(rotat) + 2, int(xs) - 2, int(ys) + 1
        elif a == 4:
           x, y, ys = int(x) - 1, int(y) + 2, int(ys) - 2
        elif a == 5:
            x, y, ys = int(x) - 2, int(y) - 21, int(ys) - 7
        elif a == 6:
            x, xs, ys = int(x) - 4, int(xs) + 2, int(ys) - 3
        elif a == 7:
            x, y, xs, ys = int(x) - 2, int(y) - 1, int(xs) - 1, int(ys) - 2
        elif a == 8:
            x, y, xs, ys = int(x) - 3, int(y) - 2, int(xs) - 1, int(ys) - 5
        elif a in [9, 68]:
            x, y, ys = int(x) - 3, int(y) + 1, int(ys) - 2
        elif a == 10:
            x, xs, ys = int(x) - 3, int(xs) + 2, int(ys) - 1
        elif a == 11:
            x, y, xs, ys = int(x) - 4, int(y) - 3, int(xs) + 6, int(ys) - 9
        elif a == 12:
            x, y, xs, ys = int(x) - 2, int(y) + 3, int(xs) + 1, int(ys) - 6
        elif a == 13:
            x, y, xs, ys = int(x) - 2, int(y) + 2, int(xs) + 5, int(ys) - 8
        elif a == 14:
            x, y, xs, ys = int(x) - 1, int(y) + 4, int(xs) + 1, int(ys) - 2
        elif a == 15:
            y, xs, ys = int(y) + 4, int(xs) + 1, int(ys) - 7
        elif a == 17:
            x, xs, ys = int(x) + 1, int(xs) - 4, int(ys) + 11
        elif a == 18:
            x, y, xs, ys = int(x) - 1, int(y) + 1, int(xs) + 6, int(ys) - 5
        elif a == 19:
            x, y, xs, ys = int(x) - 2, int(y) + 2, int(xs) + 5, int(ys) - 8
        elif a == 20:
            x, y, xs, ys = int(x) - 2, int(y) + 4, int(xs) + 4, int(ys) - 7
        elif a == 21:
            x, y, xs, ys = int(x) - 2, int(y) + 2, int(xs) + 3, int(ys) - 6
        elif a == 22:
            x, xs, ys = int(x) - 3, int(xs) + 3, int(ys) - 8
        elif a == 23:
            x, y, xs, ys = -3, 0, -12, 20
        elif a == 24:
            x, y, xs, ys = int(x) - 3, int(y) - 1, int(xs) - 1, int(ys) - 3
        elif a == 27:
            x, y, xs, ys = -3, 0, -12, 20
            base = trim = line = '1E1E1E'
        elif a == 30:
            x, xs, ys = int(x) - 2, int(xs) + 1, int(ys) + 2
        elif a == 31:
            x, y, xs, ys = int(x) + 1, int(y) + 4, int(xs) + 2, int(ys) - 8
        elif a == 32:
            x, y, xs, ys = -3, 0, -12, 20
        elif a == 52:
            x, y, xs, ys = 3, 0, -12, 20
        elif a == 60:
            y, xs, ys = int(y) - 1, int(xs) - 1, int(ys) - 4
        elif a == 61:
            x, y, xs, ys = int(x) - 1, int(y) + 2, int(xs) - 1, int(ys) - 1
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
        elif a == 91:
            x, xs, ys = int(x) - 4,  int(xs) + 14, int(ys) - 16
            base = trim = line = data_gc.get('sub_r_eye')
        elif a == 93:
            x, y, xs, ys = int(x) - 4, int(y) + 2, int(xs) + 2, int(ys) - 1
            base = fix_base_iris93(data_gc.get('main_r_eye'), lg)
            shade = '020202'
        elif a == 97:
            x, y, xs, ys = int(x) - 3, int(y) + 3, int(xs) + 2, int(ys) - 4
        elif a == 100:
            y, xs, ys = int(y) + 3, int(xs) + 5, int(ys) - 2
            base = trim = line = shade = data_gc.get('main_skin')
        elif a == 101:
            x, xs, ys = int(x) - 2, int(xs) + 9, int(ys) - 12
        elif a == 104:
            x, xs, ys, xskew = int(x) - 1, int(xs) + 2, int(ys) - 4, "1"
        elif a == 105:
            x, y, xs, ys = int(x) - 3, int(y) + 2, int(xs) + 1, int(ys) - 4
        elif a == 107:
            x, y, ys = int(x) - 1, int(y) + 2, int(ys) - 4
        elif a == 108:
            x, y, xs, ys = int(x) - 2, int(y) + 4, int(xs) + 1, int(ys) - 8
        elif a == 109:
            y, xs, ys = int(y) + 2, int(xs) - 3, int(ys) - 5
        elif a == 110:
            x, y, xs, ys = int(x) - 1, int(y) + 1, int(xs) + 1, int(ys) - 8
        elif a == 111:
            x, y, xs, ys = int(x) - 1, int(y) + 2, int(xs) + 4, int(ys) - 10
            shade = line
        elif a == 112:
            x, y, xs = int(x) - 2, int(y) + 1, int(xs) + 1
        elif a == 113:
            x, y, xs = int(x) - 2, int(y) + 2, int(xs) + 3
        elif a == 114:
            y, xs, ys = int(y) + 3, int(xs) + 3, int(ys) + 3
        elif a == 115:
            x, y, xs, ys = int(x) + 11, int(y) + 6, int(xs) + 3, int(ys) - 11
            line = trim
        elif a == 116:
            x, y, xs, ys = int(x) - 4, int(y) + 1, int(xs) + 3, int(ys) - 7
            shade = '4D7383'
            line = '332424'
        elif a == 117:
            x, y, xs, ys = int(x) - 3, int(y) + 1, int(xs) + 1, int(ys) - 3
            line = '3C2439'
        elif a == 118:
            x, y, xs = int(x) - 2, int(y) - 1, int(xs) + 2
        elif a == 119:
            x, y, xs, ys = 0, 0, -12, 20
            base = trim = line = scelera_r_eye
        elif a == 121:
            x, xs, ys = int(x) - 4, int(xs) + 1, int(ys) - 4
        elif a == 123:
            x, y, xs, ys = int(x) - 2, int(y) + 5, int(xs) + 1, int(ys) - 3
            trim = fix_trim_iris123(base, lg)
        elif a == 125:
            y, xs, ys = int(y) + 2, int(xs) + 2, int(ys) + 8
        elif a == 126:
            x, y, xs, ys = int(x) - 2, int(y) + 4, int(xs) + 1, int(ys) - 6
        elif a in [127, 128]:
            x, y, xs, ys = int(x) - 2, int(y) - 2, int(xs) - 1, int(ys) - 8
        elif a == 129:
            x, y, xs, ys = int(x) - 5, int(y) + 4, int(xs) - 3, int(ys) - 4
        elif a == 130:
            x, y, xs, ys = int(x) - 3, int(y) + 4, int(xs) + 1, int(ys) - 4
        elif a == 131:
            y, xs, ys = int(y) + 2, int(xs) + 1, int(ys) - 2
        elif a == 132:
            x, y, ys, rotat = int(x) - 4, int(y) - 3, int(ys) - 2, '10'
        elif a == 133:
            x, y, ys = int(x) - 4, int(y) + 6, int(ys) - 4
        elif a == 134:
            x, y, xs, ys, rotat = int(x) - 4, int(y) - 1, int(xs) + 2, int(ys) - 5, '5'
        elif a == 135:
            x, y, xs, ys = int(x) - 1, int(y) + 6, int(xs) - 1, int(ys) - 8

    elif b == 2:
        if a == 1:
            x, y, xs, ys = int(x) - 1, int(y) - 2, int(xs) + 1, int(ys) + 2
            trim = fix_trim_iris1(base, lg)
        elif a == 2:
            x, y, xs, ys = int(x) - 3, int(y) - 3, int(xs) + 2, int(ys) - 5
        elif a == 3:
            x, y, rotat, xs, ys = int(x) - 3, int(y) + 1, int(rotat) + 4, int(xs) + 2, int(ys) + 2
        elif a == 4:
            x, y, ys = int(x) - 3, int(y) + 2, int(ys) - 2
        elif a == 5:
            x, y, ys = int(x) - 3, int(y) - 21, int(ys) - 7
        elif a == 6:
            x, xs, ys = int(x) - 6, int(xs) + 2, int(ys) - 3
        elif a == 7:
            x, y, xs, ys = int(x) - 3, int(y) - 1, int(xs) - 1, int(ys) - 2
        elif a == 8:
            x, y, xs, ys = int(x) - 5, int(y) - 2, int(xs) - 1, int(ys) - 5
        elif a == 9:
            x, y, ys = int(x) - 5, int(y) + 1, int(ys) - 2
        elif a == 10:
            x, xs, ys = int(x) - 4, int(xs) + 2, int(ys) - 1
        elif a == 11:
            x, y, xs, ys = int(x) - 6, int(y) + 4, int(xs) + 6, int(ys) - 9
        elif a == 12:
            x, y, xs, ys = int(x) - 4, int(y) + 3, int(xs) + 2, int(ys) - 6
        elif a == 13:
            x, y, xs, ys = int(x) - 4, int(y) + 3, int(xs) + 5, int(ys) - 8
        elif a == 14:
            x, y, xs, ys = int(x) - 3, int(y) + 4, int(xs) + 2, int(ys) - 2
        elif a == 15:
            x, y, xs, ys = int(x) - 3, int(y) + 4, int(xs) + 1, int(ys) - 7
        elif a == 17:
            x, xs, ys = int(x) - 2, int(xs) - 4, int(ys) + 11
        elif a == 18:
            x, y, xs, ys = int(x) - 4, int(y) + 1, int(xs) + 6, int(ys) - 5
        elif a == 19:
            x, y, xs, ys = int(x) - 5, int(y) + 2, int(xs) + 5, int(ys) - 8
        elif a == 20:
            x, y, xs, ys = int(x) - 5, int(y) + 4, int(xs) + 4, int(ys) - 7
        elif a == 21:
            x, y, xs, ys = int(x) - 5, int(y) + 2, int(xs) + 3, int(ys) - 6
        elif a == 22:
            x, y, xs, ys = int(x) - 6, int(y) + 2, int(xs) + 3, int(ys) - 6
        elif a == 23:
            x, y, xs, ys = -4, 0, -12, 20
        elif a == 24:
            x, y, xs, ys = int(x) - 6, int(y) - 1, int(xs) - 1, int(ys) - 3
        elif a == 27:
            x, y, xs, ys = -4, 0, -12, 20
            base = trim = line = '1E1E1E'
        elif a == 30:
            x, y, xs, ys = int(x) - 3, int(y) - 1, int(xs) + 1, int(ys) + 2
        elif a == 31:
            y, xs, ys = int(y) + 4, int(xs) + 2, int(ys) - 8
        elif a == 32:
            x, y, xs, ys = -4, 0, -12, 20
        elif a == 52:
            x, y, xs, ys = 3, 0, -12, 20
        elif a == 60:
            y, xs, ys = int(y) - 1, int(xs) - 1, int(ys) - 4
        elif a == 61:
            x, y, ys = int(x) - 2, int(y) + 2, int(ys) - 1
            shade = '80DFFF'
        elif a == 62:
            x, y, xs, ys = int(x) - 6, int(y) + 2, int(xs) + 4, int(ys) - 5
        elif a == 63:
            x, y, ys = int(x) - 3, int(y) + 4, int(ys) - 7
        elif a == 64:
            x, y, xs, ys = int(x) - 1, int(y) - 2, int(xs) - 2, int(ys) + 1
        elif a == 65:
            x, y, xs, ys = int(x) - 3, int(y) - 2, int(xs) - 1, int(ys) + 1
        elif a == 66:
            x, y, rotat, xs, ys = int(x) - 5, int(y) - 1, int(rotat) + 10, int(xs) - 5, int(ys) - 3
        elif a == 67:
            x, y, xs, ys = int(x) - 5, int(y) - 2, int(xs) + 2, int(ys) - 3
            shade = '202020'
        elif a == 68:
            x, y, xs, ys = int(x) - 4, int(y) + 1, int(xs) + 1, int(ys) - 2
        elif a == 69:
            x, y, xs, ys = int(x) - 3, int(y) + 2, int(xs) + 2, int(ys) - 8
            shade = '2E2E2E'
        elif a == 70:
            x, y, xs, ys, xskew = int(x) - 5, int(y) + 3, int(xs) + 2, int(ys) - 4, '-1'
        elif a == 71:
            x, y, xs, ys = int(x) - 2, int(y) + 4, int(xs) + 1, int(ys) - 4 
        elif a == 72:
            x, y, xs, ys = int(x) - 4, int(y) + 4, int(xs) + 1, int(ys) - 1
        elif a == 73:
            x, y, xs, ys = int(x) - 3, int(y) + 4, int(xs) + 1, int(ys) - 1
        elif a == 74:
            x, y, xs, ys, xskew = int(x) - 2, int(y) + 2, int(xs) + 1, int(ys) - 1, '1'
        elif a == 75:
            x, xs, ys = int(x) + 1, int(xs) - 2, int(ys) - 3
            line = '202020'
        elif a == 76:
            x, y, ys = int(x) - 4, int(y) + 1, int(ys) - 3
            line = '202020'
        elif a == 77:
            x, y, ys = int(x) - 3, int(y) + 1, int(ys) - 4
        elif a == 78:
            x, y, xs, ys = int(x) - 6, int(y) + 3, int(xs) + 5, int(ys) - 7
        elif a == 79:
            x, y, xs = int(x) - 2, int(y) + 2, int(xs) + 1
        elif a == 80:
            x, y, xs, rotat = int(x) - 1, int(y) + 2, int(xs) - 2, '3'
            shade = 'FFFFFF'
            line = fix_line_iris80(line)
        elif a == 81:
            y, ys = int(y) - 3, int(ys) - 6
        elif a == 82:
            x, y, xs, ys = int(x) - 5, int(y) + 3, int(xs) + 3, int(ys) - 2
        elif a == 83:
            x, y, xs, ys = int(x) - 4, int(y) - 2, int(xs) - 1, int(ys) - 5
        elif a == 84:
            x, xs, ys = int(x) - 3, int(xs) + 1, int(ys) + 1
            shade = 'FFF18E'
            opacity = '17'
        elif a == 85:
            x, y, xs, ys = int(x) - 3, int(y) - 4, int(xs) + 2, int(ys) - 6
        elif a == 86:
            x, y, xs, ys = int(x) - 3, int(y) + 3, int(xs) + 2, int(ys) + 4
        elif a == 87:
            x, y, ys, rotat = int(x) - 2, int(y) - 1, int(ys) + 3, "2"
        elif a == 88:
            x, y, xs, ys = int(x) - 1, int(y) + 4, int(xs) - 2, int(ys) - 1
        elif a == 91:
            x, xs, ys = int(x) - 4, int(xs) + 14, int(ys) - 16
            base = trim = line = data_gc.get('sub_r_eye')
        elif a == 93:
            x, y, xs, ys = int(x) - 5, int(y) + 2, int(xs) + 3, int(ys) - 1
            base = fix_base_iris93(data_gc.get('main_r_eye'), lg)
            shade = '020202'
        elif a == 97:
            x, y, xs, ys = int(x) - 4, int(y) + 3, int(xs) + 3, int(ys) - 4
        elif a == 100:
            x, y, xs, ys = int(x) - 3, int(y) + 3, int(xs) + 5, int(ys) - 2
            base = trim = line = shade = data_gc.get('main_skin')
        elif a == 101:
            x, xs, ys = int(x) - 4, int(xs) + 9, int(ys) - 12
        elif a == 104:
            x, y, xs, ys, xskew = int(x) - 3, int(y) + 1, int(xs) + 3, int(ys) - 4, "1"
        elif a == 105:
            x, y, xs, ys = int(x) - 4, int(y) + 2, int(xs) + 2, int(ys) - 4
        elif a == 107:
            x, y, xs, ys = int(x) - 2, int(y) + 2, int(xs) + 1, int(ys) - 4
        elif a == 108:
            x, y, xs, ys = int(x) - 3, int(y) + 4, int(xs) + 2, int(ys) - 8
        elif a == 109:
            x, y, xs, ys = int(x) - 1, int(y) + 2, int(xs) + 2, int(ys) - 4
        elif a == 110:
            x, y, xs, ys = int(x) - 3, int(y) + 1, int(xs) + 1, int(ys) - 8
        elif a == 111:
            x, y, xs, ys = int(x) - 2, int(y) + 3, int(xs) + 4, int(ys) - 10
            shade = line
        elif a == 112:
            x, y, xs = int(x) - 3, int(y) + 1, int(xs) + 2
        elif a == 113:
            x, y, xs = int(x) - 1, int(y) + 2, int(xs) + 4
        elif a == 114:
            x, y, xs, ys = int(x) - 2, int(y) + 3, int(xs) + 4, int(ys) + 3
        elif a == 115:
            x, y, xs, ys = int(x) + 11, int(y) + 6, int(xs) + 3, int(ys) - 11
            line = trim
        elif a == 116:
            x, y, xs, ys = int(x) - 5, int(y) + 1, int(xs) + 3, int(ys) - 7            
            shade = '4D7383'
            line = '332424'
        elif a == 117:
            x, y, xs, ys = int(x) - 4, int(y) + 1, int(xs) + 2, int(ys) - 3
            line = '3C2439'
        elif a == 118:
            x, y, xs = int(x) - 4, int(y) - 1, int(xs) + 3
        elif a == 119:
            x, y, xs, ys = 0, 0, -12, 20
            base = trim = line = scelera_r_eye
        elif a == 121:
            x, xs, ys = int(x) - 5, int(xs) + 2, int(ys) - 4
        elif a == 123:
            x, y, xs, ys = int(x) - 3, int(y) + 5, int(xs) + 2, int(ys) - 3
            trim = fix_trim_iris123(base, lg)
        elif a == 125:
            y, xs, ys = int(y) + 2, int(xs) + 2, int(ys) + 8
        elif a == 126:
            x, y, xs, ys = int(x) - 5, int(y) + 4, int(xs) + 3, int(ys) - 6
        elif a in [127, 128]:
            x, y, ys = int(x) - 5, int(y) - 2, int(ys) - 8
        elif a == 129:
            x, y, ys = int(x) - 8, int(y) - 5, int(ys) + 16
        elif a == 130:
            x, y, xs, ys = int(x) - 1, int(y) + 4, int(xs) + 3, int(ys) - 4
        elif a == 131:
            x, y, xs, ys = int(x) - 2, int(y) + 2, int(xs) + 2, int(ys) - 2
        elif a == 132:
            x, y, ys, xs, rotat = int(x) - 6, int(y) - 2, int(xs) + 2, int(ys) - 2, '10'
        elif a == 133:
            x, y, ys = int(x) - 6, int(y) + 6, int(ys) - 4
        elif a == 134:
            x, y, xs, ys, rotat = int(x) - 5, int(y) - 1, int(xs) + 3, int(ys) - 5, '5'
        elif a == 135:
            x, y, xs, ys = int(x) - 3, int(y) + 6, int(xs) - 1, int(ys) - 8
  
    try:
        return str(z), str(x), str(y), str(rotat), str(xs), str(ys), opacity, xskew, yskew, base, trim, shade, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_r_iris, e))

def fix_eyes_highlight(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Transcrit la lumière des yeux GC en GL2 en fonction des yeux GC.
    Args:
        a: valeur des yeux GC.
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de la lumière des yeux GL2 et ses caractéristiques.
    """
    a = int(a)
    b = int(data_gc.get('eyes_highlight'))
    x, y, rotat = '0', '0', '0'
    xs, ys = '20', '20'
    xskew, yskew = '0', '0'
    base = 'FFFFFF'

    if b == 1:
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
            z, x, y, xs, ys = 3, '-3', '-2', '22', '14'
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
        elif a in [89, 90, 91, 92, 93, 94, 95, 96, 98, 99, 100, 102, 103, 106]:
            z = 0
        elif a == 93:
            z, x, y = 43, '-1', '6'
        elif a == 97:
            z, x, y, xs, ys = 1, '15', '-1', '-18', '18'
        elif a == 101:
            z, x, y, xs, ys = 44, '6', '-2', '3', '6'
        elif a == 104:
            z, x, y, ys = 3, '1', '-3', '18'
        elif a == 105:
            z, x, y, xs, ys = 43, '-2', '6', '13', '13'
        elif a == 107:
            z, x, y, xs, ys = 3, '-2', '-1', '22', '16'
        elif a == 108:
            z, x, xs, ys = 3, '-2', '22', '13'
        elif a == 109:
            z, x, y, xs, ys = 3, '-3', '-6', '22', '24'
        elif a == 110:
            z, x, y, xs, ys = 3, '-4', '-1', '21', '14'
        elif a == 111:
            z, x, y, xs, ys = 3, '-5', '-4', '18', '14'
        elif a == 112:
            z, x, y, xs, ys = 1, '-6', '-2', '24', '22'
        elif a == 113:
            z, x, y, xs, ys = 44, '9', '-14', '-16', '23'
        elif a == 114:
            z, x, ys = 3, '-5', '13'
        elif a in [115, 119, 120, 122, 124]:
            z = 0
        elif a == 116:
            z, x, y, xs, ys = 3, '2', '-1', '16', '13'
        elif a == 117:
            z, x, y, ys = 1, '-3', '-3', '18'
        elif a == 118:
            z, x, y, xs, ys = 6, '-3', '-4', '25', "26"
        elif a == 121:
            z, x, y, rotat, xs, ys = 39, '1', '-6', '36', '8', '7'
        elif a == 123:
            z, x = 1, '-3'
        elif a == 125:
            z, x, y, xs, ys = 3, '-20', '-2', '18', '10'
        elif a == 126:
            z, x, y, xs, ys = 43, '13', '2', '13', '13'
        elif a in [127, 128]:
            z, x, y, xs, ys = 3, '3', '-3', '19', '12'
        elif a == 129:
            z, x, y, rotat, xs, ys = 3, '1', '3', '341', '18', '11'
        elif a == 130:
            z, x, y, rotat, xs, ys = 18, '-1', '-1', '348', '16', '15'
        elif a == 131:
            z, x, y, xs, ys = 3, '-3', '4', '19', '10'
        elif a == 132:
            z, x, y, xs, ys = 3, '1', '2', '19', '9'
        elif a == 133:
            z, y, xs, ys = 1, '3', '21', '15'
        elif a == 134:
            z, x, y, xs, ys = 4, '-3', '3', '19', '14'
        elif a == 135:
            z, x, y, xs, ys = 1, '-4', '5', '22', '12'

    else:
        z = 0

    try:
        return str(z), x, y, rotat, xs, ys, xskew, yskew, base
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_eyes_highlight, e))

def fix_r_eye_highlight(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Transcrire la lumière de l'oeil droit GC en GL2 en fonction de l'oeil droit GC.
    Args:
        a: valeur de l'oeil droit GC.
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de la lumière de l'oeil droit GL2 et ses caractéristiques.
    """
    a = int(a)
    b = int(data_gc.get('eyes_highlight'))
    x, y, rotat = '0', '0', '0'
    xs, ys = '12', '20'
    xskew, yskew = '0', '0'
    base = 'FFFFFF'

    if b == 1:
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
            z, x, y, xs, ys = 3, '11', '-3', '-17', '17'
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
        elif a in [89, 90, 91, 92, 93, 94, 95, 96, 98, 99, 100, 102, 103, 106]:
            z = 0
        elif a == 93:
            z, x, y, xs, ys = 43, '-2', '5', '9', '21'
        elif a == 97:
            z, x, xs, ys = 1, '7', '-12', '17'
        elif a == 101:
            z, x, y, xs, ys = 44, '3', '-3', '2', '6'
        elif a == 104:
            z, y, xs, ys = 3, '-2', '12', '16'
        elif a == 105:
            z, y, xs, ys = 43, '4', '8', '13'
        elif a == 107:
            z, x, y, xs, ys = 3, '-3', '-1', '16', '16'
        elif a == 108:
            z, x, xs, ys = 3, '-6', '18', '13'
        elif a == 109:
            z, x, y, ys = 3, '-3', '-5', '24'
        elif a == 110:
            z, x, y, xs, ys = 3, '-2', '-1', '16', '15'
        elif a == 111:
            z, x, y, rotat, xs, ys = 3, '-1', '-6', '17', '21', '13'
        elif a == 112:
            z, x, xs = 1, '-3', '16'
        elif a == 113:
            z, x, y, xs, ys = 44, '6', '-11', '-12', '18'
        elif a == 114:
            z, x, xs, ys = 3, '-1', '14', '13'
        elif a in [115, 119, 120, 122, 124]:
            z = 0
        elif a == 116:
            z, x, y, xs, ys = 3, '6', '-1', '15', '13'
        elif a == 117:
            z, x, y, xs, ys = 1, '-2', '-2', '16', '18'
        elif a == 118:
            z, x, y, xs, ys = 6, '-7', '-3', '-13', '23'
        elif a == 121:
            z, x, y, rotat, xs, ys = 39, '-2', '-2', '42', '-20', '19'
        elif a == 123:
            z, x, xs = 1, '-2', '14'
        elif a == 125:
            z, x, y, xs, ys = 3, '-9', '-2', '12', '10'
        elif a == 126:
            z, x, y, xs, ys = 43, '5', '1', '11', '13'
        elif a in [127, 128]:
            z, x, y, xs, ys = 3, '3', '-2', '14', '11'
        elif a == 129:
            z, x, y, rotat, xs, ys = 3, '-1', '-2', '22', '14', '10'
        elif a == 130:
            z, y, rotat, xs, ys = 18, '-2', '347', '13', '14'
        elif a == 131:
            z, y, xs, ys = 3, '4', '12', '10'
        elif a == 132:
            z, y, xs, ys = 3, '2', '14', '9'
        elif a == 133:
            z, x, y, xs, ys = 1, '1', '6', '15', '13'
        elif a == 134:
            z, x, y, xs, ys = 4, '2', '3', '13', '13'
        elif a == 135:
            z, x, y, xs, ys = 1, '-3', '4', '15', '13'

    else:
        z = 0
    
    try:
        return str(z), x, y, rotat, xs, ys, xskew, yskew, base
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_r_eye_highlight, e))

def fix_pupils(c: str, data_gc: dict, lg: str) -> tuple:
    """
    Transcrit la pupille des yeux GC en GL2.
    Args:
        c: valeur de la pupille GC.
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
    tuple: valeur de la pupille GL2 et ses caractéristiques.
    """
    c = int(c)
    z = c
    b = int(data_gc.get('eyes_view'))
    a = int(data_gc.get('eyes'))

    (_, x_iris, y_iris, rotat_iris, xs_iris, ys_iris, _, xskew_iris, 
        yskew_iris, base_iris, trim_iris, _, _) = fix_iris(data_gc.get('eyes'), data_gc, lg)

    """xs = int(xs_iris) - int(fix_xs_ys(data_gc.get('xs_pupils'), lg)) - 5
    ys = int(fix_xs_ys(data_gc.get('ys_pupils'), lg)) - 8"""

    x = int(x_iris) + int(data_gc.get('x_pupils'))
    y = int(y_iris) + int(data_gc.get('y_pupils'))
    rotat = fix_rotation(str(int(rotat_iris) + int(data_gc.get('rotat_pupils'))), lg)
    xs, ys = int(xs_iris), int(ys_iris)
    xskew, yskew = xskew_iris, yskew_iris
    base = data_gc.get('main_pupils')
    line = data_gc.get('outline_pupils')

    if 18 <= c <= 40:
        line = choice([trim_iris, base_iris])
    elif c == 42:
        base = 'BE0000'
    elif 49 <= c <= 63 or 72 <= c:
        line = data_gc.get('main_pupils')
        base = data_gc.get('outline_pupils')
    elif c == 52:
        base = line = data_gc.get('main_eyes')

    if a == 1:
        y, xs, ys = y + 1, xs - 2, ys - 5
    elif a == 2:
        y, xs, ys = y + 1, xs - 6, ys - 3
    elif a == 3:
        y, rotat, xs, ys = y + 1, rotat + 9, xs - 2, ys - 5
    elif a == 4:
        if b == 1:
            y, xs, ys = y + 1, xs - 5, ys - 3
        elif b == 2:
            xs, ys = xs - 5, ys - 3
    elif a == 5:
        xs = xs + 3
    elif a == 6:
        if b == 1:
            x, y, xs, ys = x + 1, y + 1, xs - 4, ys - 6
        elif b == 2:
            y, xs, ys = y + 1, xs - 4, ys - 6
    elif a == 7:
        if b == 1:
            x, xs, ys = x + 1, xs - 6, ys - 5
        elif b == 2:
            xs, ys = xs - 6, ys - 5
    elif a == 8:
        xs, ys = xs - 6, ys - 3
    elif a == 9:
        x, xs, ys = x + 1, xs - 5, ys - 5
    elif a == 10:
        x, y, xs, ys = x + 1, y + 1, xs - 5, ys - 4
    elif a == 11:
        if b == 1:
            y, xs, ys = y + 1, xs - 4, ys - 3
    elif (a == 11 and b == 2) or (a == 70):
        y, xs, ys = y + 2, xs - 4, ys - 3
    elif a == 12:
        y, xs, ys = y + 1, xs - 5, ys - 3 
    elif a == 13:
        if b == 1:
            xs, ys = xs - 2, ys - 3
        elif b == 2:
            y, xs, ys = y + 1, xs - 2, ys - 2
    elif a == 14:
        x, y, ys, xs = x + 1, y + 3, xs - 8, ys - 10
    elif a == 15:
        x, y, xs, ys = x + 1, y - 1, xs - 5, ys - 2
    elif a == 17:
        y, xs, ys = y + 1, xs - 2, ys - 20
    elif a == 18:
        xs, ys = xs - 1, ys - 6
    elif a == 19:
        xs, ys = xs - 3, ys - 3
    elif a == 20:
        xs, ys = xs - 4, ys - 4
    elif a == 21:
        xs, ys = xs - 6, ys - 4
    elif a == 22:
        if b == 1:
            x, xs, ys = x + 1, xs - 4, ys - 2
        elif b == 2:
            x, xs, ys = x + 5, xs - 4, ys - 2
    elif a == 23:
        if b == 1:
            x, y, xs, ys = x + 1, y - 1, xs - 7, ys - 6
        elif b == 2:
            x, y, xs, ys = x - 3, y - 3, xs - 7, ys - 6 
    elif a == 24:
        x, y, xs, ys = x + 1, y + 1, xs - 8, ys - 4
    elif a == 27:
        if b == 1:
            y, xs, ys = y + 2, xs - 7, ys - 6
        elif b == 2:
            x, y, xs, ys = x - 5, y + 2, xs - 7, ys - 6
    elif a == 30:
        y, xs, ys = y - 1, xs - 4, ys - 6
    elif a == 31:
        y, xs, ys = y - 1, xs - 6, ys - 1
    elif a == 32:
        if b == 1:
            x, y, xs, ys = x - 3, y - 3, xs - 3, ys - 8
        elif b == 2:
            x, y, xs, ys = x - 5, y - 3, xs - 3, ys - 8
    elif a == 33:
        if b == 1:
            x, y, xs, ys = x - 2, y - 1, xs - 7, ys - 7
        elif b == 2:
            x, y, xs, ys = x - 3, y - 1, xs - 7, ys - 7
    elif a == 52:
        x, y, xs, ys = x + 3, y - 3, xs - 6, ys - 11
    elif a in [61, 76]:
        x, y, xs, ys = x + 1, y + 1, xs - 7, ys - 4
    elif a == 62:
        x, y, xs, ys = x + 1, y + 1, xs - 4, ys - 3
    elif a == 63:
        if b == 1:
            x, y, xs, ys = x + 1, y + 1, xs - 9, ys - 3 
        elif b == 2:
            x, y, xs, ys = x + 1, y + 1, xs - 6, ys - 3
    elif a == 64:
        x, y, xs, ys = x + 1, y - 1, xs - 11, ys - 4
    elif a == 65:
        x, y, xs, ys = x + 1, y + 3, xs - 11, ys - 6
    elif a == 66:
        y, xs, ys = y + 4, xs - 6, ys - 8
    elif a == 67:
        x, y, rotat, xs, ys = x + 1, y + 1, rotat + 10, xs - 8, ys - 7
    elif a == 68:
        x, y, xs, ys = x + 1, y + 1, xs - 6, ys - 7
    elif a == 69:
        y, xs, ys = y + 2, xs - 6, ys - 2
    elif a == 70:
        if b == 1:
            x, y, xs, ys = x + 1, y + 2, xs - 3, ys - 4
        elif b == 2:
            x, y, xs, ys = x + 2, y + 2, xs - 3, ys - 4
    elif a == 71:
        x, xs, ys = x - 1, xs - 4, ys - 4 
    elif a == 72:
        x, y, xs, ys = x + 1, y + 2, xs - 8, ys - 10
    elif a == 73:
        x, y, xs, ys = x + 1, y + 1, xs - 7, ys - 7
    elif a == 74:
        x, xs, ys = x + 1, xs - 3, ys - 6
    elif a == 75:
        xs, ys = xs - 8, ys - 5
    elif a == 77:
        x, xs, ys = x + 1, xs - 6, ys - 2
    elif a == 78:
        y, xs, ys = y + 1, xs - 5, ys - 3
    elif a == 79:
        xs, ys = xs - 7, ys - 5
    elif a == 80:
        x, y, xs, ys = x + 1, y + 1, xs - 11, ys - 6
    elif a == 81:
        y, xs, ys = y + 1, xs + 12, ys - 5
    elif a == 82:
        xs, ys = xs - 10, ys - 9
    elif a == 83:
        y, xs, ys = y + 1, xs - 7, ys - 3
    elif a == 84:
        x, y, xs, ys = x + 1, y + 1, xs - 7, ys - 8
    elif a == 85:
        x, y, xs, ys = x + 1, y + 2, xs - 7, ys - 5
    elif a == 86:
        if b == 1:
            x, y, xs, ys = x + 1, y + 4, xs - 8, ys - 15
        elif b == 2:
            x, y, xs, ys = x + 3, y + 4, xs - 8, ys - 15
    elif a == 87:
        x, y, xs, ys = x - 2, y + 3, xs - 7, ys - 12
    elif a == 88:
        if b == 1:
            x, xs, ys = x + 1, xs - 10, ys - 7
        elif b == 2:
            xs, ys = xs - 10, ys - 7
    elif a in [93, 97]:
        x, xs, ys = x + 1, xs - 4, ys - 6
    elif a == 100:
        y, xs, ys = y + 1, xs - 2, ys - 4
    elif a == 101:
        y, xs, ys = y + 3, xs - 4, ys - 5
    elif a == 104:
        if b == 1:
            x, y, xs, ys = x + 1, y + 2, xs - 6, ys - 7
        elif b == 2:
            y, xs, ys = x + 3, y + 2, xs - 6, ys - 7
    elif a == 105:
        y, xs, ys = y + 2, xs - 4, ys - 4
    elif a == 107:
        y, xs, ys = y + 2, xs - 7, ys - 3
    elif a == 108:
        xs, ys = xs - 9, ys - 2
    elif a == 109:
        x, y, xs, ys = x + 1, y + 1, xs - 12, ys - 4
    elif a == 110:
        x, y, xs, ys = x + 1, y + 1, xs - 8, ys - 2
    elif a == 111:
        x, y, xs, ys = x + 1, y + 1, xs - 7, ys - 3
    elif a == 112:
        x, y, xs, ys = x + 1, y + 2, xs - 7, ys - 9
    elif a == 113:
        x, y, xs, ys = x + 1, y + 2, xs - 7, ys - 10
    elif a == 114:
        x, y, xs, ys = x + 1, y + 2, xs - 6, ys - 14
    elif a == 116:
        y, xs, ys = y + 1, xs - 9, ys - 7
    elif a == 117:
        y, xs, ys = y + 1, xs - 12, ys - 11
    elif a == 118:
        if b == 1:
            x, xs, ys = x + 1, xs - 7, ys - 8
        elif b == 2:
            x, xs, ys = x + 7, xs - 7, ys - 8
    elif a == 119:
        x, y, xs, ys = x - 2, y - 1, xs - 9, ys - 9
    elif a == 121:
        x, y, xs, ys = x + 1, y + 2, xs - 9, ys - 7
    elif a == 123:
        x, xs, ys = x + 1, xs - 8, ys - 9
    elif a == 125:
        if b == 1:
            x, y, xs, ys = x + 3, y + 3, xs - 9, ys - 21
        elif b == 2:
            x, y, xs, ys = x + 2, y + 3, xs - 9, ys - 21
    elif a == 126:
        x, xs, ys = x + 1, xs - 9, ys - 6
    elif a in [127, 128]:
        x, xs, ys = x + 1, xs - 11, ys - 3
    elif a == 129:
        if b == 1:
            x, y, xs, ys, rotat = x + 2, y + 4, xs - 13, ys - 8, rotat - 8
        elif b == 2:
            x, y, xs, ys, rotat = x + 6, y + 4, xs - 13, ys - 8, rotat - 8
    elif a == 130:
        x, y, xs, ys = x + 1, y - 1, xs - 11, ys - 6
    elif a == 131:
        y, xs, ys = y + 2, xs - 14, ys - 11
    elif a == 132:
        if b == 1:
            x, y, xs, ys = x + 1, y + 8, xs - 13, ys - 11
        elif b == 2:
            x, y, xs, ys = x + 4, y + 8, xs - 13, ys - 11
    elif a == 133:
        x, y, xs, ys = x + 1, y + 8, xs - 11, ys - 7
    elif a == 134:
        x, y, xs, ys = x + 1, y + 1, xs - 10, ys - 7
    elif a == 135:
        x, y, xs, ys = x + 1, y + 1, xs - 13, ys - 5
    
    """xs = xs + (20 - int(fix_xs_ys(data_gc.get('xs_pupils'), lg)))
    ys = ys + (20 - int(fix_xs_ys(data_gc.get('ys_pupils'), lg)))"""
    
    try:
        return str(z), str(x), str(y), fix_rotation(str(rotat), lg), str(xs), str(ys), xskew, yskew, base, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_pupils, e))

def fix_r_pupil(c: str, data_gc: dict, lg: str) -> tuple:
    """
    Transcrit la pupille droite des yeux GC en GL2.
    Args:
        c: valeur de la pupille droite GC.
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de la pupille droite GL2 et ses caractéristiques.
    """
    z = int(c)
    b = int(data_gc.get('eyes_view'))
    a = int(data_gc.get('r_eye'))

    (_, x_r_iris, y_r_iris, rotat_r_iris, xs_r_iris, ys_r_iris,
        _, _, _, base_r_iris, trim_r_iris, _, _) = fix_r_iris(data_gc.get('r_eye'), data_gc, lg)

    """xs = str(int(fix_xs_ys(data_gc.get('xs_r_pupil'))) - 27)
    ys = str(int(fix_xs_ys(data_gc.get('ys_r_pupil'))) - 9)"""

    x = int(x_r_iris) + int(data_gc.get('x_r_pupil'))
    y = int(y_r_iris) + int(data_gc.get('y_r_pupil'))
    xs, ys = int(xs_r_iris), int(ys_r_iris)
    rotat = -int(fix_rotation(str(int(rotat_r_iris) + int(data_gc.get('rotat_r_pupil'))), lg))
    xskew, yskew = '0', '0'
    base = data_gc.get('main_r_pupil')
    line = data_gc.get('outline_r_pupil')

    if 18 <= int(c) <= 40:
        line = choice([trim_r_iris, base_r_iris])
    elif int(c) == 42:
        base = 'BE0000'
    elif 49 <= int(c) <= 63 or 72 <= int(c):
        line = data_gc.get('main_r_pupil')
        base = data_gc.get('outline_r_pupil')
    elif int(c) == 52:
        base = line = data_gc.get('main_r_eye')
    
    if a == 1:
        y, xs, ys = y + 1, xs + 2, ys - 5
    elif a == 2:
        y, xs, ys = y + 1, xs + 3, ys - 3
    elif a == 3:
        y, rotat, xs, ys = y - 1, rotat - 4, xs + 2, ys - 5
    elif a == 4:
        y, xs, ys = y + 1, xs + 4, ys - 3
    elif a == 5:
        y, xs = y - 1, xs + 3
    elif a == 6:
        if b == 1:
            x, xs, ys = x - 4, xs + 2, ys - 6
        elif b == 2:
            x, xs, ys = x - 6, xs + 2, ys - 6
    elif a == 7:
        if b == 1:
            xs, ys = xs - 4, ys - 5
        elif b == 2:
            x, xs, ys = x - 1, xs - 4, ys - 5
    elif a == 8:
        x, xs, ys = x - 1, xs + 4, ys - 3
    elif a == 9:
        x, xs, ys = x - 1, xs + 5, ys - 4
    elif a == 10:
        y, xs, ys = y - 1, xs + 3, ys - 3
    elif a == 11:
        y, xs, ys = y + 1, xs - 2, ys - 2
    elif a == 12:
        y, xs, ys = y + 1, xs + 3, ys - 2
    elif a == 13:
        xs, ys = xs + 1, ys - 1
    elif a == 14:
        y, xs, ys = y + 2, xs + 5, ys - 9
    elif a == 15:
        y, xs, ys = y - 1, xs + 2, ys - 1
    elif a == 17:
        y, xs, ys = y - 1, xs + 1, ys - 19
    elif a == 18:
        xs, ys = xs + 1, ys - 5
    elif a == 19:
        xs, ys = xs + 3, ys - 2
    elif a in [20, 21]:
        xs, ys = xs + 4, ys - 4
    elif a == 22:
        if b == 1:
            xs, ys = xs + 2, ys - 3
        elif b == 2:
            x, xs, ys = x - 1, xs + 2, ys - 3
    elif a == 23:
        if b == 1:
            y, xs, ys = y - 1, xs - 4, ys - 7
        elif b == 2:
            x, y, xs, ys = x - 3, y - 3, xs - 4, ys - 7
    elif a == 24:
        y, xs, ys = y + 1, xs + 4, ys - 5
    elif a == 27:
        if b == 1:
            x, y, xs, ys = x - 1, y + 3, xs + 5, ys - 7
        elif b == 2:
            x, y, xs, ys = x - 3, y + 3, xs + 5, ys - 7
    elif a == 30:
        xs, ys = xs + 3, ys - 7
    elif a == 31:
        xs, ys = xs + 4, ys - 1
    elif a == 32:
        if b == 1:
            x, y, xs, ys = x - 1, y + 2, xs + 3, ys - 9
        elif b == 2:
            y, xs, ys = y + 2, xs + 3, ys - 9
    elif a == 33:
        if b == 1:
            xs, ys = xs + 4, ys - 8
        elif b == 2:
            x, xs, ys = x - 3, xs + 4, ys - 8
    elif a == 52:
        x, y, xs, ys = x + 3, y - 3, xs + 3, ys - 12
    elif a == 61 or (a == 78 and b == 2):
        y, xs, ys = y + 1, xs + 5, ys - 4
    elif a == 62:
        y, xs, ys = y + 1, xs + 3, ys - 3
    elif a == 63:
        if b == 1:
            x, y, xs, ys = x - 1, y + 1, xs + 6, ys - 3
        elif b == 2:
            x, y, xs, ys = x - 1, y + 1, xs + 1, ys - 2  
    elif a == 64:
        x, xs, ys = x - 1, xs + 7, ys - 3
    elif a == 65:
        y, xs, ys = y + 3, xs + 6, ys - 6
    elif a == 66:
        x, y, rotat, xs, ys = x - 1, y + 2, rotat - 4, xs + 5, ys - 7
    elif a == 67:
        y, xs, ys = y + 1, xs + 3, ys - 6
    elif a == 68:
        xs, ys = xs + 5, ys - 6
    elif a == 69:
        y, xs, ys = y + 1, xs + 4, ys - 1
    elif a in [70, 105]:
        if b == 1 or a == 105:
            y, xs, ys = y + 2, xs + 3, ys - 3
        elif b == 2 and a == 70:
            x, y, xs, ys = x - 1, y + 2, xs + 3, ys - 3
    elif a == 71:
        x, xs, ys = x - 1, xs + 3, ys - 3
    elif a == 72:
        x, y, xs, ys = x - 1, y + 2, xs + 6, ys - 9
    elif a == 73:
        y, xs, ys = y + 1, xs + 3, ys - 7
    elif a == 74:
        xs, ys = xs + 2, ys - 5
    elif a == 75:
        xs, ys = xs + 5, ys - 4
    elif a == 76:
        y, xs, ys = y + 1, xs + 2, ys - 6
    elif a == 77:
        xs, ys = xs + 5, ys - 2
    elif a in [78, 83]:
        y, xs, ys = y + 1, xs + 4, ys - 3
    elif a in [79, 97]:
        x, xs, ys = x - 1, xs + 4, ys - 6
    elif a == 80:
        xs, ys = xs + 7, ys - 6
    elif a == 81:
        x, y, xs, ys = x - 1, y + 1, xs + 7, ys - 5
    elif a == 82:
        x, y, xs, ys = x - 1, y + 4, xs + 5, ys - 1
    elif a == 84:
        if b == 1:
            y, xs, ys = y + 1, xs + 4, ys - 8
        elif b == 2:
            x, y, xs, ys = x - 1, y + 1, xs + 4, ys - 7
    elif a == 85:
        x, y, xs, ys = x - 1, y + 2, xs + 5, ys - 3
    elif a == 86:
        if b == 1:
            y, xs, ys = y + 4, xs + 4, ys - 15
        elif b == 2:
            x, y, xs, ys = x - 1, y + 4, xs + 4, ys - 15
    elif a == 87:
        x, y, xs, ys = x - 2, y + 3, xs + 6, ys - 13
    elif a == 88:
        x, xs, ys = x - 1, xs + 8, ys - 6
    elif a == 93:
        x, xs, ys = x - 1, xs + 3, ys - 6
    elif a == 100:
        x, y, xs, ys = x - 3, y + 1, xs - 6, ys - 4
    elif a == 101:
        y, xs, ys = y + 3, xs - 3, ys - 5
    elif a == 104:
        y, xs, ys = y + 2, xs + 4, ys - 6
    elif a == 107:
        xs, ys = xs + 5, ys - 3
    elif a == 108:
        xs, ys = xs + 7, ys - 2
    elif a == 109:
        x, y, xs, ys = x - 1, y + 2, xs + 10, ys - 4
    elif a == 110:
        y, xs, ys = y + 1, xs + 6, ys - 2
    elif a == 111:
        x, xs, ys = x - 1, xs + 5, ys - 3
    elif a == 112:
        y, xs, ys = y + 3, xs + 5, ys - 9
    elif a == 113:
        y, xs, ys = y + 1, xs + 4, ys - 10
    elif a == 114:
        y, xs, ys = y + 1, xs + 4, ys - 14
    elif a == 116:
        y, xs, ys = y + 1, xs + 7, ys - 7
    elif a == 117:
        y, xs, ys = y + 1, xs + 9, ys - 11
    elif a == 118:
        x, xs, ys = x - 1, xs + 5, ys - 8
    elif a == 119:
        y, xs, ys = y - 1, xs + 4, ys - 9
    elif a == 121:
        y, xs, ys = y + 2, xs + 6, ys - 7 
    elif a == 123:
        xs, ys = xs + 3, ys - 6
    elif a == 125:
        x, y, xs, ys = x - 2, y + 3, xs + 7, ys - 21
    elif a == 126:
        x, xs, ys = x - 1, xs - 7, ys - 6
    elif a in [126, 128]:
        x, xs, ys = x - 1, xs + 8, ys - 3
    elif a == 129:
        if b == 1:
            x, y, xs, ys, rotat = x - 1, y + 4, xs + 7, ys - 8, rotat + 6
        elif b == 2:
            x, y, xs, ys, rotat = x - 1, y + 5, xs + 7, ys - 8, rotat + 6
    elif a == 130:
        x, y, xs, ys = x - 1, y - 1, xs - 9, ys - 6
    elif a == 131:
        y, xs, ys = y + 3, xs + 9, ys - 11
    elif a == 132:
        x, y, xs, ys = x - 1, y + 8, xs + 9, ys - 11
    elif a == 133:
        x, y, xs, ys = x - 1, y + 1, xs + 8, ys - 7
    elif a == 134:
        x, y, xs, ys = x - 1, y + 1, xs + 7, ys - 7
    elif a == 135:
        x, y, xs, ys = x - 1, y + 1, xs + 9, ys - 5
    
    """xs = xs + (20 - int(fix_xs_ys(data_gc.get('xs_pupils'), lg)))
    ys = ys + (-20 - int(fix_xs_ys_neg(data_gc.get('ys_pupils'), lg)))"""
    
    try:
        return str(z), str(x), str(y), fix_rotation(str(rotat), lg), str(xs), str(ys), xskew, yskew, base, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_r_pupil, e))

def fix_eyebrows(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Transcrit les sourcils GC en GL2.
    Args:
        a: valeur des sourcils GC.
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur des sourcils GL2 et ses caractéristiques.
    """
    a = int(a)
    x = data_gc.get('x_eyebrows')
    y = data_gc.get('y_eyebrows')
    rotation = data_gc.get('rotat_eyebrows')
    xs = str(int(fix_xs_ys(data_gc.get('xs_eyebrows'), lg)) - 3)
    ys = fix_xs_ys(data_gc.get('ys_eyebrows'), lg)
    xskew, yskew = '0', '0'
    base = data_gc.get('main_eyebrows')
    line = data_gc.get('outline_eyebrows')

    if a == 0:
        z = 0
    elif 1 <= a <= 10:
        z = a + 1
    elif a == 11:
        z = 1
    elif 12 <= a:
        z = a
    
    try:
        return str(z), x, y, rotation, xs, ys, xskew, yskew, base, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_eyebrows, e))

def fix_r_eyebrow(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Transcrit le sourcil droit GC en GL2.
    Args:
        a: valeur du sourcil droit GC.
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur du sourcil droit GL2 et ses caractéristiques.
    """
    a = int(a)
    x = str(int(data_gc.get('x_r_eyebrow')) + 3)
    y = data_gc.get('y_r_eyebrow')
    rotation = data_gc.get('rotat_r_eyebrow')
    #print("xs_r_eyebrow_gc:", data_gc.get('xs_r_eyebrow'))
    xs = fix_xs_ys_neg(data_gc.get('xs_r_eyebrow'), lg)
    #print("xs_r_eyebrow_gl2_init:", fix_xs_ys(data_gc.get('xs_r_eyebrow'), lg))
    #print("xs_r_eyebrow_gl2:", xs)
    ys = fix_xs_ys(data_gc.get('ys_r_eyebrow'), lg)
    xskew, yskew = '0', '0'
    base = data_gc.get('main_r_eyebrow')
    line = data_gc.get('outline_r_eyebrow')

    if a == 0:
        z = 0
    elif 1 <= a <= 10:
        z = a + 1
    elif a == 11:
        z = 1
    elif 12 <= a:
        z = a
    
    try:
        return str(z), x, y, rotation, xs, ys, xskew, yskew, base, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_r_eyebrow, e))

def fix_mouth(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Transcrit la bouche GC en GL2.
    Args:
        a: valeur de la bouche GC.
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de la bouche GL2 et ses caractéristiques.
    """
    a = int(a)

    x = data_gc.get('x_mouth')
    y = data_gc.get('y_mouth')
    rotation = data_gc.get('rotat_mouth')
    xs = fix_xs_ys(data_gc.get('xs_mouth'), lg)
    ys = fix_xs_ys(data_gc.get('ys_mouth'), lg)
    xskew, yskew = '0', '0'
    base = data_gc.get('main_mouth')
    trim = data_gc.get('sub_mouth')
    shade = '020202'
    line = data_gc.get('outline_mouth')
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
        base = data_gc.get('sub_mouth')
        trim = data_gc.get('main_mouth')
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
        raise Exception(erreur_fct(lg, fix_mouth, e))

def fix_nose(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Transcrit le nez GC en GL2.
    Args:
        a: valeur de le nez GC.
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur du nez GL2 et ses caractéristiques.
    """
    z = a

    x = data_gc.get('x_nose')
    y = data_gc.get('y_nose')
    rotation = data_gc.get('rotat_nose')
    xs = fix_xs_ys(data_gc.get('xs_nose'), lg)
    ys = fix_xs_ys(data_gc.get('ys_nose'), lg)
    xskew, yskew = '0', '0'
    base = data_gc.get('main_nose')
    line = data_gc.get('outline_nose')
    
    try:
        return str(z), x, y, rotation, xs, ys, xskew, yskew, base, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_nose, e))
