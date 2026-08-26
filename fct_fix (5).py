### ----------------------------------------------------------------------- ###
                            ### Importations ###
### ----------------------------------------------------------------------- ###

    # Importations de modules internes
from app.services.docjson import la

    # Importation de module externe
import colorsys

### ----------------------------------------------------------------------- ###
                ### Fonctions pour faciliter la convertion ###
### ----------------------------------------------------------------------- ###

def fix_color(a: str, data_gl: dict, lg: str) -> str:
    """
    Fonction permettant de transcrire la couleur GL dans GC.
    Args:
        a: numéro de la couleur à transcrire.
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        str: code hexadécimal de la couleur.
    """

    color = {
        1: "FCFFCD", 2: "CBFFD0", 3: "C2FDFF", 4: "E0E1FF", 5: "EBE0FF", 
        6: "F5D9FF", 7: "FFDEDE", 8: "FFD9C2", 9: "FFDEC4", 10: "FFF5D4",
        11: "D7FF96", 12: "9DFF95", 13: "8EFBFF", 14: "8ACEFF", 15: "A487FF", 
        16: "EDBDFF", 17: "FFBBDC", 18: "FFBF98", 19: "F7D4AA", 20: "FFF3A1",
        21: "B5FF3C", 22: "51FF38", 23: "3CFFF9", 24: "3FC4FF", 25: "8C3FFF",
        26: "FF48DF", 27: "FF3C87", 28: "FF3F3F", 29: "F3A050", 30: "FFEB58",
        31: "6B6B00", 32: "007904", 33: "007591", 34: "01449F", 35: "6B388A",
        36: "844580", 37: "9F396B", 38: "9F0000", 39: "AA6D23", 40: "C29831",
        41: "3A3A00", 42: "004322", 43: "003F4F", 44: "003274", 45: "3A027E",
        46: "770463", 47: "720226", 48: "7B0000", 49: "832B01", 50: "513121",
        51: "A4AA6E", 52: "71AA6D", 53: "537E80", 54: "6C71A4", 55: "68568C",
        56: "AA6BA9", 57: "8C5467", 58: "A6434C", 59: "9F7554", 60: "9A8E54",
        61: "7B8052", 62: "3B5D51", 63: "3B595B", 64: "525270", 65: "525270",
        66: "8C5888", 67: "8C5467", 68: "8C4A4A", 69: "6B4637", 70: "74674B",
        71: "433E26", 72: "3B5838", 73: "2F3848", 74: "2F3848", 75: "2F3848",
        76: "432A41", 77: "432A41", 78: "413626", 79: "413626", 80: "513D34",
        81: "F7CCB7", 82: "BB9178", 83: "8A624F", 84: "413626", 85: "382B23",
        86: "FFFFFF", 87: "D4C6BC", 88: "7B7B7B", 89: "514943", 90: "191919",
        91: "FFFAB6", 92: "F7D095", 93: "F0DA72", 94: "91FFB9", 95: "4BB68F",
        96: "006461", 97: "D4DEB2", 98: "B1DEB5", 99: "ADDED9", 100: "ABCBDE",
        101: "B2AEDB", 102: "D0B4DB", 103: "DBB2C6", 104: "DBB0B0",
        105: "DBBCAC", 106: "DBD5AA", 107: "9F8F86", 108: "B1FFDA",
        109: "6C71A4", 110: "4C97D9", 111: "5478E0", 112: "5C47B7",
        113: "924ABE", 114: "B15482", 115: "A6434C", 116: "F5EAE2",
        117: "F3DABC", 118: "CB9B84", 119: "A9B6DE", 120: "020202"
    }

    try:
        return color.get(a)
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_color")} {e}")
    
def fix_outline(a: str, data_gl: dict, lg: str) -> str:
    """
    Fonction permettant de transcrire la couleur de contour GL dans GC.
    Args:
        a: numéro de la couleur principale des cheveux à transcrire.
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        str: code hexadécimal de la couleur de contour.
    """

    color = {
        1: "707453", 2: "558052", 3: "52806F", 4: "525270", 5: "525270",
        6: "68568C", 7: "643F61", 8: "694F43", 9: "6B4637", 10: "6D653B",
        11: "433E26", 12: "224D26", 13: "19484D", 14: "8ACEFF", 15: "24214D",
        16: "41224D", 17: "3A232B", 18: "4D2020", 19: "46291B", 20: "46291B",
        21: "1E2C00", 22: "002A15", 23: "00413F", 24: "00232C", 25: "14002C",
        26: "270021", 27: "3A232B", 28: "3A1F17", 29: "46291B", 30: "3A1F17",
        31: "052700", 32: "052700", 33: "002322", 34: "020202", 35: "020202",
        36: "191919", 37: "27170F", 38: "2A000D", 39: "27170F", 40: "27170F",
        41: "020202", 42: "020202", 43: "020202", 44: "020202", 45: "020202",
        46: "020202", 47: "020202", 48: "020202", 49: "020202", 50: "020202",
        51: "433E26", 52: "223320", 53: "2F3848", 54: "252C3C", 55: "303146",
        56: "432A41", 57: "3A232B", 58: "513121", 59: "382B23", 60: "382B23",
        61: "020202", 62: "191919", 63: "020202", 64: "020202", 65: "020202",
        66: "232535", 67: "191919", 68: "27170F", 69: "191919", 70: "27170F",
        71: "191919", 72: "052700", 73: "191919", 74: "191919", 75: "191919",
        76: "191919", 77: "191919", 78: "191919", 79: "191919", 80: "191919",
        81: "54473C", 82: "382B23", 83: "27170F", 84: "191919", 85: "020202",
        86: "514943", 87: "333333", 88: "352E2B", 89: "020202", 90: "020202",
        91: "9A8E54", 92: "AA6D23", 93: "803723", 94: "3B595B", 95: "00413F",
        96: "002A15", 97: "707453", 98: "558052", 99: "52806F", 100: "525270", 
        101: "525270", 102: "643F61", 103: "643F61", 104: "6B4637", 
        105: "694F43", 106: "6D653B", 107: "54473C", 108: "6D97AA", 
        109: "232535", 110: "1B384D", 111: "24214D", 112: "24214D",
        113: "41224D", 114: "4D223C", 115: "4D0119", 116: "514943",
        117: "54473C", 118: "413626", 119: "474F5B", 120: "020202"
    }

    try:
        return color.get(a)
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_outline_hair")} {e}")
    
def fix_sub_hair(formulaire: dict, data_gl: dict, lg: str) -> str:
    """
    Fonction permettant de transcrire la seconde couleur des cheveux 
    GL dans GC.
    Args:
        formulaire: réponses au formulaire du siteweb.
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        str: code hexadécimal de la seconde couleur des cheveux.
    """
    try:
        if formulaire.get("hair") == "oui":
            return fix_color(data_gl.get("fadecolor"), data_gl, lg)
        else:
            return fix_color(data_gl.get("haircolor"), data_gl, lg)
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_sub_hair")} {e}")
    
def hex_to_rgb(hex_code: str, lg: str) -> tuple:
    """
    Fonction permettant de passer du code héxadécimale d'une couleur 
    à son code RGB.
    Args:
        hex_code: code hexadécimal de la couleur.
        lg: langue du siteweb.
    Returns:
        tuple: code RGB de la couleur.
    """
    rvb = tuple(int(hex_code[i:i+2], 16) for i in (0, 2, 4))
    r, v, b = rvb

    try:
        return r, v, b
    except Exception as e:
        raise Exception(f" {la.get(lg).get("hex_to_rbg")} {e}")

def rgb_to_hex(r: str, v: str, b: str, lg: str) -> str:
    """
    Fonction permettant de passer du code RGB d'une couleur à son code
    héxadécimal.
    Args:
        r: partie rouge du code RGB de la couleur.
        v: partie verte du code RGB de la couleur.
        b: partie bleue du code RGB de la couleur.
        lg: langue du siteweb.
    Returns:
        str: code hexadécimal de la couleur.
    """
    code_hex = "#{:02x}{:02x}{:02x}".format(r, v, b)
    couleur = code_hex.lstrip('#')

    try:
        return couleur.upper()
    except Exception as e:
        raise Exception(f"{la.get(lg).get("rgb_to_hex")} {e}")
    
def eye_outline_color(eyecolor_hex: str, lg: str) -> str:
    """
    Fonction permettant de passer du code RGB d'une couleur à son code
    héxadécimal.
    Args:
        eyecolor_hex: code hexadécimal de la couleur de l'oeil.
        lg: langue du siteweb.
    Returns:
        str: code hexadécimal de la couleur après transcription.
    """
    r, g, b = rgb_to_hex(eyecolor_hex)

    h, s, v = colorsys.rgb_to_hsv(r, g, b)

    new_s = s * 0.7  # Réduire la saturation de 30%
    new_v = v * 0.6  # Réduire la valeur de 40%

    new_r, new_g, new_b = colorsys.hsv_to_rgb(h, new_s, new_v)

    outline_color = rgb_to_hex(new_r, new_g, new_b)

    try:
        return outline_color
    except Exception as e:
        raise Exception(f"{la.get(lg).get("eye_outline_color")} {e}")

def fix_skin_color(a: str, data_gl: dict, lg: str) -> str:
    """
    Fonction permettant de transcrire la couleur de la peau GL dans GC.
    Args:
        a: numéro de la couleur de la peau à transcrire.
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        str: code hexadécimal de la couleur de la peau.
    """

    color = {
        1: "FFF9E7", 2: "FFF0E7", 3: "FFE7D9", 4: "FFD9C2", 5: "F7CCB7", 
        6: "F7D4AA", 7: "E9DBC0", 8: "D4C6BC", 9: "CB9B84", 10: "FFBB7B", 
        11: "FFF7C2", 12: "DBD5AA", 13: "B6A687", 14: "A39482", 15: "8A6E5E", 
        16: "694F43", 17: "513D34", 18: "382B23", 19: "27170F", 20: "191919",
        21: "DEECFF", 22: "8ACEFF", 23: "B1FFDA", 24: "71AA6D", 25: "FFBBDC", 
        26: "C49067", 27: "FF9441", 28: "FFF3A1", 29: "EEC07A", 30: "A9B6DE", 
        31: "8993CB", 32: "57598C", 33: "86CBC5", 34: "3B5838", 35: "FF93EC", 
        36: "A6434C", 37: "B1522F", 38: "FFEB58", 39: "AA6D23", 40: "7F7EA6",
        41: "4638FF", 42: "3A82FF", 43: "3CFFF9", 44: "B5FF3C", 45: "D4BDFF", 
        46: "FF3F3F", 47: "FFFFFF", 48: "B4BFCD", 49: "333333", 50: "191919"
    }

    try:
        return color.get(a)
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_skin_color")} {e}")
    
def fix_skin_outline(a: str, data_gl: dict, lg: str) -> str:
    """
    Fonction permettant de transcrire la couleur de contour de la peau 
    GL dans GC.
    Args:
        a: numéro de la couleur de la peau à transcrire.
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        str: code hexadécimal de la couleur de contour de la peau.
    """

    color = {
        1: "796D68", 2: "7E705F", 3: "54473C", 4: "513D34", 5: "5F4536", 
        6: "694F43", 7: "74674B", 8: "513D34", 9: "513D34", 10: "513121",
        11: "74674B", 12: "513D34", 13: "514943", 14: "413626", 15: "33251D",
        16: "191919", 17: "191919", 18: "020202", 19: "020202", 20: "020202",
        21: "394E5D", 22: "394E5D", 23: "3B5838", 24: "223320", 25: "643C4A",
        26: "562D25", 27: "562D25", 28: "6D653B", 29: "6D653B", 30: "414D69",
        31: "414D69", 32: "24214D", 33: "3B595B", 34: "002A15", 35: "4D223C",
        36: "4D2020", 37: "832B01", 38: "6B6B00", 39: "46291B", 40: "2F3848",
        41: "08016D", 42: "003274", 43: "006461", 44: "3A5403", 45: "525270",
        46: "541B00", 47: "989898", 48: "585858", 49: "020202", 50: "020202"
        }

    try:
        return color.get(a)
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_skin_outline")} {e}")

def fix_bg_fg(lg: str) -> tuple:
    """
    Fonction permettant de définir les caractéristiques 
    de l'arrière-plan et du premier plan dans GC.
    Args:
        lg: langue du siteweb.
    Returns:
        tuple: caracteristiques de l'arrière-plan et du 
        premier plan dans GC.
    """
    bg, fg = "1", "1"
    x_bg, y_bg, xs_bg, ys_bg = "0", "0", "1", "1"
    tint_bg = tint_fg = "0"
    bg_tint_color = fg_tint_color = "020202"
    main_bg = sub_bg = "FFFFFF"

    try:
        return (bg, x_bg, y_bg, xs_bg, ys_bg, tint_bg, bg_tint_color, 
                main_bg, sub_bg, fg, tint_fg, fg_tint_color)
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_bg_fg")} {e}")
    
def create_message(formulaire: dict, data_gl: dict, lg: str) -> str:
    """
    Fonction permettant de faire un message d'alerte sur les différences notables
    lors de la converstion.
    Args:
        formulaire: réponse au formulaire du siteweb.
        data_gl: dictionnaire des données du personnage.
        lg: langue du siteweb.
    Returns:
        str: message d'alerte.
    """
    absence = ""
    difference = ""
    
    if (data_gl.get("pstan") in 
        [58, 59, 61, 89, 96, 97, 98, 102, 134, 166, 170, 175, 176, 177, 234, 235, 304, 307, 338, 341, 
            352, 355, 359, 360, 363, 367, 368, 371, 373, 380, 382, 398, 399, 402, 403, 404, 418] 
        or 203 <= data_gl.get("pstan") <= 228):
        absence += f"\n{la.get(lg).get("pose")}"
    if data_gl.get("ppony") in [67, 68]:
        absence += f"\n{la.get(lg).get("ponytail")}"
    if data_gl.get("pmout") in [64, 77, 84, 100, 147, 148, 149, 150, 160, 164, 171, 202]:
        absence += f"\n{la.get(lg).get("mouth")}"
    if data_gl.get("pacce") == 20:
        absence += f"\n{la.get(lg).get("face_acc")}"
    if data_gl.get("pshir") in [27, 28, 50, 58, 68, 69, 74, 88, 97, 99]:
        absence += f"\n{la.get(lg).get("shirt")}"
    if data_gl.get("pslee") == 53:
        absence += f"\n{la.get(lg).get("sleeves")}"
    if data_gl.get("pglov") in [12, 21, 22, 36]:
        absence += f"\n{la.get(lg).get("gloves")}"
    if data_gl.get("pfron") == 263 and data_gl.get("haircoloralt") != 121:
        absence += f"\n{la.get(lg).get("hair_highlight")}"

    difference += f"\n{la.get(lg).get("color")}"
    if data_gl.get("pstan") in [16, 60, 63, 125, 142, 173, 174, 212, 233] or 145 <= data_gl.get("pstan") <= 156:
        difference += f"\n{la.get(lg).get("pose")}"
    if formulaire.get("headsize") != 5:
        difference += f"\n{la.get(lg).get("headsize")}"
    if data_gl.get("peyes") in [33, 34, 35, 52, 61, 76, 81]:
        difference += f"\n{la.get(lg).get("eyes")}"
    if data_gl.get("ppupi") == 1 and data_gl.get("peyes") in [69, 71]:
        difference += f"\n{la.get(lg).get("pupils")}"
    if data_gl.get("pbrow") in [7, 10, 47, 48, 49, 50, 55]:
        difference += f"\n{la.get(lg).get("eyebrows")}"
    if formulaire.get("preset") in [3, 4, 5, 8, 9, 10]:
        difference += f"\n{la.get(lg).get("presets")}"
    if data_gl.get("pmout") in [35, 36, 50, 69, 71, 75, 76, 86, 105, 106, 108, 110, 114, 118, 119, 139, 152, 153, 157, 173, 174, 179]:
        difference += f"\n{la.get(lg).get("mouth")}"
    if data_gl.get("pacce") == 67:
        difference += f"\n{la.get(lg).get("nose")}"
    if data_gl.get("pglas") in [27, 28, 29, 30]:
        difference += f"\n{la.get(lg).get("face_shadow")}"
    if data_gl.get("pglas") not in [0, 15, 17, 18, 21, 25, 26, 27, 28, 29, 30, 32, 33, 45, 51, 52]:
        difference += f"\n{la.get(lg).get("position_glasses")}"
    if data_gl.get("pglas") in [15, 24]:
        difference += f"\n{la.get(lg).get("glasses")}"
    if data_gl.get("pacce") in [2, 5, 58, 78, 104]:
        difference += f"\n{la.get(lg).get("face_acc_middle")}"
    if data_gl.get("phat") in [83, 92, 94, 114]:
        difference += f"\n{la.get(lg).get("hat")}"
    if data_gl.get("pshir") in [16, 17, 18, 20, 21, 22, 23, 26, 31, 33, 48, 51, 54, 56, 59, 62, 71, 73, 92, 93, 94, 98, 100]:
        difference += f"\n{la.get(lg).get("shirt")}"
    if data_gl.get("pshir") == 78:
        difference += f"\n{la.get(lg).get("jacket")}"
    if data_gl.get("pslee") in [41, 48, 57, 62]:
        difference += f"\n{la.get(lg).get("sleeves")}"
    if data_gl.get("ppant") in [38, 42, 54]:
        difference += f"\n{la.get(lg).get("pants")}"
    if data_gl.get("ppant") in [17, 35, 36, 37, 40, 41, 44, 45, 53]:
        difference += f"\n{la.get(lg).get("socks")}"
    if data_gl.get("pshoe") == 43:
        difference += f"\n{la.get(lg).get("shoes")}"
    if data_gl.get("pbelt") == 58:
        difference += f"\n{la.get(lg).get("skirt")}"
    if data_gl.get("pglov") in [4, 14, 31]:
        difference += f"\n{la.get(lg).get("gloves")}"
    if data_gl.get("pscar") in [20, 53]:
        difference += f"\n{la.get(lg).get("scarf1")}"
    if data_gl.get("ptail") == 16:
        difference += f"\n{la.get(lg).get("tail")}"    
    if data_gl.get("pshie") in [2, 4]:
        difference += f"\n{la.get(lg).get("shield")}"
    if data_gl.get("pfron") in [132, 133, 134] and data_gl.get("haircoloralt") != 121:
        difference += f"\n{la.get(lg).get("hair_highlight")}"
    
    message = ""
    if absence and difference:
        message = f"{la.get(lg).get("absence")}{absence}\n{la.get(lg).get("difference")}{difference}"
    elif absence:
        message = f"{la.get(lg).get("absence")}{absence}"
    elif difference:
        message = f"{la.get(lg).get("difference")}{difference}"
    else:
        message = ""

    try:
        return message
    except Exception as e:
        raise Exception(f"{la.get(lg).get("create_message")} {e}")
    
