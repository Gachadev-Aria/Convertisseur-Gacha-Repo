### ----------------------------------------------------------------------- ###
                            ### Importations ###
### ----------------------------------------------------------------------- ###

    # Importations de fonctions
from app.services.gl_gl2.fct_fix import fix_xs_ys, fix_rotation, fix_colors
from app.services import erreur_fct

    # Importation d'un module externe
from random import choice

### ----------------------------------------------------------------------- ###
                ### Fonctions de convertion pour l'extra ###
### ----------------------------------------------------------------------- ###

def fix_props(type: str, data_gl: dict, lg: str) -> tuple:
    """
    Transcrit l'accessoire (de gauche ou de droite) GC dans GL2.
    Args:
        type: type de l'accessoire ("left" ou "right") GC.
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de l'accessoire (de gauche ou de droite) GL2 et ses caractéristiques.
    """
    if type == "left":
        a = data_gl.get("pweap")
        base, trim, _ = fix_colors(data_gl.get("pweapc"), lg, data_gl.get("pweapa"))
        angle = 127
    else:
        a = data_gl.get("pbwep")
        base, trim, _ = fix_colors(data_gl.get("pbwepc"), lg, data_gl.get("pbwepa"))
        angle = 282
    line = shade = "020202"
    x, y = "0", "0"
    size = "1"
    xs = ys = fix_xs_ys(size, lg)
    opacity = '1'
    xskew, yskew = '0', '0'

    #print("Rotation initiale de l'accessoire", a, data_gl.get('rotat_' + c))

    if type == "right":
        rotation =  -angle
    else:
       rotation = angle
    #print(f"Rotation finale de l'accessoire {a}", rotation)

    z = a

    if a == 122:
        trim = base
        base = 'FFD9BB'
    elif a == 157:
        base = line

    try:
        return str(z), str(x), str(y), rotation, xs, ys, opacity, xskew, yskew, base, trim, shade, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_props, e))

def fix_cape(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit la cape GC dans GL2.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de la cape GL2 et ses caractéristiques.
    """
    a = data_gl.get("pcape")

    z2 = 0
    x1, y1, rotation1 = x2, y2, rotation2 = '-3', '0', '0' 
    xs1, ys1 = xs2, ys2 = fix_xs_ys('1', lg), fix_xs_ys('1', lg)
    opacity1 = opacity2 = '1'
    xskew1 = yskew1 = xskew2 = yskew2 = '0'
    base1, trim1, _ = base2, trim2, _ = fix_colors(data_gl.get("pcapec"), lg, data_gl.get("pcapea"))
    shade1 = shade2 = '202020'
    line1 = line2 = '020202'

    z1 = a

    if a in [17, 28, 29, 36]:
        line1 = line2 = trim1
    elif a in [28, 29]:
        line1 = line2 = trim1
    elif a in [34, 36]:
        trim1, base1, _ = trim2, base2, _ = fix_colors(data_gl.get("pcapec"), lg, data_gl.get("pcapea"))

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
        raise Exception(erreur_fct(lg, fix_cape, e))

def fix_tail(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit la queue GL dans GL2.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: liste des caractéristiques de la queue GL2.
    """
    a = data_gl.get("ptail")
    z2 = 0
    x1, y1, rotation1 = x2, y2, rotation2 = "0", "0", "0"
    xs1, ys1 = xs2, ys2 = fix_xs_ys('1', lg), fix_xs_ys('1', lg)
    opacity1 = opacity2 = '1'
    xskew1 = yskew1 = xskew2 = yskew2 = '0'
    base1, trim1, _ = base2, trim2, _ = fix_colors(data_gl.get("ptailc"), lg, data_gl.get("ptaila"))
    shade1 = shade2 = line1 = line2 = '020202'

    if 0 <= a <= 50:
        z1 = a
    elif a == 51:
        z1 = 51
        x1 = x2 = str(int(x1) + 3)
        y1 = y2 = str(int(y1) + 2)
        rotation1 = rotation2 = fix_rotation(str(353), lg)
        xs1 = xs2 = int(xs1) - 7
        ys1 = xs2 = int(ys1) - 6
    elif 52 <= a <= 71:
        z1 = a - 1
    elif a in [72, 73, 77, 87, 101]:
        z1 = 0
    elif 74 <= a <= 76:
        z1 = a - 3
    elif 78 <= a <= 86:
        z1 = a - 4
    elif 88 <= a <= 100:
        z1 = a - 5
    elif a in [102, 103]:
        z1 = a - 6

    if a == 99:
        base1 = base2 = 'FFFFFF'
        trim1 = trim2 = base1
    elif a == 100:
        trim1, base1, _ = trim2, base2, _ = fix_colors(data_gl.get("ptailc"), lg, data_gl.get("ptaila"))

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
        raise Exception(erreur_fct(lg, fix_tail, e))

def fix_wing(type: str, data_gl, lg: str) -> tuple:
    """
    Transcrit l'aile (de gauche ou de droite) GC dans GL2.
    Args:
        type: côté de l'aile: 'r', 'l'
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de l'aile (de gauche ou de droite) GL2 et ses
            caractéristiques.
    """
    a = data_gl.get("pwing")
    x, y, rotation = "0", "0", "0"
    xs, ys = "20", "20"
    opacity = '1'
    xskew, yskew = '0', '0'
    base, trim, _ = fix_colors(data_gl.get("pwingc"), lg, data_gl.get("pwinga"),)
    shade = line = '020202'

    if type == 'r':
        x, xs = '20', '-33'

    z = a

    try:
        return str(z), x, y, rotation, xs, ys, opacity, xskew, yskew, base, trim, shade, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_wing, e))

def fix_wings(data_gl: str, lg: str) -> tuple:
    """
    Retourne les ailes de devant et de derrière avec leurs caractéristiques selon un choix aléatoire.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeurs des ailes et leurs caractéristiques.
    """
    (wings1, x_wings1, y_wings1, rotat_wings1, xs_wings1, ys_wings1,
        opacity_wings1, xskew_wings1, yskew_wings1, base_wings1, trim_wings1,
        shade_wings1, line_wings1
    ) = fix_wing('l', data_gl, lg)
    (r_wing1, x_r_wing1, y_r_wing1, rotat_r_wing1, xs_r_wing1, ys_r_wing1,
        opacity_r_wing1, xskew_r_wing1, yskew_r_wing1, base_r_wing1,
        trim_r_wing1, shade_r_wing1, line_r_wing1
    ) = fix_wing('r', data_gl, lg)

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
        raise Exception(erreur_fct(lg, fix_wings, e))

def fix_logoshirt(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit le logo du haut GC dans GL2.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur du logo du haut GL2 et ses caractéristiques.
    """
    z = 0
    x, y, rotation = '0', '0', '0'
    xs, ys = '20', '20'
    xskew, yskew = '0', '0'
    a = data_gl.get("pshir")
    base, _, _ = fix_colors(data_gl.get("pshira"), lg)
    
    if a == 32:
        z = 36
        x, y = '1', '4'
        xs, ys = '16', '18'
        xskew, yskew = '2', '-4'

    try:
        return str(z), x, y, rotation, xs, ys, xskew, yskew, base
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_logoshirt, e))

def fix_logohat(lg: str) -> tuple:
    """
    Donne un logo au chapeau dans GL2.
    Args:
        lg: langue du siteweb.
    Returns: 
        tuple: valeur du logo du chapeau GL2 et ses caractéristiques.
    """
    x, y, rotation = '0', '0', '0'
    xs, ys = '20', '20'
    xskew, yskew = '0', '0'
    base = 'FFFFFF'
    z = 0

    try:
        return str(z), x, y, rotation, xs, ys, xskew, yskew, base
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_logohat, e))

def fix_FX(lg: str) -> tuple:
    """
    Transcrit l'effet (de devant ou de derrière) GC dans GL2.
    Args:
        lg: langue du siteweb.
    Returns:
        tuple: valeur de l'effect (de devant ou de derrière) GL2 et ses caractéristiques.
    """
    z = 0
    x, y, rotation = '0', '0', '0'
    xs, ys = '20', '20'
    xskew, yskew = '0', '0'
    base = trim = line = 'FFFFFF'
    xskew, yskew = '0', '0'
    opacity = '1'
    shade = '020202'

    try:
        return str(z), x, y, rotation, xs, ys, opacity, xskew, yskew, base, trim, shade, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_FX, e))

def fix_FXs(a: str, lg: str) -> tuple:
    """
    Retourne les effets de devant ou de derrière avec leurs caractéristiques selon un choix aléatoire.
    Args:
        a: type d'effect ("front" ou "behind")
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns: 
        tuple: valeurs des effects de devant ou de derrière et leurs caractéristiques.
    """
    (fx1, x_FX1, y_FX1, rotat_FX1, xs_FX1, ys_FX1, opacity_FX1, xskew_FX1,
        yskew_FX1, base_FX1, trim_FX1, shade_FX1, line_FX1) = fix_FX(lg)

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
        raise Exception(erreur_fct(lg, fix_FXs, e))
        