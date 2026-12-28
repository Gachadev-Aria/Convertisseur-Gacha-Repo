### ----------------------------------------------------------------------- ###
                            ### Importations ###
### ----------------------------------------------------------------------- ###

    # Importations de fonctions et de dictionnaires
from app.services.gc_gl2.fct_fix import fix_xs_ys, fix_xs_head, fix_trim_skin
from app.services.gc_gl2.fct_fix import fix_head_rotation
from app.services import GC_GL2_POSES, ATTRIBUTS_POSES, erreur_fct

### ----------------------------------------------------------------------- ###
                    ### Fonctions de convertion du corps ###
### ----------------------------------------------------------------------- ###

def fix_height(a: str, lg: str) -> str:
    """
    Adapte la valeur de la taille GC à la taille GL2.
    Args:
        a: valeur de la taille GC.
        lg: langue du site web.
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
        raise Exception(erreur_fct(lg, fix_height, e))
    
def fix_xs_height(a: str, lg: str) -> str:
    """
    Adapte la valeur de l'échelle de la taille GC à celle GL2.
    Args:
        a: valeur de l'échelle de la taille GC.
        lg: langue du site web.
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
        raise Exception(erreur_fct(lg, fix_xs_height, e))

def fix_skin_colors(data_gc: dict[str, str], lg: str) -> tuple[str, str, str]:
    """
    Retourne les couleurs de la peau GC dans GL2.
    Args:
        data_gc: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: codes hexadécimaux des couleurs de la peau.
    """
    base = data_gc.get('main_skin')
    trim = fix_trim_skin(base, lg)
    line = data_gc.get('outline_skin')

    try:
        return base, trim, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_skin_colors, e))

def fix_headshape(a: str, lg: str) -> str:
    """
    Adapte la valeur du menton GC à la forme de la tête GL2.
    Args:
        a: valeur du menton GC.
        lg: langue du site web.
    Returns:
        str: valeur de la forme de la tête GL2.
    """

    dico_headshape = { 1: 2, 2: 4, 3: 6, 4: 8, 10: 9 }

    if int(a) in [5, 7, 8, 9]:
        z = 2
    else:
        z = str(dico_headshape.get(int(a)))
    try:
        return str(z)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_headshape, e))

def fix_ears(question: str, data_gc: dict[str, str], lg: str) -> tuple:
    """
    Détermine la valeur des oreilles GL2 grâce aux à certaines caractéristiques GC.
    Args:
        question: "Le personnage a-t-il des oreilles humaines ou non ?"
        data_gc: dictionnaire des données du personnage.
        lg: langue du site web.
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
            '190': 60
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
        raise Exception(erreur_fct(lg, fix_ears, e))

def fix_shadow(shadow: str, data_gc: dict, lg: str) -> tuple:
    """
    Adapte l'ombre GC à celle GL2.
    Args:
        shadow: valeur de l'ombre GC.
        data_gc: dictionnaire des données du personnage.
        lg: langue du site web.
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
        raise Exception(erreur_fct(lg, fix_shadow, e))

def fix_hand(h: str, lg: str) -> tuple:
    """
    Adapte la valeur de la main GC dans GL2.
    Args:
        h: valeur de la main GC.
        lg: langue du site web.
    Returns:
        tuple: valeur des mains droite et gauche GL2.
    """
    x, y, rotation = '0', '0', '0'
    xs, ys = '20', '20'
   
    if 1 <= int(h) <= 12:
        z = int(h)
    elif 13 <= int(h) <= 22:
        z = int(h) - 11
        rotation = '45'
        xs = '-20'

    try:
        return str(z), x, y, rotation, xs, ys
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_hand, e))

def fix_forearms(question_l: str, question_r: str, data_gc: dict[str, str], lg: str) -> tuple:
    """
    Positionne les avant-bras droit et gauche GC dans GL2.
    Args:
        question_l: "S'il n'a pas l'avant-bras de devant, les vêtements sont-ils présents ?"
        question_r: "S'il n'a pas l'avant-bras de derrière, les vêtements sont-ils présents ?"
        data_gc: dictionnaire des données du personnage.
        lg: langue du site web.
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
        raise Exception(erreur_fct(lg, fix_forearms, e))

def fix_arms(question_l_arm: str, question_r_arm: str, data_gc: dict[str, str], lg: str) -> tuple:
    """
    Fonction permettant de positionner les bras droit et gauche GC dans GL2.
    Args:
        question_l_arm: "S'il n'a pas le bras de devant, les vêtements sont-ils présents ?"
        question_r_arm: "S'il n'a pas le bras de derrière, les vêtements sont-ils présents ?"
        lg: langue du site web.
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
        raise Exception(erreur_fct(lg, fix_arms, e))

def fix_thighs(question_l: str, question_r: str, data_gc: dict[str, str], lg: str) -> tuple:
    """
    Fonction permettant de positionner les cuisses droite et gauche GC dans GL2.
    ARgs:
        question_l: "S'il n'a pas la cuisse de devant, les vêtements sont-ils présents ?"
        question_r: "S'il n'a pas la cuisse de derrière, les vêtements sont-ils présents ?"
        data_gc: dictionnaire des données du personnage.
        lg: langue du site web.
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
        raise Exception(erreur_fct(lg, fix_thighs, e))

def fix_calfs(question_l_calf: str, question_r_calf: str, data_gc: dict[str, str], lg: str) -> tuple:
    """
    Fonction permettant de positionner les mollets droit et gauche GC dans GL2.
    Args:
        question_l_calf: "S'il n'a pas le mollet de devant, les vêtements sont-ils présents ?"
        question_r_calf: "S'il n'a pas le mollet de derrière, les vêtements sont-ils présents ?"
        data_gc: dictionnaire des données du personnage.
        lg: langue du site web.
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
        raise Exception(erreur_fct(lg, fix_calfs, e))

def fix_head(question: str, data_gc: dict[str, str], lg) -> tuple:
    """
    Positionne la tête GC dans GL2.
    Args:
        question: "Si sa tête n'est pas présente, les cheveux, le visage et les accessoires sont-ils présents ?"
        data_gc: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        tuple: caractéristiques de la tête GL2.
    """
    x, y = '0', '0'
    xskew, yskew = '0', '0'
    xs = ys = fix_xs_head(data_gc.get('xs_head'), lg)
    rotation = fix_head_rotation(data_gc.get('rotat_head'), lg)

    if 7 <= int(data_gc.get('rotat_head')) <= 17:
        xs = str(-int(xs))

    if data_gc.get('display_head') == '0' and question == 'oui':
        xs, ys = '0', '0'

    try:
        return x, y, rotation, xs, ys, xskew, yskew
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_head, e))

def fix_torso(question: str, data_gc: dict[str, str], lg: str) -> tuple:
    """
    Positionne le torse GC dans GL2.
    Args:
        question: "Si le torse n'est pas présent, les vêtements sont-ils
            présents ?"
        data_gc: dictionnaire des données du personnage.
        lg: langue du site web.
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
        raise Exception(erreur_fct(lg, fix_torso, e))

def fix_blink(a: str, lg: str) -> str:
    """
    Adapte la valeur du clignement des yeux GC à celle GL2.
    Args:
        a: valeur du clignement GC.
        lg: langue du site web.
    Returns:
        str: valeur du clignement GL2.
    """
    dico_blink = { 0: 0, 5: 5, 3: 4, 2: 3, 1: 1, 4: 2, 6: 6 }

    try:
        return str(dico_blink.get(int(a), 0))
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_blink, e))

def fix_ani_hair_cape_tail_wings(a: str, lg: str) -> str:
    """
    Adapte la valeur de l'animation des cheveux de devant et de derrière, de la cape, de la queue et des ailes à celle GL2.
    Args:
        a: valeur de l'animation des cheveux de devant ou de derrière, de la cape, de la queue ou des ailes GC.
        lg: langue du site web.
    Returns:
        str: valeur de l'animation des cheveux de devant ou de derrière, de la
            cape, de la queue ou des ailes GL2.
    """
    dico_ani_hair_cape_tail_wings = { 0: 0, 3: 3, 5: 2, 7: 3 }

    try:
        return str(dico_ani_hair_cape_tail_wings.get(int(a), 6))
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_ani_hair_cape_tail_wings, e))

def fix_skin_display(data_gc: dict[str, str], lg: str) -> str:
    """
    Traduit l'affichage ou non du corps GC dans GL2.
    Args:
        data_gc: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        str: valeur de l'affichage ou non du corps dans GL2.
    """
    display = (
        int(data_gc.get('display_body')), 
        int(data_gc.get('display_shoulder')),
        int(data_gc.get('display_hand')),
        int(data_gc.get('display_back_shoulder')),
        int(data_gc.get('display_back_hand')),
        int(data_gc.get('display_thigh')), 
        int(data_gc.get('display_foot')),
        int(data_gc.get('display_back_thigh')),
        int(data_gc.get('display_back_foot'))
    )

    dico_skin_display = {
        (1, 0, 0, 0, 0, 1, 1, 1, 1): 1, (1, 1, 1, 1, 1, 0, 0, 0, 0): 2,
        (0, 1, 1, 1, 1, 1, 1, 1, 1): 3, (1, 0, 0, 1, 1, 0, 0, 1, 1): 4,
        (1, 1, 1, 0, 0, 1, 1, 0, 0): 5, (1, 0, 0, 1, 1, 1, 1, 1, 1): 6,
        (1, 1, 0, 1, 1, 1, 1, 1, 1): 7, (1, 1, 1, 0, 0, 1, 1, 1, 1): 8,
        (1, 1, 1, 1, 0, 1, 1, 1, 1): 9, (1, 1, 1, 1, 1, 0, 0, 1, 1): 10,
        (1, 1, 1, 1, 1, 1, 0, 1, 1): 11, (1, 1, 1, 1, 1, 1, 1, 0, 0): 12, 
        (1, 1, 1, 1, 1, 1, 1, 1, 0): 13, (1, 0, 0, 0, 0, 0, 0, 0, 0): 14, 
        (0, 0, 0, 0, 0, 0, 0, 0, 0): 15
    }

    skin_display = dico_skin_display.get(display, 0)

    try:
        return str(skin_display)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_skin_display, e))

def fix_face_layer(a: str, data_gc: dict[str, str], lg: str) -> str:
    """
    Traduit l'affichage des parties du viasge GC dans GL2.
    Args:
        a: valeur de l'affichage des parties du visage.
        data_gc: dictionnaire des données du personnage.
        lg: langue du site web.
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
        raise Exception(erreur_fct(lg, fix_face_layer, e))

def fix_line_opacity(a: str, lg: str) -> str:
    """
    Traduit l'affichage des lignes de dessin GC dans GL2.
    Args:
        a: valeur binaire de la présence ou non des outlines.
        lg: langue du site web.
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
        raise Exception(erreur_fct(lg, fix_line_opacity, e))

def custom_pose(a: str, questions: dict, data_gc: dict[str, str], lg: str) -> str:
    """
    Traduit la pose GC dans GL2.
    Args:
        a: valeur de la pose.
        questions: réponses aux questions concernant le corps.
        data_gc: dictionnaire des données du personnage.
        lg: langue du site web.
    Returns:
        str: caractéristiques de la pose GL2.
    """
    pose = a
    
    try:
        pose_base = GC_GL2_POSES.get(pose, GC_GL2_POSES.get("1"))
        liste_code_pose = pose_base.split('|')
        data_poses = dict(zip(ATTRIBUTS_POSES, liste_code_pose))
        l_hand, _, _, rotat_l_hand, xs_l_hand, ys_l_hand = fix_hand(data_gc.get('l_hand'), lg)
        r_hand, _, _, rotat_r_hand, xs_r_hand, ys_r_hand = fix_hand(data_gc.get('r_hand'), lg)

        data_poses["l_hand"] = l_hand
        data_poses["r_hand"] = r_hand
        data_poses["rotat_l_hand"] = rotat_l_hand
        data_poses["rotat_r_hand"] = rotat_r_hand
        data_poses["xs_r_hand"] = xs_r_hand
        data_poses["ys_l_hand"] = ys_l_hand
        data_poses["xs_l_hand"] = xs_l_hand
        data_poses["ys_r_hand"] = ys_r_hand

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

        for key in ATTRIBUTS_POSES:
            liste_code_pose_final.append(data_poses[key])

        code_pose_final = "|".join(e for e in liste_code_pose_final)

        return code_pose_final
    except Exception as e:
        raise Exception(erreur_fct(lg, custom_pose, e))
