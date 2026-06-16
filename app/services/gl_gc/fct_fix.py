### ----------------------------------------------------------------------- ###
                            ### Importations ###
### ----------------------------------------------------------------------- ###

    # Importations de modules internes
from app.services.json import la

    # Importation de module externe
import colorsys

### ----------------------------------------------------------------------- ###
                ### Fonctions de convertion pour la tête ###
### ----------------------------------------------------------------------- ###

def fix_color(a: str, data_gl: dict, lg: str) -> str:
    """
    Fonction permettant de transcrire la couleur GL dans GC.
    Args: 
        a: numéro de la couleur à transcrire.
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Return: code hexadécimal de la couleur.
    """

    color = {
        1: "FCFFCD", 2: "CBFFD0", 3: "C2FDFF", 4: "E0E1FF", 5: "EBE0FF", 
        6: "F5D9FF", 7: "FFDEDE", 8: "FFD9C2", 9: "FFDEC4", 10: "FFF5D4",
        11: "D7FF96", 12: "9DFF95", 13: "8EFBFF", 14: "8ACEFF", 15: "A487FF", 
        16: "EDBDFF", 17: "FFBBDC", 18: "FFBF98", 19: "F7D4AA", 20: "FFF3A1",
        21: "B5FF3C", 22: "51FF38", 23: "3CFFF9", 24: "3FC4FF", 25: "8C3FFF",
        26: "FF48DF", 27: "FF3C87", 28: "FF3F3F", 29: "F3A050", 30: "FFEB58",
        31: "6B6B00", 32: "007904", 33: "007591", 34: "01449F", 35: "6B388A",
        36: "844580", 37: "9F396B", 38: "803723", 39: "AA6D23", 40: "C29831",
        41: "3A3A00", 42: "004322", 43: "003F4F", 44: "003274", 45: "3A027E",
        46: "770463", 47: "720226", 48: "7B0000", 49: "832B01", 50: "513121",
        51: "A4AA6E", 52: "71AA6D", 53: "537E80", 54: "6C71A4", 55: "68568C",
        56: "AA6BA9", 57: "8C5467", 58: "A6434C", 59: "9F7554", 60: "9A8E54",
        61: "7B8052", 62: "3B5D51", 63: "3B595B", 64: "525270", 65: "525270",
        66: "8C5888", 67: "8C5467", 68: "8C4A4A", 69: "6B4637", 70: "74674B",
        71: "433E26", 72: "3B5838", 73: "2F3848", 74: "2F3848", 75: "2F3848",
        76: "432A41", 77: "432A41", 78: "413626", 79: "413626", 80: "513D34",
        81: "F7CCB7", 82: "BB9178", 83: "8A624F", 84: "413626", 85: "382B23",
        86: "FFFFFF", 87: "D4C6BC", 88: "7B7B7B", 89: "514943", 90: "202020",
        91: "FFFAB6", 92: "F7D095", 93: "F0DA72", 94: "91FFB9", 95: "4BB68F",
        96: "006461", 97: "D4DEB2", 98: "B1DEB5", 99: "ADDED9", 100: "ABCBDE",
        101: "B2AEDB", 102: "D0B4DB", 103: "DBB2C6", 104: "DBB0B0",
        105: "DBBCAC", 106: "DBD5AA", 107: "9F8F86", 108: "B1FFDA",
        109: "6C71A4", 110: "4C97D9", 111: "5478E0", 112: "5C47B7",
        113: "924ABE", 114: "B15482", 115: "A6434C", 116: "F5EAE2",
        117: "F3DABC", 118: "CB9B84", 119: "A9B6DE", 120: "020025"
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
    Return: code hexadécimal de la couleur de contour.
    """

    color = {
        1: "707453", 2: "558052", 3: "52806F", 4: "525270", 5: "525270",
        6: "68568C", 7: "643F61", 8: "694F43", 9: "6B4637", 10: "6D653B",
        11: "433E26", 12: "224D26", 13: "19484D", 14: "8ACEFF", 15: "24214D",
        16: "41224D", 17: "3A232B", 18: "4D2020", 19: "46291B", 20: "46291B",
        21: "1E2C00", 22: "002A15", 23: "00413F", 24: "00232C", 25: "14002C",
        26: "270021", 27: "3A232B", 28: "3A1F17", 29: "46291B", 30: "3A1F17",
        31: "052700", 32: "052700", 33: "002322", 34: "020025", 35: "020025",
        36: "191919", 37: "27170F", 38: "2A000D", 39: "27170F", 40: "27170F",
        41: "020025", 42: "020025", 43: "020025", 44: "020025", 45: "020025",
        46: "020025", 47: "020025", 48: "020025", 49: "020025", 50: "020025",
        51: "433E26", 52: "223320", 53: "2F3848", 54: "252C3C", 55: "303146",
        56: "432A41", 57: "3A232B", 58: "513121", 59: "382B23", 60: "382B23",
        61: "202020", 62: "191919", 63: "202020", 64: "202020", 65: "202020",
        66: "232535", 67: "191919", 68: "27170F", 69: "191919", 70: "27170F",
        71: "191919", 72: "052700", 73: "191919", 74: "191919", 75: "191919",
        76: "191919", 77: "191919", 78: "191919", 79: "191919", 80: "191919",
        81: "54473C", 82: "382B23", 83: "27170F", 84: "191919", 85: "020025",
        86: "514943", 87: "333333", 88: "352E2B", 89: "020025", 90: "020025",
        91: "9A8E54", 92: "AA6D23", 93: "803723", 94: "3B595B", 95: "00413F",
        96: "002A15", 97: "707453", 98: "558052", 99: "52806F", 100: "525270", 
        101: "525270", 102: "643F61", 103: "643F61", 104: "6B4637", 
        105: "694F43", 106: "6D653B", 107: "54473C", 108: "6D97AA", 
        109: "232535", 110: "1B384D", 111: "24214D", 112: "24214D",
        113: "41224D", 114: "4D223C", 115: "4D0119", 116: "514943",
        117: "54473C", 118: "413626", 119: "474F5B", 120: "020025"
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
        formulaire: réponse au formulaire du siteweb.
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Return: code hexadécimal de la seconde couleur des cheveux.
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
    Return, code RGB de la couleur.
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
        r: v: b: parties du code RGB de la couleur.
        lg: langue du siteweb.
    Return: code hexadécimal de la couleur.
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
    Return: code hexadécimal de la couleur après transcription.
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
