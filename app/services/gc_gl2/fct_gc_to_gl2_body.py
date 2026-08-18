### ----------------------------------------------------------------------- ###
                            ### Importations ###
### ----------------------------------------------------------------------- ###

    # Importations de modules internes
from app.services.gc_gl2.fct_fix import *
from app.services.docjson import lb

    # Importation de module externe
import os, json

### ----------------------------------------------------------------------- ###
                    ### Fonctions de convertion du corps ###
### ----------------------------------------------------------------------- ###

def fix_height(a: str, lg: str) -> str:
    """
    Fonction permettant d'adapter la valeur de la taille GC à la taille GL2.
    11 est la taille minimum dans GC contrairement à 1 dans GL2.
    Args:
        a: valeur de la taille GC.
        lg: langue du siteweb.
    Returns:
        str: valeur de la taille GL2.
    """
    if int(a) > 10:
        z = int(a) - 10
    else:
        z = int(a) + 10
    try:
        return str(z)
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_height")} {e}")
    
def fix_xs_height(a: str, lg: str) -> str:
    """
    Fonction permettant d'adapter la valeur de l'échelle de la  taille GC 
    à celle GL2.
    Args:
        a: valeur de l'échelle de la taille GC.
        lg: langue du siteweb.
    Returns:
        str: valeur de l'échelle de la taille GL2
    """
    dico_xs_height = { 
        25: 1, 24: 2, 23: 3, 22: 4, 21: 5, 11: 6, 12: 7, 13: 8, 14: 9, 15: 10, 
        16: 11, 17: 12, 18: 13, 19: 14, 20: 15, 1: 16, 2: 17, 3: 18, 4: 19, 
        5: 20, 6: 21, 7: 22, 8: 23, 9: 24, 10: 25, 26: 26, 27: 27, 28: 28, 29: 29, 
        30: 30
    }

    xs_height = round((dico_xs_height.get(int(a)) / 30) * 20)

    try:
        return str(xs_height)
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_xs_height")} {e}")

def fix_skin_colors(data_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant retourner les couleurs de la peau GC dans GL2.
    Args:
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: codes hexadécimaux des couleurs de la peau.
    """
    base = data_gc.get('main_skin')
    trim = fix_trim_skin(base, lg)
    line = data_gc.get('outline_skin')

    try:
        return base, trim, line
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_skin_colors")} {e}")

def fix_headshape(a: str, lg: str) -> str:
    """
    Fonction permettant d'adapter la valeur du menton GC à la forme de la tête
    GL2.
    Il existe seulement 5 mentons transcribles dans GL2.
    Args:
        a: valeur du menton GC.
        lg: langue du siteweb.
    Returns:
        str: valeur de la forme de la tête GL2.
    """

    dico_headshape = { 1: 2, 2: 4, 3: 6, 4: 8, 10: 9 }

    if int(a) == 5 or int(a) == 7 or int(a) == 8 or int(a) == 9:
        z = 2
    else:
        z = str(dico_headshape.get(int(a)))
    try:
        return str(z)
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_headshape")} {e}")

def fix_ears(question: str, data_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant de déterminer la valeur des oreilles GL2 grâce aux à
    certaines caractéristiques GC.
    Args:
        question: "Le personnage a-t-il des oreilles humaines ou non ?"
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeurs des oreilles et leurs caractéristiques GL2.
    """
    z1 = z2 = 1
    x1 = x2 = y1 = y2 = '0'
    rotation1 = rotation2 = '0'
    xs1 = ys1 = ys2 = '20'
    xs2 = '-15'
    xskew1 = yskew1 = xskew2 = yskew2 = '0'
    base1 = base2 = data_gc.get('main_skin')
    trim1 = trim2 = fix_trim_skin(base1, lg)
    shade1 = shade2 = '202020'
    line1 = line2 = data_gc.get('outline_skin')
    opacity1 = opacity2 = '5'

    type_acc = ['acc_top', 'acc_middle1', 'acc_middle2', 'acc_bottom']

    if question == 'non':
        if any(int(data_gc.get(key)) in {197, 198} for key in type_acc):
            for key in type_acc:
                if int(data_gc.get(key)) in [197, 198]:
                    z1 = z2 = int(data_gc.get(key)) - 187
                    x1 = data_gc.get('x_' + key)
                    y2 = data_gc.get('y_' + key)
                    x1, y2 = str(-int(x1)), y1
                    rotation1 = data_gc.get('rotat_' + key)
                    xs1 = fix_xs_ys(data_gc.get('xs_' + key), lg)
                    ys1 = ys2 = fix_xs_ys(data_gc.get('ys_' + key), lg)
                    xs2 = str(int(fix_xs_ys(data_gc.get('xs_' + key), lg)) - 35)
                    rotation2 = str(360 - int(data_gc.get('rotat_' + key)))
                    base1 = base2 = data_gc.get('main_' + key)
                    trim1 = trim2 = data_gc.get('trim_' + key)
                    shade1 = shade2 = '202020'
                    line1 = line2 = data_gc.get('outline_' + key)
                    opacity1 = opacity2 = '2'

        acc = {'108': 92, '109': 94, '112': 96}
        if data_gc.get('acc_middle2') in acc or data_gc.get('acc_middle2') == '124':
            if data_gc.get('acc_middle2') in acc:
                z1 = z2 = acc.get(data_gc.get('acc_middle2'))
                opacity1 = opacity2 = '5'
            elif data_gc.get('acc_middle2') == '124':
                z1, z2 = 98, 99
                opacity1 = opacity2 = 20

            x1 = data_gc.get('x_acc_middle2')
            x2 = str(-int(data_gc.get('x_acc_middle2')) - 25)
            y1 = y2 = data_gc.get('y_acc_middle2')
            rotation1 = data_gc.get('rotat_acc_middle2')
            xs1 = fix_xs_ys(data_gc.get('xs_acc_middle2'))
            ys1 = ys2 = fix_xs_ys(data_gc.get('ys_acc_middle2'))
            rotation2 = str(360 - int(data_gc.get('rotat_acc_middle2')))
            xs2 = str(int(fix_xs_ys(data_gc.get('xs_acc_middle2'), lg)) - 35)
            base1 = base2 = data_gc.get('main_acc_middle2')
            trim1 = trim2 = 'FFFFFF'
            shade1 = shade2 = data_gc.get('sub_acc_middle2')
            line1 = line2 = data_gc.get('outline_acc_middle2')

        type_acc1 = ['acc_top', 'acc_middle1', 'acc_middle2']
        acc = {
            '147': 78, '173': 79, '178': 88, '179': 118, '180': 122, '181': 114, '182': 106
            } # acc 214 impossible
        if any(data_gc.get(key) in acc for key in type_acc1):
            for key in type_acc1:
                if data_gc.get(key) in acc:
                    z1 = z2 = acc.get(data_gc.get(key))
                    x1 = data_gc.get('x_' + key)
                    y1 = y2 = data_gc.get('y_' + key)
                    rotation1 = data_gc.get('rotat_' + key)
                    xs1 = fix_xs_ys(data_gc.get('xs_' + key), lg)
                    ys1 = ys2 = fix_xs_ys(data_gc.get('ys_' + key), lg)
                    x2 = str(-int(data_gc.get('x_' + key)))
                    rotation2 = str(360 - int(data_gc.get('rotat_' + key)))
                    xs2 = str(int(fix_xs_ys(data_gc.get('xs_' + key), lg)) - 35)
                    base1 = base2 = data_gc.get('main_' + key)
                    trim1 = trim2 = data_gc.get('sub_' + key)
                    shade1 = shade2 = '202020'
                    line1 = line2 = data_gc.get('outline_' + key)
                    opacity1 = opacity2 = '5'
                    break

        if any(data_gc.get(key) in {'203', '204', '50'} for key in type_acc):
            for key in type_acc:
                if data_gc.get(key) in ['203', '204', '50']:
                    if data_gc.get(key) == '203':
                        z1, z2 = 100, 103
                    elif data_gc.get(key) == '204':
                        z1, z2 = 102, 101
                    elif data_gc.get(key) == '50':
                        z1, z2 = 86, 87
                    x1 = data_gc.get('x_' + key)
                    y1 = data_gc.get('y_' + key)
                    y2 = str(int(data_gc.get('y_' + key)) - 35)
                    rotation1  = data_gc.get('rotat_' + key)
                    xs1 = fix_xs_ys(data_gc.get('xs_' + key))
                    ys1 = ys2 = fix_xs_ys(data_gc.get('ys_' + key), lg)
                    x2 = str(-int(data_gc.get('x_' + key)))
                    rotation2 = str(360 - int(data_gc.get('rotat_' + key)))
                    xs2 = str(int(fix_xs_ys(data_gc.get('xs_' + key), lg)) - 35)
                    base1 = base2 = data_gc.get('main_' + key)
                    trim1 = trim2 = data_gc.get('sub_' + key)
                    shade1 = shade2 = '202020'
                    line1 = line2 = data_gc.get('outline_' + key)
                    opacity1 = opacity2 = '5'
                    break

        acc = {
            frozenset(['29', '30', '31', '32', '33', '34', '35', '36', '158',
                '159', '160', '162', '70']): 88,
            frozenset(['37', '38', '39', '40', '41', '42', '43', '44', '163',
                '164', '165', '166', '167']): 118,
            frozenset(['45', '46', '47', '48', '49', '50', '51', '52', '168',
                '169', '170', '171', '172']): 122,
            frozenset(['53', '54', '55', '56', '57', '58', '59', '60', '173',
                '174', '175', '176', '177']): 114,
            frozenset(['61', '62', '63', '64', '65', '66', '67', '68', '178',
                '179', '180', '181', '182']): 106,
            '182': 106, '190': 60
        } # Frozenset --> coupes de cheveux inexistantes

        for key_list in acc:
            if isinstance(key_list, frozenset) and data_gc.get('rear_hair') in key_list:
                z1 = z2 = acc[key_list]
                key = 'rear_hair'
            elif data_gc.get('rear_hair') == key_list:
                z1 = z2 = acc[key_list]

            key = 'rear_hair'
            x1 = x2 = y1 = y2 = '0'
            rotation1 = rotation2 = '0'
            xs1 = ys1 = ys2 = '20'
            xs2 = '-15'
            base1 = base2 = data_gc.get('main_' + key)
            trim1 = trim2 = "F5CCDC"
            shade1 = shade2 = '202020'
            line1 = line2 = data_gc.get('outline_' + key)
            opacity1 = opacity2 = '5'

    try:
        return (str(z1), str(z2), x1, x2, y1, y2, rotation1, rotation2, xs1, xs2,
            ys1, ys2, xskew1, xskew2, yskew1, yskew2, base1, base2, trim1, trim2,
            shade1, shade2, line1, line2, opacity1, opacity2
        )
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_ears")} {e}")

def fix_shadow(shadow: str, data_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant d'adapter l'ombre GC à celle GL2.
    Toutes les ombres GC sont la 1ère ombre GL2.
    Args:
        shadow: valeur de l'ombre GC.
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: caractéristiques de l'ombre GL2.
    """
    a = int(shadow)
    base = data_gc.get('main_shadow')
    z = '0'
    x, y, rotation = '-5', '0', '0'
    xs = ys = '20'
    opacity = '10'
    xskew = yskew = '0'

    if a > 0:
        z = '1'
        if a == 2:
            xs = '30'
        elif a == 3:
            xs = '40'
            ys = '24'
        elif a == 4:
            x = '-30'
            xs = '35'
        elif a == 5:
            x = '-40'
            xs, ys = '40', '24'
        elif a == 6:
            x = '30'
            xs  = '35'
        elif a == 7:
            x = '40'
            xs, ys = '40', '24'
        elif a == 8:
            xs, ys = '16', '12'
            opacity = '4'
        elif a == 9:
            xs = ys = '16'
            opacity = '4'
        elif a == 10:
            opacity = '5'
        elif a == 11:
            opacity = '15'
        elif a == 12:
            xs = '30'
            opacity = '15'
        elif a == 13:
            xs, ys = '40', '24'
            opacity = '15'
        elif a == 15:
            x = '-40'
            xs, ys = '40', '24'
            opacity = '15'
        elif a == 16:
            x = '40'
            xs, ys = '40', '24'
            opacity = '15'
        elif a == 17:
            x, y = '42', '3'
            xs = ys = '40'
            xskew = '-30'
            yskew = '10'
        elif a == 18:
            x, y = '-43', '3'
            xs = ys = '40'
            xskew = '30'
            yskew = '-10'
        elif a == 19:
            x, y = '42', '-3'
            xs = ys = '40'
            xskew = '30'
            yskew = '-10'
        elif a == 20:
            x, y = '-42', '-3'
            xs = ys = '40'
            xskew = '-30'
            yskew = '10'

    try:
        return str(z), x, y, rotation, xs, ys, opacity, xskew, yskew, base
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_shadow")} {e}")

def fix_hand(r: str, l: str, data_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant d'adapter la valeur des mains droite et gauche GC dans GL2.
    Args:
        r: valeur de la main droite GC.
        l: valeur de la main gauche GC.
        data_gc: dictionnaire des éléments du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur des mains droite et gauche GL2.
    """
    x_l = x_r = y_l = y_r = rotation_l = rotation_r = '0'
    ys_l = ys_r = xs_l = xs_r = '20'
   
    if 1 <= int(r) <= 12:
        z_r = int(r)
    if 1 <= int(l) <= 12:
        z_l = int(l)
    if 13 <= int(l) <= 22:
        z_l = int(l) - 11
        rotation_l = '45'
        xs_l = '-20'
    if 13 <= int(r) <= 22:
        z_r = int(r) - 11
        rotation_r = '45'
        xs_r = '-20'

    try:
        return (str(z_l), str(z_r), x_r, x_l, y_r, y_l, rotation_l, rotation_r,
            xs_r, xs_l, ys_r, ys_l
        )
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_hand")} {e}")

def fix_forearms(question_l: str, question_r: str, data_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant de positionner les avant-bras droit et gauche GC dans GL2.
    Args:
        question_l: "S'il n'a pas l'avant-bras de devant, les vêtements sont-ils présents ?"
        question_r: "S'il n'a pas l'avant-bras de derrière, les vêtements sont-ils présents ?"
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: caractéristiques des avant-bras droit et gauche GL2.
    """
    x_l, y_l, rotat_l = '1', '0', '0'
    xs_l, ys_l = '20', '20'
    xskew_l, yskew_l = '0', '0'

    x_r, y_r, rotat_r = '-1', '0', '0'
    xs_r, ys_r = '-20', '20'
    xskew_r, yskew_r = '0', '0'

    if data_gc.get('display_hand') == '0' and question_l == 'oui':
        xs_l, ys_l = '0', '0'
    if data_gc.get('display_back_hand') == '0' and question_r == 'oui':
        xs_r, ys_r = '0', '0'

    try:
        return (x_l, x_r, y_l, y_r, rotat_l, rotat_r, xs_l, xs_r, ys_l, ys_r,
            xskew_l, xskew_r, yskew_l, yskew_r
        )
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_forearms")} {e}")

def fix_arms(question_l_arm: str, question_r_arm: str, data_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant de positionner les bras droit et gauche GC dans GL2.
    Args:
        question_l_arm: "S'il n'a pas le bras de devant, les vêtements sont-ils présents ?"
        question_r_arm: "S'il n'a pas le bras de derrière, les vêtements sont-ils présents ?"
        lg: langue du siteweb.
    Returns:
        tuple: caractéristiques des bras droit et gauche GL2.
    """
    x_l, y_l, rotat_l = '1', '0', '0'
    xs_l, ys_l = '20', '20'
    xskew_l, yskew_l = '0', '0'

    x_r, y_r, rotat_r = '0', '0', '0'
    xs_r, ys_r = '-20', '20'
    xskew_r, yskew_r = '0', '0'

    xskew_r, yskew_r = '0', '0'

    if data_gc.get('display_shoulder') == '0' and question_l_arm == 'oui':
        xs_l, ys_l = '0', '0'
    if data_gc.get('display_back_shoulder') == '0' and question_r_arm == 'oui':
        xs_r, ys_r = '0', '0'

    try:
        return (x_l, x_r, y_l, y_r, rotat_l, rotat_r, xs_l, xs_r, ys_l, ys_r,
            xskew_l, xskew_r, yskew_l, yskew_r
        )
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_arms")} {e}")

def fix_thighs(question_l: str, question_r: str, data_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant de positionner les cuisses droite et gauche GC dans GL2.
    ARgs:
        question_l: "S'il n'a pas la cuisse de devant, les vêtements sont-ils présents ?"
        question_r: "S'il n'a pas la cuisse de derrière, les vêtements sont-ils présents ?"
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: caractéristiques des cuisses droite et gauche GL2.
    """
    x_l, y_l, rotat_l = '0', '0', '0'
    xs_l, ys_l = '20', '20'
    xskew_l, yskew_l = '-1', '0'

    x_r, y_r, rotat_r = '-1', '0', '0'
    xs_r, ys_r = '20', '20'
    xskew_r, yskew_r = '5', '0'

    if data_gc.get('display_thigh') == '0' and question_l == 'oui':
        xs_l, ys_l = '0', '0'
    if data_gc.get('display_back_thigh') == '0' and question_r == 'oui':
        xs_r, ys_r = '0', '0'

    try:
        return (x_l, x_r, y_l, y_r, rotat_l, rotat_r, xs_l, xs_r, ys_l, ys_r,
            xskew_l, xskew_r, yskew_l, yskew_r
        )
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_thighs")} {e}")

def fix_calfs(question_l_calf: str, question_r_calf: str, data_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant de positionner les mollets droit et gauche GC dans GL2.
    Args:
        question_l_calf: "S'il n'a pas le mollet de devant, les vêtements sont-ils présents ?"
        question_r_calf: "S'il n'a pas le mollet de derrière, les vêtements sont-ils présents ?"
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: caractéristiques des mollets droit et gauche GL2.
    """
    x_l, y_l, rotat_l = '-1', '0', '0'
    xs_l, ys_l = '20', '20'
    xskew_l, yskew_l = '-3', '0'

    x_r, y_r, rotat_r = '-1', '0', '2'
    xs_r, ys_r = '20', '20'
    xskew_r, yskew_r = '5', '0'

    if data_gc.get('display_foot') == '0' and question_l_calf == 'oui':
        xs_l, ys_l = '0', '0'
    if data_gc.get('display_back_foot') == '0' and question_r_calf == 'oui':
        xs_r, ys_r = '0', '0'

    try:
        return (x_l, x_r, y_l, y_r, rotat_l, rotat_r, xs_l, xs_r, ys_l, ys_r,
            xskew_l, xskew_r, yskew_l, yskew_r
        )
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_calfs")} {e}")

def fix_head(question: str, data_gc: dict, lg) -> tuple:
    """
    Fonction permettant de positionner la tête GC dans GL2.
    Args:
        question: "Si sa tête n'est pas présente, les cheveux, le visage et les accessoires sont-ils présents ?"
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: caractéristiques de la tête GL2.
    """
    x, y = '0', '0'
    xskew, yskew = '0', '0'
    xs = ys = fix_xs_head(data_gc.get('xs_head'), lg)
    rotation = fix_head_rotation(data_gc.get('rotat_head'), data_gc, lg)

    if 7 <= int(data_gc.get('rotat_head')) <= 17:
        xs = str(-int(xs))

    if data_gc.get('display_head') == '0' and question == 'oui':
        xs, ys = '0', '0'

    try:
        return x, y, rotation, xs, ys, xskew, yskew
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_head")} {e}")

def fix_torso(question: str, data_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant de positionner le torse GC dans GL2.
    Args:
        question: "Si le torse n'est pas présent, les vêtements sont-ils
            présents ?"
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: caractéristiques du torse GL2.
    """
    x, y, rotat = '0', '0', '0'
    xs, ys = '20', '20'
    xskew, yskew = '0', '0'

    if data_gc.get('display_torso') == '0' and question == 'oui':
        xs, ys = '0', '0'

    try:   
        return x, y, rotat, xs, ys, xskew, yskew
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_torso")} {e}")

def fix_blink(a: str, lg: str) -> str:
    """
    Fonction permettant d'adapter la valeur du clignement des yeux GC à
    celle GL2.
    Args:
        a: valeur du clignement GC.
        lg: langue du siteweb.
    Returns:
        str: valeur du clignement GL2.
    """
    dico_blink = { 0: 0, 5: 5, 3: 4, 2: 3, 1: 1, 4: 2, 6: 6 }

    try:
        return str(dico_blink.get(int(a), 0))
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_blink")} {e}")

def fix_ani_hair_cape_tail_wings(a: str, lg: str) -> str:
    """
    Fonction permettant d'adapter la valeur de l'animation des cheveux de devant
    et de derrière, de la cape,  de la queue et des ailes à celle GL2.
    Args:
        a: valeur de l'animation des cheveux de devant ou de derrière, de la cape, de la queue ou des ailes GC.
        lg: langue du siteweb.
    Returns:
        str: valeur de l'animation des cheveux de devant ou de derrière, de la
            cape, de la queue ou des ailes GL2.
    """
    dico_ani_hair_cape_tail_wings = { 0: 0, 3: 3, 5: 2, 7: 3 }

    try:
        return str(dico_ani_hair_cape_tail_wings.get(int(a), 6))
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_ani_cape_tail_wings")} {e}")

def fix_skin_display(data_gc: dict, lg: str) -> str:
    """
    Fonction permettant traduire l'affichage ou non du corps GC dans GL2.
    Args:
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        str: valeur de l'affichage ou non du corps dans GL2.
    """
    skin_display = 0
    display = [
        int(data_gc.get('display_body')), int(data_gc.get('display_shoulder')),
        int(data_gc.get('display_hand')),
        int(data_gc.get('display_back_shoulder')),
        int(data_gc.get('display_back_hand')),
        int(data_gc.get('display_thigh')), int(data_gc.get('display_foot')),
        int(data_gc.get('display_back_thigh')),
        int(data_gc.get('display_back_foot'))]

    if display == [1, 0, 0, 0, 0, 1, 1, 1, 1]:
        skin_display = 1
    elif display == [1, 1, 1, 1, 1, 0, 0, 0, 0]:
        skin_display = 2
    elif display == [0, 1, 1, 1, 1, 1, 1, 1, 1]:
        skin_display = 3
    elif display == [1, 0, 0, 1, 1, 0, 0, 1, 1]:
        skin_display = 4
    elif display == [1, 1, 1, 0, 0, 1, 1, 0, 0]:
        skin_display = 5
    elif display == [1, 0, 0, 1, 1, 1, 1, 1, 1]:
        skin_display = 6
    elif display == [1, 1, 0, 1, 1, 1, 1, 1, 1]:
        skin_display = 7
    elif display == [1, 1, 1, 0, 0, 1, 1, 1, 1]:
        skin_display = 8
    elif display == [1, 1, 1, 1, 0, 1, 1, 1, 1]:
        skin_display = 9
    elif display == [1, 1, 1, 1, 1, 0, 0, 1, 1]:
        skin_display = 10
    elif display == [1, 1, 1, 1, 1, 1, 0, 1, 1]:
        skin_display = 11
    elif display == [1, 1, 1, 1, 1, 1, 1, 0, 0]:
        skin_display = 12
    elif display == [1, 1, 1, 1, 1, 1, 1, 1, 0]:
        skin_display = 13
    elif display == [1, 0, 0, 0, 0, 0, 0, 0, 0]:
        skin_display = 14
    elif display == [0, 0, 0, 0, 0, 0, 0, 0, 0]:
        skin_display = 15

    try:
        return str(skin_display)
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_skin_display")}: {e}")

def fix_face_layer(a: str, data_gc: dict, lg: str) -> str:
    """
    Fonction permettant traduire l'affichage des parties du viasge GC dans GL2.
    Args:
        a: valeur de l'affichage des parties du visage.
        data_gc: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        str: valeur de l'affichage des parties du visage GL2.
    """
    dico_face_layer = { 1: 3, 2: 1, 3: 2 }

    try:
        if data_gc.get('face_acc_bottom') != '0':
            return '1'
        else:
            return str(dico_face_layer.get(int(a), None))
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_face_layer")} {e}")

def fix_line_opacity(a: str, lg: str) -> str:
    """
    Fonction permettant traduire l'affichage des lignes de dessin GC dans GL2.
    Args:
        a: valeur binaire de la présence ou non des outlines.
        lg: langue du siteweb.
    Returns:
        str: valeur de l'opacité des lignes GL2.
    """
    try:
        if a == '0':
            line_opacity = '0'
        else:
            line_opacity = '20'
        return line_opacity
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_line_opacity")} {e}")

def custom_pose(a: str, questions: dict, data_gc: dict, lg: str) -> str:
    """
    Fonction permettant traduire la pose GC dans GL2.
    Args:
        a: valeur de la pose.
        questions: réponses aux questions concernant le corps.
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        str: caractéristiques de la pose GL2.
    """
    
    try:
        current_dir = os.path.dirname(os.path.abspath(__file__))
        static_dir = os.path.join(current_dir, '..', '..', 'static')
        fichier_path = os.path.join(static_dir, 'convertion', 'GC_poses.json')
        fichier_path = os.path.normpath(fichier_path)

        with open(fichier_path, "r", encoding="utf-8-sig") as fichier:
            contenu = json.load(fichier)
        
        if int(a) > 32:
            a = "1"
            
        pose_base = contenu.get(a)
        
        liste_code_pose = pose_base.split('|')

        attributs_pose = [
            "pose_layer", "l_hand", "r_hand", "x_l_hand", "y_l_hand",
            "rotat_l_hand", "xs_l_hand", "ys_l_hand", "x_r_hand", "y_r_hand",
            "rotat_r_hand", "xs_r_hand", "ys_r_hand", "x_l_forearm", "y_forearm",
            "rotat_l_forearm", "xs_l_forearm", "ys_l_forearm", "x_r_forearm",
            "y_r_forearm", "rotat_r_forearm", "xs_r_forearm", "ys_r_forearm",
            "x_l_arm", "y_l_arm", "rotat_arm", "xs_l_arm", "ys_l_arm", "x_r_arm",
            "y_r_arm", "rotat_r_arm", "xs_r_arm", "ys_r_arm", "x_l_thigh",
            "y_l_thigh", "rotat_l_thigh", "xs_l_thigh", "ys_l_thigh", "x_r_thigh",
            "y_r_thigh", "rotat_r_thigh", "xs_r_thigh", "ys_r_thigh", "x_l_calf",
            "y_l_calf", "rotat_l_calf", "xs_l_calf", "ys_l_calf", "x_r_calf",
            "y_r_calf", "rotat_r_calf", "xs_r_calf", "ys_r_calf", "x_head",
            "y_head", "rotat_head", "x_torso", "y_torso", "rotat_torso", "xs_torso",
            "ys_torso", "xskew_l_forearm", "yskew_l_forearm", "xskew_r_forearm",
            "yskew_r_forearm", "x_skew_l_arm", "yskew_l_arm", "x_skew_r_arm",
            "yskew_r_arm", "xskew_l_thigh", "yskew_l_thigh", "xskew_r_thigh",
            "yskew_r_thigh", "xskew_l_calf", "yskew_l_calf", "xskew_r_calf",
            "yskew_r_calf", "xskew_head", "yskew_head", "xskew_torso",
            "yskew_torso"
        ]

        data_poses = dict(zip(attributs_pose, liste_code_pose))

        (l_hand, r_hand, x_r_hand, x_l_hand, y_r_hand, y_l_hand, rotat_l_hand,
            rotat_r_hand, xs_r_hand, xs_l_hand, ys_r_hand, ys_l_hand
        ) = fix_hand(data_gc.get('r_hand'), data_gc.get('l_hand'), data_gc, lg)

        data_poses["l_hand"] = l_hand
        data_poses["r_hand"] = r_hand
        data_poses["rotat_l_hand"] = rotat_l_hand
        data_poses["rotat_r_hand"] = rotat_r_hand
        data_poses["xs_r_hand"] = xs_r_hand
        data_poses["ys_l_hand"] = ys_l_hand

        if questions.get('l_forearm') == 'oui' and data_gc.get('display_shoulder') == '0':
            data_poses["xs_l_forearm"] = '0'
        if questions.get('r_forearm') == 'oui' and data_gc.get('display_back_shoulder') == '0':
            data_poses["xs_r_forearm"] = '0'
        if questions.get('l_arm') == 'oui' and data_gc.get('display_hand') == '0':
            data_poses["xs_l_arm"] = '0'
        if questions.get('r_arm') == 'oui' and data_gc.get('display_back_hand') == '0':
            data_poses["xs_r_arm"] = '0'
        if questions.get('l_thigh') == 'oui' and data_gc.get('display_thigh') == '0':
            data_poses["xs_l_thigh"] = '0'
        if questions.get('r_thigh') == 'oui' and data_gc.get('display_back_thigh') == '0':
            data_poses["xs_r_thigh"] = '0'
        if questions.get('l_calf') == 'oui' and data_gc.get('display_calf') == '0':
            data_poses["xs_l_calf"] = '0'
        if questions.get('r_calf') == 'oui' and data_gc.get('display_back_calf') == '0':
            data_poses["xs_r_calf"] = '0'

        liste_code_pose_final = []

        for key in attributs_pose:
            liste_code_pose_final.append(data_poses[key])

        code_pose_final = "|".join(e for e in liste_code_pose_final)

        return code_pose_final
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("custom_pose")} {e}")
