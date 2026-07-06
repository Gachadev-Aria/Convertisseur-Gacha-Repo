### ----------------------------------------------------------------------- ###
                            ### Importations ###
### ----------------------------------------------------------------------- ###

    # Importations de modules internes
from app.services.gc_gl2.fct_fix import *
from app.services.gc_gl2.fct_gc_to_gl2_head import fix_hat
from app.services.docjson import lb

    # Importation de module externe
from random import choice

### ----------------------------------------------------------------------- ###
                ### Fonctions de convertion pour l'extra ###
### ----------------------------------------------------------------------- ###

def fix_props(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire l'accessoire (de gauche ou de droite) GC
    dans GL2.
    Args:
        a: type de l'accessoire ("left" ou "right") GC.
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de l'accessoire (de gauche ou de droite) GL2 et ses caractéristiques.
    """
    if a == 'left':
        c = 'l_prop'
        angle = 127
        x, y = fix_x_y_l_prop(data_gc.get('x_' + c), data_gc.get('y_' + c), lg)
    elif a == 'right':
        c = 'r_prop'
        angle = 282
        x, y = fix_x_y_r_prop(data_gc.get('x_' + c), data_gc.get('y_' + c), lg)

    b = int(data_gc.get(c))
    
    #print("Rotation initiale de l'accessoire", a, data_gc.get('rotat_' + c))

    if c == "r_prop":
        rotation = str(-int(data_gc.get('rotat_' + c)) + angle)
    else:
       rotation = str(int(data_gc.get('rotat_' + c)) + angle)
    #print(f"Rotation finale de l'accessoire {a}", rotation)
    if a == "left":
        xs = ys = fix_xs_ys(data_gc.get("size_l_prop"), lg)
    else:
        xs = ys = fix_xs_ys(data_gc.get("size_r_prop"), lg)
    opacity = '1'
    xskew, yskew = '0', '0'
    base = data_gc.get('main_' + c)
    trim = data_gc.get('sub_' + c)
    line = data_gc.get('outline_' + c)
    shade = '202020'

    if b <= 207:
        z = b
    if 208 <= b <= 251 or b == 288:
        z = 0
    if 252 <= b <= 287:
        z = b - 44
    if 290 <= b:
        z = b - 45

    if b == 122:
        base = 'FFD9BB'
        trim = data_gc.get('main_' + c)
    if b == 205:
        base = 'FFFFFF'
        trim = data_gc.get('main_' + c)
    if b == 252:
        base = '1F2025'
        trim = data_gc.get('main_' + c)
    if b == 276:
        trim = data_gc.get('main_' + c)
    if b == 277:
        trim = data_gc.get('main_' + c)
        base = data_gc.get('sub_' + c)

    try:
        return str(z), str(x), str(y), rotation, xs, ys, opacity, xskew, yskew, base, trim, shade, line
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_props")} {e}")

def fix_cape(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire la cape GC dans GL2.
    Args:
        a,:valeur de la cape GC.
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de la cape GL2 et ses caractéristiques.
    """
    z2 = 0
    x1 = x2 = int(data_gc.get('x_cape')) - 3
    y1 = y2 = data_gc.get('y_cape')
    rotation1 = rotation2 = data_gc.get('rotat_cape')
    xs1, xs2 = fix_xs_ys(data_gc.get('xs_cape'), lg), fix_xs_ys(data_gc.get('xs_cape'), lg)
    ys1, ys2 = fix_xs_ys(data_gc.get('ys_cape'), lg), fix_xs_ys(data_gc.get('ys_cape'), lg)
    opacity1 = opacity2 = '1'
    xskew1 = yskew1 = xskew2 = yskew2 = '0'
    base1 = base2 = data_gc.get('main_cape')
    trim1 = trim2 = data_gc.get('sub_cape')
    line1 = line2 = data_gc.get('outline_cape')
    shade1 = shade2 = '202020'

    a = int(a)

    if 0 <= a <= 61:
        z1 = a
    if a == 62:
        z1 = 67
    if 63 <= a:
        z1 = a - 1

    if a in [28, 29]:
        line1 = line2 = data_gc.get('sub_cape')
    if a in [34, 36]:
        base1 = base2 = data_gc.get('sub_cape')
        trim1 = trim2 = data_gc.get('main_cape')
    if a == 46:
        line1 = line2 = '020202'

    try:
        choice_cape = choice(['f', 'b'])
        if choice_cape == 'f':
            return (str(z1), x1, y1, rotation1, xs1, ys1, xskew1, yskew1, opacity1, base1, trim1, 
                shade1, line1, str(z2), x2, y2, rotation2, xs2, ys2,
                xskew2, yskew2, opacity2, base2, trim2, shade2, line2
            )
        else:
            return (str(z2), x2, y2, rotation2, xs2, ys2, xskew2, yskew2, opacity2,
                base2, trim2, shade2, line2, str(z1), x1, y1, rotation1, xs1, ys1,
                xskew1, yskew1, opacity1, base1, trim1, shade1, line1
            )
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_cape")} {e}")

def fix_tail(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire la queue GC dans GL2.
    Args:
        a: valeur de la queue GC.
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: liste des caractéristiques de la queue GL2.
    """
    z2 = 0
    x1 = x2 = fix_x_y(data_gc.get('x_tail'), 'x', lg)
    y1 = y2 = fix_x_y(data_gc.get('y_tail'), 'y', lg)
    rotation1 = rotation2 = data_gc.get('rotat_tail')
    xs1 = xs2 = fix_xs_ys(data_gc.get('xs_tail'), lg)
    ys1 = ys2 = fix_xs_ys(data_gc.get('ys_tail'), lg)
    opacity1 = opacity2 = '1'
    xskew1 = yskew1 = xskew2 = yskew2 = '0'
    base1 = base2 = data_gc.get('main_tail')
    trim1 = trim2 = data_gc.get('sub_tail')
    line1 = line2 = data_gc.get('outline_tail')
    shade1 = shade2 = '202020'

    a = int(a)

    if 0 <= a <= 50:
        z1 = a
    if a == 51:
        z1 = 51
        x1 = x2 = str(int(x1) + 3)
        y1 = y2 = str(int(y1) + 2)
        rotation1 = rotation2 = fix_rotation((int(rotation1) + 353), lg)
        xs1 = xs2 = int(xs1) - 7
        ys1 = xs2 = int(ys1) - 6
    if 52 <= a <= 71:
        z1 = a - 1
    if a in [72, 73, 77, 87, 101]:
        z1 = 0
    if 74 <= a <= 76:
        z1 = a - 3
    if 78 <= a <= 86:
        z1 = a - 4
    if 88 <= a <= 100:
        z1 = a - 5
    if a in [102, 103]:
        z1 = a - 6

    if a == 99:
        base1 = base2 = 'FFFFFF'
        trim1 = trim2 = data_gc.get('main_tail')
    if a == 100:
        base1 = base2 = data_gc.get('sub_tail')
        trim1 = trim2 = data_gc.get('main_tail')

    try:
        choice_tail = choice(['f', 'b'])
        if choice_tail == 'f':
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
        raise Exception(f"{lb.get(lg).get("fix_tail")} {e}")

def fix_wing(a: str, data_gc, lg: str) -> tuple:
    """
    Fonction permettant de transcrire l'aile (de gauche ou de droite) GC dans
    GL2.
    Args:
        a: type d'aile ("wings" ou "r_wing") GC.
        data_gc: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de l'aile (de gauche ou de droite) GL2 et ses
            caractéristiques.
    """
    if a == 'wings':
        b = int(data_gc.get('wings'))
        x = str(int(fix_x_y(data_gc.get('x_wings'), 'x', lg)))
        y = str(int(fix_x_y(data_gc.get('y_wings'), 'y', lg)))
        xs = fix_xs_ys(data_gc.get('xs_wings'), lg)
    else:
        b = int(data_gc.get('r_wing'))
        x = str(int(fix_x_y(data_gc.get('x_wings'), 'x', lg)) + 20)
        y = fix_x_y(data_gc.get('y_wings'), 'y', lg)
        xs = str(int(fix_xs_ys(data_gc.get('xs_wings'), lg)) - 33)

    if a == 'wings':    
        rotation = data_gc.get('rotat_wings')
    else:
        rotation = 360 - int(data_gc.get('rotat_wings'))

    ys = fix_xs_ys(data_gc.get('ys_wings'), lg)
    opacity = '1'
    xskew, yskew = '0', '0'
    base = data_gc.get('main_' + a)
    trim = data_gc.get('sub_' + a)
    line = data_gc.get('outline_' + a)
    shade = '202020'

    z = b

    try:
        return str(z), x, y, rotation, xs, ys, opacity, xskew, yskew, base, trim, shade, line
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_wing")} {e}")

def fix_wings(data_gc: str, lg: str) -> tuple:
    """
    Fonction permettant de retourner les ailes de devant et de derrière avec
        leurs caractéristiques selon un choix aléatoire.
    Args:
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeurs des ailes et leurs caractéristiques.
    """
    (wings1, x_wings1, y_wings1, rotat_wings1, xs_wings1, ys_wings1,
        opacity_wings1, xskew_wings1, yskew_wings1, base_wings1, trim_wings1,
        shade_wings1, line_wings1
    ) = fix_wing('wings', data_gc, lg)
    (r_wing1, x_r_wing1, y_r_wing1, rotat_r_wing1, xs_r_wing1, ys_r_wing1,
        opacity_r_wing1, xskew_r_wing1, yskew_r_wing1, base_r_wing1,
        trim_r_wing1, shade_r_wing1, line_r_wing1
    ) = fix_wing('r_wing', data_gc, lg)

    wings2 = r_wing2 = '0'

    x_wings2, y_wings2, rotat_wings2 = x_wings1, y_wings1, rotat_wings1
    xs_wings2, ys_wings2 = xs_wings1, ys_wings1
    opacity_wings2 = opacity_wings1
    xskew_wings2, yskew_wings2 = xskew_wings1, yskew_wings1
    base_wings2, trim_wings2 = base_wings1, trim_wings1
    shade_wings2, line_wings2 = shade_wings1, line_wings1

    x_r_wing2, y_r_wing2, rotat_r_wing2 = x_r_wing1, y_r_wing1, rotat_r_wing1
    xs_r_wing2, ys_r_wing2 = xs_r_wing1, ys_r_wing1
    opacity_r_wing2 = opacity_r_wing1
    xskew_r_wing2, yskew_r_wing2 = xskew_r_wing1, yskew_r_wing1
    base_r_wing2, trim_r_wing2 = base_r_wing1, trim_r_wing1
    shade_r_wing2, line_r_wing2 = shade_r_wing1, line_r_wing1

    try:
        choice_wing = choice(['f', 'b'])
        if choice_wing == 'f':
            return (wings1, x_wings1, y_wings1, rotat_wings1, xs_wings1, ys_wings1,
            opacity_wings1, xskew_wings1, yskew_wings1, base_wings1, trim_wings1,
            shade_wings1, line_wings1, r_wing1, x_r_wing1, y_r_wing1, rotat_r_wing1,
            xs_r_wing1, ys_r_wing1, opacity_r_wing1, xskew_r_wing1, yskew_r_wing1,
            base_r_wing1, trim_r_wing1, shade_r_wing1, line_r_wing1, wings2,
            x_wings2, y_wings2, rotat_wings2, xs_wings2, ys_wings2, opacity_wings2,
            xskew_wings2, yskew_wings2, base_wings2, trim_wings2, shade_wings2,
            line_wings2, r_wing2, x_r_wing2, y_r_wing2, rotat_r_wing2, xs_r_wing2,
            ys_r_wing2, opacity_r_wing2, xskew_r_wing2, yskew_r_wing2, base_r_wing2,
            trim_r_wing2, shade_r_wing2, line_r_wing2
        )
        else:
            return (wings2, x_wings2, y_wings2, rotat_wings2, xs_wings2, ys_wings2,
            opacity_wings2, xskew_wings2, yskew_wings2, base_wings2, trim_wings2,
            shade_wings2, line_wings2, r_wing2, x_r_wing2, y_r_wing2, rotat_r_wing2,
            xs_r_wing2, ys_r_wing2, opacity_r_wing2, xskew_r_wing2, yskew_r_wing2,
            base_r_wing2, trim_r_wing2, shade_r_wing2, line_r_wing2, wings1,
            x_wings1, y_wings1, rotat_wings1, xs_wings1, ys_wings1, opacity_wings1,
            xskew_wings1, yskew_wings1, base_wings1, trim_wings1, shade_wings1,
            line_wings1, r_wing1, x_r_wing1, y_r_wing1, rotat_r_wing1, xs_r_wing1,
            ys_r_wing1, opacity_r_wing1, xskew_r_wing1, yskew_r_wing1, base_r_wing1,
            trim_r_wing1, shade_r_wing1, line_r_wing1
        )
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_wings")} {e}")

def fix_logoshirt(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire le logo du haut GC dans GL2.
    Args:
        a: valeur du logo du haut GC.
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur du logo du haut GL2 et ses caractéristiques.
    """
    x, y, rotation = '0', '0', '0'
    xs, ys = '20', '20'
    xskew, yskew = '0', '0'
    base = data_gc.get('main_shirt_logo')

    z = a

    b = int(data_gc.get('pose_logoshirt'))

    if b == 2:
        y = '-2'
        xs, ys = '25', '29'
        yskew = '-6'
    if b == 3:
        x, y = '1', '2'
        xs, ys = '21', '23'
    if b == 4:
        x, y = '1', '-6'
        ys = '21'
    if b == 5:
        x, y = '1', '4'
        xs, ys = '16', '18'
        xskew, yskew = '2', '-4'
    if b == 6:
        x, y = '1', '-2'
        xs, ys = '16', '17'
        xskew, yskew = '2', '-4'
    if b == 7:
        x, y = '1', '-8'
        xs, ys = '16', '18'
        xskew, yskew = '2', '-4'
    if b == 8:
        x, y = '1', '4'
        xs, ys = '11', '12'
        xskew, yskew = '-1', '-4'
    if b == 9:
        x, y = '1', '-1'
        xs, ys = '11', '12'
        xskew, yskew = '-1', '-4'
    if b == 10:
        x, y = '1', '-10'
        xs, ys = '10', '11'
        yskew = '-4'
    if b == 11:
        x, y = '-9', '-6'
        xs, ys = '11', '10'
        yskew = '2'
    if b == 12:
        x, y = '-9', '-11'
        xs, ys = '11', '11'
    if b == 13:
        x, y = '7', '-7'
        xs, ys = '8', '10'
    if b == 14:
        x, y = '-7', '-8'
        xs, ys = '10', '10'
        yskew = '2'
    if b == 15:
        x, y = '4', '-9'
        xs, ys = '9', '10'
        xskew, yskew = '10', '-5'
    if b == 16:
        x, y = '13', '-10'
        xs, ys = '8', '9'
        xskew, yskew = '14', '-1'
    if b == 17:
        x, y = '2', '6'
        xs, ys = '10', '11'
    if b == 18:
        x, y = '-11', '8'
        xs, ys = '9', '11'
        xskew, yskew = '-5', '4'

    try:
        return str(z), x, y, rotation, xs, ys, xskew, yskew, base
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_logoshirt")} {e}")

def fix_logohat(data_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant de donner un logo au chapeau dans GL2.
    Args:
        data_gc: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns: 
        tuple: valeur du logo du chapeau GL2 et ses caractéristiques.
    """
    (hat_f, x_hat_f, y_hat_f, rotat_hat_f, xs_hat_f, ys_hat_f, xskew_hat_f,
            yskew_hat_f, opacity_hat_f, base_hat_f, trim_hat_f, shade_hat_f,
            line_hat_f, hat_b, x_hat_b, y_hat_b, rotat_hat_b, xs_hat_b, ys_hat_b,
            xskew_hat_b, yskew_hat_b, opacity_hat_b, base_hat_b, trim_hat_b,
            shade_hat_b, line_hat_b
        ) = fix_hat(data_gc.get('hat'), data_gc, lg)
    
    x, y, rotation = '0', '0', '0'
    xs, ys = '20', '20'
    xskew, yskew = '0', '0'
    base = 'FFFFFF'

    z = 0

    if data_gc.get('hat') == '84':
        z = 1
        x, y, rotation = int(x_hat_b) + 8, int(y_hat_b) - 4, int(rotat_hat_b) + 345
        xs, ys = int(xs_hat_b) - 6, int(ys_hat_b) - 5
        base = data_gc.get('sub_hat')
    if data_gc.get('hat') == '85':
        z = 1
        x = int(x_hat_b) + 15
        xs, ys = int(xs_hat_b) + 2, int(ys_hat_b) + 2
        base = choice([data_gc.get('sub_hat'), 'FFEE4A'])

    try:
        return str(z), str(x), str(y), fix_rotation(str(rotation), lg), str(xs), str(ys), str(xskew), str(yskew), str(base)
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_logohat")} {e}")

def fix_FX(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire l'effet (de devant ou de derrière) GC dans GL2.
    Args:
        a: type de l'effect ("front" ou "behind") GC.
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de l'effect (de devant ou de derrière) GL2 et ses caractéristiques.
    """
    if a == 'front':
        x = data_gc.get('x_front_effect')
        y = data_gc.get('y_front_effect')
        rotation = data_gc.get('rotat_front_effect')
        xs = fix_xs_ys(data_gc.get('xs_front_effect'), lg)
        ys = fix_xs_ys(data_gc.get('ys_front_effect'), lg)
    else:
        x = data_gc.get('x_behind_effect')
        y = data_gc.get('y_behind_effect')
        rotation  = data_gc.get('rotat_behind_effect')
        xs = fix_xs_ys(data_gc.get('xs_behind_effect'), lg)
        ys = fix_xs_ys(data_gc.get('ys_behind_effect'), lg)

    b = int(data_gc.get(a + '_effect'))

    z = 0
    base = trim = line = 'FFFFFF'
    xskew, yskew = '0', '0'
    opacity = '1'
    shade = '020202'

    effect_tint_color = data_gc.get('main_' + a + '_effect')
    tint = data_gc.get('tint_' + a + '_effect')

    if b == 24:
        z = 45
        opacity = '20'
        base = trim = line = shade = fix_color_effect('6A2836', effect_tint_color, tint, lg)
    if b == 43:
        z = 52
        x = str(int(x) + 2)
        y = str(int(y) + 15)
        xs = str(int(xs) - 2)
        ys = str(int(ys) - 2)
        base = fix_color_effect('2A0706', effect_tint_color, tint, lg)
        trim = fix_color_effect('F1F133', effect_tint_color, tint, lg)
        opacity = '10'
        line = '020202'
    if b == 99:
        z = 36
        y = str(int(y) - 56)
        xs = str(int(xs) + 2)
        ys = str(int(ys) + 10)
        base = trim = shade = line = fix_color_effect('EFEf7A', effect_tint_color, tint, lg)

    try:
        return str(z), x, y, rotation, xs, ys, opacity, xskew, yskew, base, trim, shade, line
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_FX")} {e}")

def fix_FXs(a: str, data_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant de retourner les effect de devant ou de derrière avec 
        leurs caractéristiques selon un choix aléatoire.
    Args:
        a: type d'effect ("front" ou "behind")
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns: 
        tuple: valeurs des effects de devant ou de derrière et leurs caractéristiques.
    """
    (fx1, x_FX1, y_FX1, rotat_FX1, xs_FX1, ys_FX1, opacity_FX1, xskew_FX1,
        yskew_FX1, base_FX1, trim_FX1, shade_FX1, line_FX1
    ) = fix_FX(a, data_gc, lg)

    fx2 = '0'
    x_FX2, y_FX2, rotat_FX2 = x_FX1, y_FX1, rotat_FX1
    xs_FX2, ys_FX2 = xs_FX1, ys_FX1
    opacity_FX2 = opacity_FX1
    xskew_FX2, yskew_FX2 = xskew_FX1, yskew_FX1
    base_FX2, trim_FX2, shade_FX2= base_FX1, trim_FX1, shade_FX1
    line_FX2 = line_FX1

    try:
        if a == 'front':
            choice_FX = choice(['1', '2'])
        else:
            choice_FX = choice(['3', '4'])

        if choice_FX == '1' or choice_FX == '3':
            return (fx1, x_FX1, y_FX1, rotat_FX1, xs_FX1, ys_FX1, opacity_FX1,
                xskew_FX1, yskew_FX1, base_FX1, trim_FX1, shade_FX1, line_FX1,
                fx2, x_FX2, y_FX2, rotat_FX2, xs_FX2, ys_FX2, opacity_FX2,
                xskew_FX2, yskew_FX2, base_FX2, trim_FX2, shade_FX2, line_FX2
        )
        else:
            return (fx2, x_FX2, y_FX2, rotat_FX2, xs_FX2, ys_FX2, opacity_FX2,
                xskew_FX2, yskew_FX2, base_FX2, trim_FX2, shade_FX2, line_FX2,
                fx2, x_FX1, y_FX1, rotat_FX1, xs_FX1, ys_FX1, opacity_FX1,
                xskew_FX1, yskew_FX1, base_FX1, trim_FX1, shade_FX1, line_FX1
        )
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("fix_FXs")} {e}")
        
