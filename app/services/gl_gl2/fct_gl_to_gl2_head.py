### ----------------------------------------------------------------------- ###
                            ### Importations ###
### ----------------------------------------------------------------------- ###

    # Importations de fonctions
from app.services.gl_gl2.fct_fix import fix_xs_ys, fix_x_y, fix_colors
from app.services import erreur_fct

    # Importation d'un module externe
from random import choice

### ----------------------------------------------------------------------- ###
                ### Fonctions de convertion pour la tête ###
### ----------------------------------------------------------------------- ###

def fix_hat_1(data_gl: dict, lg: str) -> tuple:
    """
    Transcrire le chapeau GL dans GL2.
    Args:
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur du chapeau "GC" avec caractéristiques.
    """
    a = data_gl.get("phat")

    x, y , rotat = "0", "0", "0"
    xs, ys = "1", "1"
    main, sub, outline = fix_colors(data_gl.get("phata"), lg, data_gl.get("phatc"))
    outline = "020202"

    if (a in [22, 23, 29, 30, 32, 33, 45, 46, 50, 51, 53, 54, 56, 57, 59, 60, 61, 
              70, 71, 100] or 35 <= a <= 43 or 82 <= a <= 97 or (109 <= a <= 115 and a != 114)):
        z = 0
    elif a <= 21:
        z = a
    elif 24 <= a <= 28:
        z = a - 2
    elif a == 31:
        z = 27
    elif a == 34:
        z = 28
    elif a == 44:
        z = 29
    elif 47 <= a <= 49:
        z = a - 17
    elif a == 52:
        z = 33
    elif a == 55:
        z = 34
    elif a == 58:
        z = 35
    elif 62 <= a <= 69:
        z = a - 26
    elif 72 <= a <= 81:
        z = a - 28
    elif a in [98, 99] :
        z = a - 44
    elif 101 <= a <= 108:
        z = a - 45
    elif a == 114:
        z = 25
        main = sub = data_gl.get("phata")
    elif a in [116, 117] :
        z = a - 52

    if a == 8:
        x = "10"
    elif a == 9:
        y = "2"
    elif a == 10:
        x = "4"
    elif a == 11:
        x = "-4"
    elif a == 12:
        x, y = "-2", "2"
    elif a == 13:
        y = "-4"
    elif a == 16:
        x = "6"
    elif a in [19, 20]:
        y = "-2"
    
    try:
        return str(z), x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_hat_1, e))

def fix_hat_2(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit le chapeau GC dans GL2.
    Args:
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur du chapeau (devant ou derrière) GL2 et ses caractéristiques.
    """
    (a, xa, ya, rotata, xsa, ysa, main, sub, outline) = fix_hat_1(data_gl, lg)

    a = int(a)
    z2 = 0
    x1 = x2 = fix_x_y(xa, 'x', lg)
    #y1 = y2 = fix_x_y(data_gl.get('y_hat'), 'y', lg)
    y1 = y2 = ya
    #print("y_hat", y1)
    rotation1 = rotation2 = rotata
    xs1 = xs2 = fix_xs_ys(xsa, lg)
    ys1 = ys2 = fix_xs_ys(ysa, lg)
    xskew1, yskew1, xskew2, yskew2 = '0', '0', '0', '0'
    opacity1 = opacity2 = '1'
    base1, trim1, line1 = base2, trim2, line2 = main, sub, outline
    shade1 = shade2 = '020202'

    if a in [0, 55, 56, 57, 58, 60, 61, 64, 113, 114, 115, 116, 119, 126, 127]:
        z1 = 0
    elif 1 <= a <= 3:
        z1 = a + 1
    elif a == 4:
        z1 = 1
    elif 5 <= a <= 54:
        z1 = a
    elif a == 59:
        z1 = 55
    elif a in [62, 63]:
        z1 = 56
    elif 65 <= a <= 112:
        z1 = a - 8
    elif a in [117, 118]:
        z1 = a - 12
    elif 120 <= a <= 125:
        z1 = a - 13
    elif a == 128:
        z1 = 113

    if a == 54:
        trim1 = trim2 = main
    elif a == 69:
        base1 = base2 = sub
        trim1 = trim2 = main
    elif a == 84:
        trim1 = trim2 = '181818'
    elif a == 85:
        trim1 = trim2 = '272727'
    elif a == 102:
        opacity1 = opacity2 = '7'
    elif a in [105, 106]:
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
        raise Exception(erreur_fct(lg, fix_hat_2, e))

def fix_other_1(type: str, data_gl: dict, lg: str) -> tuple:
    """
    Transcrit l'accessoire GL dans GC.
    Args:
        type: type d'accessoire, "top", "middle1", "middle2", "bottom".
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de l'accessoire GC avec caractéristiques.
    """  
    a = data_gl.get("pothe")
    x, y, rotat = "0", "0", "0"
    xs, ys = "1", "1"
    main, sub, outline = fix_colors(data_gl.get("pothec"), lg, data_gl.get("pothea"))
    outline = "020202"

    if type == "top":
        hat = data_gl.get("phat")
        z = 0

        if (hat in [22, 23, 29, 30, 32, 33, 45, 46, 50, 51, 53, 54, 56, 57, 59, 60, 61, 
              70, 71, 100] or 35 <= hat <= 43 or 82 <= hat <= 97 or 109 <= hat <= 115):
            main, sub, _ = fix_colors(data_gl.get("phatc"), lg, data_gl.get("phatc"))
        elif (hat in [22, 23, 29, 33, 45, 46, 50, 51, 53, 54, 56, 57, 59, 60, 61, 70, 71] 
            or 35 <= hat <= 43 or 82 <= hat <= 97):
            x, y = "2", "0"

        if hat in [22, 23]:
            z = hat + 31
        elif hat == 29:
            z = 55
        elif hat == 30:
            z = 56
            x, y = "2", "-2"
        elif hat == 32:
            z = 57
            x, y = "2", "2"
        elif hat == 33:
            z = 58
        elif 35 <= hat <= 43:
            z = hat + 24
        elif hat == 45:
            z = 52
        elif hat == 46:
            z = 68
        elif hat == 50:
            z = 51
        elif hat == 51:
            z = 69
        elif hat in [53, 54]:
            z = hat + 17
        elif hat in [56, 57]:
            z = hat + 16
        elif hat in [59, 60, 61]:
            z = hat + 15
        elif hat == 70:
            z = 78
        elif hat == 71:
            z = 77
        elif 82 <= hat <= 97:
            z = hat + 3
        elif hat == 100:
            z = 50
        elif 109 <= hat <= 111:
            z = hat - 27
        elif hat == 112:
            z = 81
            outline = sub
        elif hat in [113, 114]:
            z = 80
            if hat == 114:
                main = sub
        elif hat == 115:
            z = 79
        
    elif type == "middle1":
        z = a

        if 5 <= a <= 8:
            x, y = "2", "0"
        elif a == 13:
            sub = outline
        elif a == 16:
            outline = sub
        elif a == 37:
            sub = main
        elif a == 57:
            x, y = "-1", "-3"
        elif a == 58:
            x, y, ys = "-1", "2", "2"
        
    elif type == "middle2":
        z = 0
        glasses = data_gl.get("pglas")

        if glasses in [15, 17, 18, 21, 25, 26, 45]:
            main, sub, _ = fix_colors(data_gl.get("pglasc"), lg, data_gl.get("pglasa"))

        if glasses == 15:
            z = 101
            sub = outline
            y = "6"
        elif glasses in [17, 18]:
            z = glasses + 85
            y = "0"
            if glasses == 18:
                y, xs = "17", "20"
        elif glasses == 21:
            z = 104
        elif glasses in [25, 26]:
            z = glasses + 80
        elif glasses == 45:
            z = 107
    
    else: # bottom
        z = 0
        glasses = data_gl.get("pglas")

        if glasses in [32, 33]:
            z = glasses + 76
            main, sub, _ = fix_colors(data_gl.get("pglasc"), lg, data_gl.get("pglasa"))

    try:
        return str(z), x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_other_1, e))

def fix_other_2(a: str, formulaire: str, data_gl: dict, lg: str) -> tuple:
    """
    Transcrit l'accessoire (de devant, du milieu1, du milieu 2 ou de derrière) GC dans GL2.
    Args:
        a: type d'accessoire (top, middle1, middle2 ou bottom) GC.
        formulaire: Réponses aux questions du site web.
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns: 
        tuple: valeur du l'accessoire (1, 2, 3 ou 4) GL2 et ses caractéristiques.
    """
    (acc, x1, y1, rotat1, xs1, ys1, main, sub, outline) = fix_other_1(a, data_gl, lg)

    x, y, rotation = fix_x_y(x1, 'x', lg), y1, rotat1
    xs, ys = fix_xs_ys(xs1, lg), fix_xs_ys(ys1, lg)
    xskew, yskew = '0', '0'
    opacity = '1'
    base, trim, line = main, sub, outline
    shade = '020202'
    question = formulaire.get("ears")

    if int(acc) in [50, 197, 198, 108, 109, 112, 124, 147, 173, 178, 179, 180, 181, 182, 203, 204]:
        if question == 'non':
            z = 0
            try:
                return str(z), x, y, rotation, xs, ys, xskew, yskew, opacity, base, trim, shade, line
            except Exception as e:
                raise Exception(erreur_fct(lg, fix_other_2, e))

    list_acc = {
            frozenset(['29', '30', '31', '32', '33', '34', '35', '36', '231',
                '232', '233', '234', '235', '70']): 88,
            frozenset(['37', '38', '39', '40', '41', '42', '43', '44', '236',
                '237', '238', '239', '240']): 118,
            frozenset(['45', '46', '47', '48', '49', '50', '51', '52', '241',
                '242', '243', '244', '245']): 122,
            frozenset(['53', '54', '55', '56', '57', '58', '59', '60', '246',
                '247', '248', '249', '250']): 114,
            frozenset(['61', '62', '63', '64', '65', '66', '67', '68', '251',
                '252', '253', '254', '255']): 106,
            '263': 60
        } # Frozenset --> coupes de cheveux inexistantes
    
    if question == 'non' and a == 'middle2' and data_gl.get('acc_middle2') == 0:
        for key_list in list_acc:
            if isinstance(key_list, frozenset) and data_gl.get('rear_hair') in key_list:
                z = acc[key_list]
                x, y = '-2', '8'
                xs, ys = fix_xs_ys('3', lg), fix_xs_ys('5', lg)

    elif int(acc) in [162, 190, 193, 211, 214, 216, 217, 225, 226, 227, 228, 233, 236]:
        z = 0
    elif int(acc) <= 35:
        z = acc
    elif int(acc) == 36:
        z = 35
        trim = 'FFFFFF'
    elif 37 <= int(acc) <= 161:
        z = int(acc) - 1
    elif 163 <= int(acc) <= 189:
        z = int(acc) - 2
    elif int(acc) in [191, 192]:
        z = int(acc) - 3
    elif 194 <= acc <= 210:
        z = int(acc) - 4
    elif int(acc) in [212, 213]:
        z = int(acc) - 5
    elif int(acc) == 215 :
        z = 209
    elif 218 <= int(acc) <= 224:
        z = int(acc) - 8
    elif 229 <= int(acc) <= 232:
        z = int(acc) - 12
    elif int(acc) in [234, 235]:
        z = int(acc) - 13
    elif int(acc) == 237:
        z = 223

    if int(acc) in [38, 126, 138, 143, 145, 156, 160]:
        trim = main
    elif int(acc) in [120, 123, 128, 135, 146, 147, 149, 152, 153, 157, 173, 200, 203, 206]:
        base = sub
        trim = main
    elif int(acc) == 121:
        line = main
    elif int(acc) == 171:
        base = line
        trim = main
    elif int(acc) == 177:
        base = 'A7ADAF'
        trim = main
    elif int(acc) == 230:
        line = main
        trim = line

    try:
        return str(z), x, y, rotation, xs, ys, xskew, yskew, opacity, base, trim, shade, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_other_2, e))

def fix_glasses(data_gl: dict, lg: str) -> tuple:
    """
    Transcrit les lunettes GL dans GL2.
    Args:
        formulaire: réponses aux questions du site web.
        data_gl: dictionnaire des données du personnage.
        lg: langue du personnage.
    Returns:
        tuple: valeur des lunettes (de devant ou de derrière) GL2 et ses caractéristiques.
    """
    a = data_gl.get("pglas")

    if a in [0, 15, 17, 18, 21, 25, 26, 27, 28, 29, 30, 32, 33, 45, 51, 52]:
        z1 = 0
    elif a <= 14 or a == 16 or a in [19, 20, 22, 23, 24]:
        z1 = a
    elif a == 31:
        z1 = 27
    elif 34 <= a <= 44:
        z1 = a - 4
    elif 46 <= a <= 50:
        z1 = a - 5

    z2 = 0
    x1, y1, rotation1 = x2, y2, rotation2 = "0", "0", "0"
    xs1, ys1 = xs2, ys2 = fix_xs_ys('1', lg), fix_xs_ys('1', lg)
    xskew1 = yskew1 = xskew2 = yskew2 = '0'
    opacity1 = opacity2 = '1'
    base1, trim1, line1 = base2, trim2, line2 = fix_colors(data_gl.get("pglasa"), lg, data_gl.get("pglasc"))
    shade1 = shade2 = line1 = line2 = '020202'

    if a in [1, 18, 23, 29, 38, 52]:
        trim1, base1, line1 = trim2, base2, line2 = fix_colors(data_gl.get("pglasa"), lg, data_gl.get("pglasc"))
        line1 = line2 = '020202'
    elif a == 28:
        trim1 = trim2 = choice(['4334B1', 'FA57E6'])
    
    try:
        choice_glasses = choice(['f', 'b'])
        if choice_glasses == 'f':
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
        raise Exception(erreur_fct(lg, fix_glasses, e))

def fix_face_acc_1(type: str, data_gl: dict, lg: str) -> tuple:
    """
    Transcrit l'accessoire du visage GL dans GL2.
    Args:
        type: type d'accessoire du visage, "top", "middle", "bottom".
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: valeur de l'accessoire du visage "GC" avec caractéristiques.
    """

    a = data_gl.get("pacce")
    x, y, rotat = "0", "0", "0"
    xs, ys = "1", "1"
    main, sub, _ = fix_colors(data_gl.get("paccec"), lg, data_gl.get("paccea"))
    outline = "020202"

    if type == "top":
        bouche = data_gl.get("pmout")
        glasses = data_gl.get("pglas")
        z = 0
        if bouche == 76:
            z = 99
            x = "-2"
            main = "F3A050"
            sub = "B1522F"
        if glasses in [51, 52]:
            z = glasses + 49
            y = "-2"
            main, _, _ = fix_colors(data_gl.get("pglasc"), lg)

    elif type == "middle":
        if a in [0, 19, 41, 56, 65, 66, 67, 68, 69]:
            z = 0
        elif a <= 40:
            z = a
        elif 42 <= a <= 55:
            z = a - 1
        elif 57 <= a <= 64:
            z = a - 2
        elif 70 <= a:
            z = a - 7

        if a == 36:
            sub = "333333"
        elif a == 43:
            outline = main
        elif a in [57, 58, 59, 60, 61, 70, 71, 72, 73, 74]:
            main = "020202"
        elif a == 64:
            outline = sub   
        
    else: # bottom
        z = 0

    try: # bottom
        return str(z), x, y, rotat, xs, ys, main, sub, outline
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_face_acc_1, e))
    
def fix_face_acc_2(type: str, data_gl: dict, formulaire: str, lg: str) -> tuple:
    """
    Fonction permettant de transcrire l'accessoire du visage (de devant, du
    milieu ou de derrière) GL dans GL2.
    Args:
        type: type d'accessoire du visage ("top", "middle", "bottom", "0") GC.
        data_gl: dictionnaire des données du personnage.
        formulaire: Réponses aux questions du site web.
        lg: langue du siteweb.
    Returns:
        tuple: valeur du l'accessoire du visage (de devant, de derrière, 3 ou 4) 
            GL2 et ses caractéristiques.
    """

    def blush() -> tuple:
        """
        Transcrit le blush GC dans GL2.
        Returns:
            tuple: valeur du blush (accessoire du visage 4) GL2 et ses caractéristiques.
        """

        a = data_gl.get("pblus")
        
        dico_blush = { 
            0: 0, 1: 1, 2: 1, 3: 1, 4: 3, 5: 5, 6: 6, 7: 7, 8: 8, 9: 9, 10: 9
        }
    
        blush = dico_blush.get(a)
    
        x, rotation = '0', '0'
        y = 3
        xs, ys = '20', '20'
        xskew, yskew = '0', '0'
        opacity = '15'
        base = trim = line = shade = "#FF9A9A"
        if a == 5:
            base = "FFFFFF"
        else:
            base = "FF8383"

        if blush in [1, 2, 3, 4]:
            z = blush + 170
        elif blush == 5:
            z = 174
            opacity = '0'
        elif blush in [6, 7]:
            z = blush + 169
        elif blush == 8 or blush == 9:
            z = 182
        elif a == 10:
            opacity = '20'

        z = str(z)

        return z, x, y, rotation, xs, ys, xskew, yskew, opacity, base, trim, shade, line

    def face_shadow() -> tuple:
        """
        Transcrit l'ombre du visage GC dans GL2.
        Returns:
            tuple: valeur de l'ombre du visage (accessoire du visage 4) GL2 et ses caractéristiques.
        """
        z = 0
        x, y, rotation = '0', '0', '0'
        xs, ys = '20', '20'
        xskew, yskew = '0', '0'
        opacity = "0"
        base, trim, line = fix_colors(data_gl.get("pglasc"), lg)
        shade = base
        dico_face_shadow = {27: 4, 28: 8, 29: 9}
        a = dico_face_shadow.get(data_gl.get("pacce"), 0)

        if a == 4:
            z = 204
            opacity = '12'
        elif a == 8:
            z = 204
            opacity = '20'
        elif a == 9:
            z = 205
            opacity = '20'

        z = str(z)

        return z, x, y, rotation, xs, ys, xskew, yskew, opacity, base, trim, shade, line

    def eyes() -> tuple:
        """
        Transcrit l'accessoire des yeux 23 ou 13 GC dans GL2.
        Returns:
            tuple: valeur de l'accessoire (accessoire du visage 4) GL2 et ses caractéristiques.
        """
        z = 0
        x, y, rotation = '0', '0', '0'
        xs, ys = '20', '15'
        xskew, yskew = '0', '0'
        opacity = '0'
        base = trim = line = shade = 'FFFFFF'

        if data_gl.get('peyes') == 13:
            z = '75'
            x, y = '3', '-3'
            ys = '14'
            xskew = '2'
            base = trim = line = shade = fix_colors(data_gl.get('eyecolor'), lg)
        elif data_gl.get('peyes') == 23:
            z = '89'
            base = trim = line = shade = '020202'

        return z, x, y, rotation, xs, ys, xskew, yskew, opacity, base, trim, shade, line

    def default() -> tuple:
        """
        Donne des valeurs par défaut.
        Returns:
            tuple: valeurs par défault (accessoire du visage 4) GL2.
        """
        z = '0'
        x, y, rotation = '0', '0', '0'
        xs, ys = '20', '15'
        xskew, yskew = '0', '0'
        opacity = '0'
        base = trim = line = shade = 'FFFFFF'

        return z, x, y, rotation, xs, ys, xskew, yskew, opacity, base, trim, shade, line
    
    try:
        if type == '0':
            conditions = [
                    ("Ombre du visage", lambda: formulaire.get('shadow') == "oui", face_shadow),
                    ("Blush", lambda: data_gl.get("pblus") != 0, blush),
                    ("Yeux", lambda: data_gl.get('peyes') in [13, 23], eyes),
                    ("Default", lambda: True, default)
            ]

            if formulaire.get("blush") == 'oui':
                conditions = [
                    ("Blush", lambda: data_gl.get("pblus") != 0, blush),
                    ("Ombre du visage", lambda: formulaire.get('shadow') == "oui", face_shadow),
                    ("Yeux", lambda: data_gl.get('peyes') in [13, 23], eyes),
                    ("Default", lambda: True, default)
                ]

            for _, condition, action in conditions:
                if condition():
                    return action()
                
        else:
            (b, x_face, y_face, rotat_face, xs_face, ys_face, main, sub, outline) = fix_face_acc_1(type, data_gl, lg)
            #print(f"Coordonnées de l'accessoire {a} du visage GC:", data_gl.get('x_face_acc_' + a), data_gl.get('y_face_acc_' + a))
            if int(x_face) > 20:
                x = fix_x_y(x_face, 'x', lg)
            else:
                x = x_face
            #y = fix_x_y(data_gl.get('y_face_acc_' + a), 'y', lg)
            y = int(y_face)
            #print(f"Coordonnées de l'accessoire {a} du visage GL2:", x, y)
            rotation = rotat_face
            xs, ys = fix_xs_ys(xs_face, lg), fix_xs_ys(ys_face, lg)
            xskew, yskew = '0', '0'
            opacity = '1'
            base, trim, line = main, sub, outline
            shade = '020202'

            if int(b) == 0:
                z = 0
            elif 1 <= int(b) <= 12:
                z = int(b) + 1
            elif int(b) == 13:
                z = choice([1, 14])
            elif 14 <= int(b):
                z = int(b) + 1

            if int(b) == 36:
                line = sub
            elif int(b) in [40, 64, 66, 84, 100, 101, 102, 110, 113, 114, 117]:
                trim, base = main, sub
            elif int(b) in [42, 62, 72, 73, 78, 82, 83, 13]:
                trim = line
            elif int(b) == 122:
                line, trim = sub, outline

            return str(z), x, y, rotation, xs, ys, xskew, yskew, opacity, base, trim, shade, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_face_acc_2, e))

def fix_neck(a: str, data_gl: dict, lg: str) -> tuple:
    """
    Transcrit l'accessoire du cou (de devant ou de derrière) GC dans GL2.
    Args:
        a: type de l'accessoire du cou (devant, "1" ou derrière, "2") GC.
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns: 
        tuple: valeur de l'accessoire du cou (de devant de derrière) GL2 et ses
            caractéristiques.
    """
    b = data_gl.get("pscar")
    x, y, rotation = '0', '1', '0'
    xs, ys = '20', '20'
    xskew, yskew = '0', '0'
    opacity = '1'
    base, trim, _ = fix_colors(data_gl.get("pscarc"), lg, data_gl.get("pscara"))
    shade = line = '020202'

    if a == "1":
        if b <= 52:
            za = b
        elif b == 53:
            za = 52
        elif 54 <= b:
            za = b - 1    
    else: # bottom
        za = 0
        shirt = data_gl.get("pshir")
        if shirt == 98:
            za = 38
            base = "333333"

    if za == 0:
        z = 0
    elif 1 <= za <= 28:
        z = b
    elif 30 <= za:
        z = b - 1

    if za in [32, 36, 40, 41, 56, 62, 64, 66]:
        trim, base, _ = fix_colors(data_gl.get("pscarc"), lg, data_gl.get("pscara"))
    elif za == 67:
        shade = 'FFFFFF'
        opacity = '20'

    try:
        return str(z), x, y, rotation, xs, ys, xskew, yskew, opacity, base, trim, shade, line
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_neck, e))
        