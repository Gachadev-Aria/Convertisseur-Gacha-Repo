### ----------------------------------------------------------------------- ###
                            ### Importations ###
### ----------------------------------------------------------------------- ###

    # Importations de modules internes
from app.services.gc_gl2.fct_fix import *
from app.services.gc_gl2.fct_gc_to_gl2_body import fix_face_layer
from app.services.docjson import lb

    # Importation de module externe
from random import choice

### ----------------------------------------------------------------------- ###
                ### Fonctions de convertion pour la tête ###
### ----------------------------------------------------------------------- ###

def fix_hat(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire le chapeau GC dans GL2.
    Args:
        a: valeur du chapeau GC.
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur du chapeau (devant ou derrière) GL2 et ses caractéristiques.
    """
    a = int(a)
    z2 = 0
    x1 = x2 = fix_x_y(data_gc.get('x_hat'), 'x', lg)
    #y1 = y2 = fix_x_y(data_gc.get('y_hat'), 'y', lg)
    y1 = y2 = data_gc.get('y_hat')
    #print("y_hat", y1)
    rotation1 = rotation2 = data_gc.get('rotat_hat')
    xs1 = xs2 = fix_xs_ys(data_gc.get('xs_hat'), lg)
    ys1 = ys2 = fix_xs_ys(data_gc.get('ys_hat'), lg)
    xskew1, yskew1, xskew2, yskew2 = '0', '0', '0', '0'
    opacity1 = opacity2 = '1'
    base1 = base2 = data_gc.get('main_hat')
    trim1 = trim2 = data_gc.get('sub_hat')
    shade1 = shade2 = '020202'
    line1 = line2 = data_gc.get('outline_hat')

    if a in [0, 55, 56, 57, 58, 60, 61, 64, 113, 114, 115, 116, 119, 126, 127]:
        z1 = 0
    if 1 <= a <= 3:
        z1 = a + 1
    if a == 4:
        z1 = 1
    if 5 <= a <= 54:
        z1 = a
    if a == 59:
        z1 = 55
    if a in [62, 63]:
        z1 = 56
    if 65 <= a <= 112:
        z1 = a - 8
    if a in [117, 118]:
        z1 = a - 12
    if 120 <= a <= 125:
        z1 = a - 13
    if a == 128:
        z1 = 113

    if a == 54:
        trim1 = trim2 = data_gc.get('main_hat')
    if a == 69:
        base1 = base2 = data_gc.get('sub_hat')
        trim1 = trim2 = data_gc.get('main_hat')
    if a == 84:
        trim1 = trim2 = '181818'
    if a == 85:
        trim1 = trim2 = '272727'
    if a == 102:
        opacity1 = opacity2 = '7'
    if a in [105, 106]:
        opacity1 = opacity2 = '4'

    try:
        choice_hat = choice(['f', 'b'])
        if choice_hat == 'f':
            return (str(z1), x1, y1, rotation1, xs1, ys1, xskew1, yskew1, opacity1,
                base1, trim1, shade1, line1, str(z2), x2, y2, rotation2, xs2, ys2,
                xskew2, yskew2, opacity2, base2, trim2, shade2, line2
            )
        else:
            return (str(z2), x2, y2, rotation2, xs2, ys2, xskew2, yskew2, opacity2,
                base2, trim2, shade2, line2, str(z1), x1, y1, rotation1, xs1, ys1,
                xskew1, yskew1, opacity1, base1, trim1, shade1, line1
            )
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_hat")} {e}")

def fix_other(a: str, question: str, data_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire l'accessoire (de devant, du milieu1, du
    milieu 2 ou de derrière) GC dans GL2.
    Args:
        a: type d'accessoire (devant, milieu1, milieu2 ou derrière) GC.
        question: "Ton personnage a-t-il des oreilles humaines ou non ?"
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns: 
        tuple: valeur du l'accessoire (1, 2, 3 ou 4) GL2 et ses caractéristiques.
    """

    b = int(data_gc.get(a))
    x = fix_x_y(data_gc.get('x_' + a), 'x', lg)
    y = data_gc.get('y_' + a)
    rotation = data_gc.get('rotat_' + a)
    xs = fix_xs_ys(data_gc.get('xs_' + a), lg)
    ys = fix_xs_ys(data_gc.get('ys_' + a), lg)
    xskew, yskew = '0', '0'
    opacity = '1'
    base = data_gc.get('main_' + a)
    trim = data_gc.get('sub_' + a)
    shade = '020202'
    line = data_gc.get('outline_' + a)

    if b in [50, 197, 198, 108, 109, 112, 124, 147, 173, 178, 179, 180, 181, 182, 203, 204]:
        if question == 'non':
            z = 0
            try:
                return str(z), x, y, rotation, xs, ys, xskew, yskew, opacity, base, trim, shade, line
            except Exception as e:
                raise Exception(f"{lb.get(lg).get("fix_other")} {e}")

    acc = {
            frozenset(['29', '30', '31', '32', '33', '34', '35', '36', '158',
                '159', '160', '162', '70']): 178,
            frozenset(['37', '38', '39', '40', '41', '42', '43', '44', '163',
                '164', '165', '166', '167']): 179,
            frozenset(['45', '46', '47', '48', '49', '50', '51', '52', '168',
                '169', '170', '171', '172']): 180,
            frozenset(['53', '54', '55', '56', '57', '58', '59', '60', '173',
                '174', '175', '176', '177']): 181,
            frozenset(['61', '62', '63', '64', '65', '66', '67', '68', '178',
                '179', '180', '181', '182']): 182,
            '182': 106, '190': 60
        } # Frozenset --> coupes de cheveux inexistantes
    
    if question == 'non' and a == 'middle2' and data_gc.get('acc_middle2') == 0:
        for key_list in acc:
            if isinstance(key_list, frozenset) and data_gc.get('rear_hair') in key_list:
                z = acc[key_list]
                x, y = '-2', '8'
                xs, ys = fix_xs_ys('3', lg), fix_xs_ys('5', lg)

    elif b in [162, 190, 193, 211, 214, 216, 217, 225, 226, 227, 228, 233, 236]:
        z = 0
    elif b <= 35:
        z = b
    elif b == 36:
        z = 35
        trim = 'FFFFFF'
    elif 37 <= b <= 161:
        z = b - 1
    elif 163 <= b <= 189:
        z = b - 2
    elif a in [191, 192]:
        z = b - 3
    elif 194 <= b <= 210:
        z = b - 4
    elif a in [212, 213]:
        z = b - 5
    elif b == 215 :
        z = 209
    elif 218 <= b <= 224:
        z = b - 8
    elif 229 <= b <= 232:
        z = b - 12
    if a in [234, 235]:
        z = b - 13
    elif b == 237:
        z = 223

    if b in [38, 126, 138, 143, 145, 156, 160]:
        trim = data_gc.get('main_' + a)
    if b in [120, 123, 128, 135, 146, 147, 149, 152, 153, 157, 173, 200, 203, 206]:
        base = data_gc.get('sub_' + a)
        trim = data_gc.get('main_' + a)
    if b == 121:
        line = data_gc.get('main_' + a)
    if b == 171:
        base = data_gc.get('outline_' + a)
        trim = data_gc.get('main_' + a)
    if b == 177:
        base = 'A7ADAF'
        trim = data_gc.get('main_' + a)
    if b == 230:
        line = data_gc.get('main_' + a)
        trim = data_gc.get('outline_' + a)

    try:
        return str(z), x, y, rotation, xs, ys, xskew, yskew, opacity, base, trim, shade, line
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_other")} {e}")

def fix_glasses(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire les lunettes GC dans GL2.
    Args:
        a: valeur des lunettes GC.
        data_gc: dictionnaire des données du peronnage.
        lg: langue du personnage.
    Returns:
        tuple: valeur des lunettes (de devant ou de derrière) GL2 et ses caractéristiques.
    """
    a = int(a)
    z2 = 0
    x1 = x2 = fix_x_y(data_gc.get('x_glasses'), 'x', lg)
    y1 = y2 = fix_x_y(data_gc.get('y_glasses'), 'y', lg)
    rotation1 = rotation2 = data_gc.get('rotat_glasses')
    xs1 = xs2 = fix_xs_ys(data_gc.get('xs_glasses'), lg)
    ys1 = ys2 = fix_xs_ys(data_gc.get('ys_glasses'), lg)
    xskew1 = yskew1 = xskew2 = yskew2 = '0'
    opacity1 = opacity2 = '1'
    base1 = base2 = data_gc.get('main_glasses')
    trim1 = trim2 = data_gc.get('sub_glasses')
    shade1 = shade2 = '020202'
    line1 = line2 = data_gc.get('outline_glasses')

    if 0 <= a <= 52:
        z1 = a
    if a == 53:
        z1 = 0
    if 54 <= a:
        z1 = a - 1

    if a in [1, 18, 23, 29, 38, 52]:
        trim1 = trim2 = data_gc.get('main_glasses')
        base1 = base2 = data_gc.get('sub_glasses')
    if a == 28:
        trim1 = trim2 = choice(['4334B1', 'FA57E6'])
    
    try:
        choice_glasses = choice(['f', 'b'])
        if choice_glasses == 'f' or fix_face_layer(data_gc.get('face_layer_order'), data_gc, lg) == '2':
            return (str(z1), x1, y1, rotation1, xs1, ys1, xskew1, yskew1, opacity1,
                base1, trim1, shade1, line1, str(z2), x2, y2, rotation2, xs2, ys2,
                xskew2, yskew2, opacity2, base2, trim2, shade2, line2
            )
        else:
            return (str(z2), x2, y2, rotation2, xs2, ys2, xskew2, yskew2, opacity2,
                base2, trim2, shade2, line2, str(z1), x1, y1, rotation1, xs1, ys1,
                xskew1, yskew1, opacity1, base1, trim1, shade1, line1
            )
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_glasses")} {e}")

def fix_face_acc(a: str, data_gc: dict, question: str, lg: str) -> tuple:
    """
    Fonction permettant de transcrire l'accessoire du visage (de devant, du
    milieu ou de derrière) GC dans GL2.
    Args:
        a: type d'accessoire du visage (de devant, du milieu ou de derrière) GC.
        data_gc: dictionnaire des données du peronnage.
        question: "Le blush a-t-il la priorité sur l'ombre du visage ?"
        lg: langue du siteweb.
    Returns:
        tuple: valeur du l'accessoire du visage (de devant, de derrière, 3 ou 4) 
            GL2 et ses caractéristiques.
    """

    def blush() -> tuple:
        """
        Sous-fonction permettant de transcrire le blush GC dans GL2.
        Returns: valeur du blush (accessoire du visage 4) GL2 et ses
        caractéristiques.
        """
        dico_blush_position = {
            10: 20, 11: 15, 12: 14, 13: 10, 14: 10, 15: 6, 1: 3, 2: 2, 3: -3, 
            4: -4, 5: -6, 6: -8, 7: -13, 8: -14, 9: -15
        }

        x, rotation = '0', '0'
        y = str(dico_blush_position.get(int(data_gc.get('blush_position'))))
        xs, ys = '20', '20'
        xskew, yskew = '0', '0'
        opacity = '15'
        base = trim = line = shade = data_gc.get('main_blush')
        a = int(data_gc.get('blush'))

        if a in [1, 2, 3, 4]:
            z = a + 170
        elif a == 5:
            z = 174
            opacity = '0'
        elif a in [6, 7]:
            z = a + 169
        elif a == 8 or a == 9:
            z = 182
            if a == 9:
                opacity = '20'
        elif a == 10:
            z = 179

        z = str(z)

        return z, x, y, rotation, xs, ys, xskew, yskew, opacity, base, trim, shade, line

    def face_shadow() -> tuple:
        """
        Sous-fonction permettant de transcrire l'ombre du visage GC dans GL2.
        Returns: valeur de l'ombre du visage (accessoire du visage 4) GL2 
        et ses caractéristiques.
        """
        x, y, rotation = '0', '0', '0'
        xs, ys = '20', '20'
        xskew, yskew = '0', '0'
        base = trim = line = shade = '020202'
        a = int(data_gc.get('face_shadow'))

        if a in [1, 2]:
            z = a + 200
            opacity = '7'
        elif a == 3:
            z = 201
            opacity = '9'
        elif a == 4:
            z = 204
            opacity = '12'
        elif a == 5:
            z = 202
            opacity = '10'
        elif a == 6:
            z = 202
            opacity = '13'
        elif a == 7:
            z = 205
            opacity = '17'
        elif a == 8:
            z = 204
            opacity = '20'
        elif a == 9:
            z = 205
            opacity = '20'
        elif a == 10:
            z = 206
            opacity = '20'

        z = str(z)

        return z, x, y, rotation, xs, ys, xskew, yskew, opacity, base, trim, shade, line

    def eyes() -> tuple:
        """
        Sous-fonction permettant de transcrire l'accessoire des yeux 23 ou
        13 GC dans GL2.
        Returns: valeur de l'accessoire (accessoire du visage 4) GL2
        et ses caractéristiques.
        """
        if data_gc.get('eyes') == 13:
            z = '75'
            x = data_gc.get('x_eyes')
            y = '-4'
            rotation = data_gc.get('rotat_eyes')
            xs, ys = '20', '15'
            xskew, yskew = '0', '0'
            opacity = '0'
            base = trim = line = shade = data_gc.get('main_eyes')
        elif data_gc.get('eyes') == 23:
            z = '89'
            x = str(int(data_gc.get('x_eyes')) + 1)
            y = '-3'
            rotation = data_gc.get('rotat_eyes')
            xs, ys = '20', '15'
            xskew, yskew = '0', '0'
            opacity = '0'
            base = trim = line = shade = '020202'

        return z, x, y, rotation, xs, ys, xskew, yskew, opacity, base, trim, shade, line

    def default() -> tuple:
        """
        Sous-fonction permettant de donner des valeurs pas défault.
        Returns: valeurs par défault (accessoire du visage 4) GL2.
        """
        z = '0'
        x, y, rotation = '0', '0', '0'
        xs, ys = '20', '15'
        xskew, yskew = '0', '0'
        opacity = '0'
        base = trim = line = shade = 'FFFFFF'

        return z, x, y, rotation, xs, ys, xskew, yskew, opacity, base, trim, shade, line
    
    try:
        if a == '0':
            conditions = [
                    ("Ombre du visage", lambda: int(data_gc.get('face_shadow')) != 0, face_shadow),
                    ("Blush", lambda: int(data_gc.get('blush')) != 0, blush),
                    ("Yeux", lambda: int(data_gc.get('eyes')) in [13, 23], eyes),
                    ("Default", lambda: True, default)
            ]

            if question == 'oui':
                conditions = [
                    ("Blush", lambda: int(data_gc.get('blush')) != 0, blush),
                    ("Ombre du visage", lambda: int(data_gc.get('face_shadow')) != 0, face_shadow),
                    ("Yeux", lambda: int(data_gc.get('eyes')) in [13, 23], eyes),
                    ("Default", lambda: True, default)
                ]

            for label, condition, action in conditions:
                if condition():
                    return action()
                
        else:
            b = int(data_gc.get('face_acc_' + a))
            #print(f"Coordonnées de l'accessoire {a} du visage GC:", data_gc.get('x_face_acc_' + a), data_gc.get('y_face_acc_' + a))
            if int(data_gc.get("x_face_acc_" + a)) > 20:
                x = fix_x_y(data_gc.get('x_face_acc_' + a), 'x', lg)
            else:
                x = data_gc.get("x_face_acc_" + a)
            #y = fix_x_y(data_gc.get('y_face_acc_' + a), 'y', lg)
            y = int(data_gc.get('y_face_acc_' + a))
            #print(f"Coordonnées de l'accessoire {a} du visage GL2:", x, y)
            rotation = data_gc.get('rotat_face_acc_' + a)
            xs = fix_xs_ys(data_gc.get('xs_face_acc_' + a), lg)
            ys = fix_xs_ys(data_gc.get('ys_face_acc_' + a), lg)
            xskew, yskew = '0', '0'
            opacity = '1'
            base = data_gc.get('main_face_acc_' + a)
            trim = data_gc.get('sub_face_acc_' + a)
            shade = '020202'
            line = data_gc.get('outline_face_acc_' + a)

            if b == 0:
                z = 0
            elif 1 <= b <= 12:
                z = b + 1
            elif b == 13:
                z = choice([1, 14])
            elif 14 <= b:
                z = b + 1

            if b == 36:
                line = data_gc.get('sub_face_acc_' + a)
            if b in [40, 64, 66, 84, 100, 101, 102, 110, 113, 114, 117]:
                trim = data_gc.get('main_face_acc_' + a)
                base = data_gc.get('sub_face_acc_' + a)
            if b in [42, 62, 72, 73, 78, 82, 83, 13]:
                trim = data_gc.get('outline_face_acc_' + a)
            if b == 122:
                line = data_gc.get('sub_face_acc_' + a)
                trim = data_gc.get('outline_face_acc_' + a)

            return str(z), x, y, rotation, xs, ys, xskew, yskew, opacity, base, trim, shade, line
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_face_acc")} {e}")

def fix_neck(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire l'accessoire du cou (de devant ou de
    derrière) GC dans GL2.
    Args:
        a: type de l'accessoire du cou (devant, "1" ou derrière, "2") GC.
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns: 
        tuple: valeur de l'accessoire du cou (de devant de derrière) GL2 et ses
            caractéristiques.
    """
    b = int(data_gc.get('scarf' + a))
    x, y, rotation = '0', '0', '0'
    xs, ys = '20', '20'
    xskew, yskew = '0', '0'
    opacity = '1'
    base = data_gc.get('main_scarf' + a)
    trim = data_gc.get('sub_scarf' + a)
    line = data_gc.get('outline_scarf' + a)
    shade = '020202'

    if b == 0:
        z = 0
    if 1 <= b <= 28:
        z = b
    if 30 <= b:
        z = b - 1

    if b in [32, 36, 40, 41, 56, 62, 64, 66]:
        trim = data_gc.get('main_scarf' + a)
        base = data_gc.get('sub_scarf' + a)
    if b == 67:
        shade = 'FFFFFF'
        opacity = '20'

    try:
        return str(z), x, y, rotation, xs, ys, xskew, yskew, opacity, base, trim, shade, line
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_neck")} {e}")
        
