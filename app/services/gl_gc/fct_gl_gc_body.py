### ----------------------------------------------------------------------- ###
                        ### Importations  ###
### ----------------------------------------------------------------------- ###
    # Importations de module interne
from app.services.docjson import la
from app.services.gl_gc.fct_fix import fix_skin_color, fix_skin_outline

import random
from random import choice
### ----------------------------------------------------------------------- ###
                ### Fonction de convertion pour le corps ###
### ----------------------------------------------------------------------- ###

def fix_icon(data_gl: dict, lg: str) -> str:
    """
    Fonction permettant de transcrire l'icône GL dans GC.
    Args:
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        str: icône.
    """
    try:
        return str(data_gl.get("pgend"))
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_icon")} {e}")

def fix_skin(data_gl: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire l'icône GL dans GC.
    Args:
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: couleurs de la peau.
    """
    main = fix_skin_color(data_gl.get("pskinc"), data_gl, lg)
    outline = fix_skin_outline(data_gl.get("pskinc"), data_gl, lg)

    try:
        return main, outline
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_skin")} {e}")

def fix_xs_head_size_height(data_gl: dict, lg: str, formulaire: dict) -> tuple:
    """
    Fonction permettant de déterminer l'échelle de la taille et de la tête
    dans GC et de transcrire la taille et la tête GL dans GC.
    Args:
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
        formulaire: dictionnaire des données du formulaire.
    Returns:
        tuple: caractéristiques de la tête et de la taille.
    """
    dico_xs_head_height = {
        10: ("11", "19"), 9: ("13", "18"), 8: ("15", "17"), 7: ("17", "17"), 
        6: ("19", "6"), 5: ("1", "4"), 4: ("3", "4"), 3: ("5", "3"),
        2: ("7", "2"), 1: ("9", "2")
    }
    a = b = dico_xs_head_height.get(data_gl.get("pheig"))

    height, head_size = a
    xs_height, xs_head = b
    
    if 240 < data_gl.get("pstan") < 253:
        if int(xs_height) < 11:
            xs_height = int(xs_height) + (11 - int(height))
        else:
            xs_height = int(xs_height) - (int(height) - 11)

    elif 228 < data_gl.get("pstan") < 241:
        if int(xs_height) < 11:
            xs_height = int(xs_height) - int(height) - 2
        else:
            xs_height = int(xs_height) - int(height)
    else:
        if formulaire.get("headsize") == 5:       
            head_size = 13
            xs_head = 17
        elif formulaire.get("headsize") == 6:       
            head_size = 15
            xs_head = 33
        elif formulaire.get("headsize") == 7:       
            head_size = 16
            xs_head = 20
        elif formulaire.get("headsize") == 1:
            head_size = 17
            xs_head = 31
        elif formulaire.get("headsize") == 2:
            head_size = 18
            xs_head = 31
        elif formulaire.get("headsize") == 3:
            head_size = 1
            xs_head = 4
        elif formulaire.get("headsize") == 4:
            head_size = 3
            xs_head = 8
        
    try:
        return height, xs_height, head_size, xs_head
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_xs_head_size_height")} {e}")

def fix_pose(data_gl: dict, formulaire: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire la pose GL dans GC.
    Args:
        data_gl: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: caractéristiques de la pose et de la rotation de la tête.
    """
    a = data_gl.get("pstan")

    dico_pose = {
        2: "2", 3: "3", 4: "72", 5: "311", 6: "312", 7: "8", 8: "136",  9: "32", 
        10: "33", 11: "34", 12: "35", 13: "36", 14: "37", 15: "73", 16: "99", 17: "109", 
        18: "16", 19: "16", 20: "49", 21: "50", 22: "51", 23: "52", 24: "53", 25: "54", 
        26: "55", 27: "56", 28: "56", 29: "57", 30: "58", 31: "59", 32: "60", 33: "61", 
        34: "62", 35: "63", 36: "64", 37: "65", 38: "66", 39: "67", 40: "68", 41: "69", 
        42: "70", 43: "149", 44: "150", 45: "151", 46: "152", 47: "153", 48: "348", 
        49: "14", 50: "15", 51: "134", 52: "38", 53: "136", 54: "137", 55: "138", 
        56: "155", 57: "155", 58: "225", 60: "155", 63: "40", 64: "41", 65: "9",
        66: "10", 67: "139", 68: "39", 69: "241", 70: "229", 71: "234", 72: "236", 
        73: "265", 74: "239", 75: "269", 76: "243", 77: "244", 78: "301", 79: "302", 
        80: "303", 81: "304", 82: "307", 83: "308", 84: "205", 85: "217", 86: "278", 
        87: "533", 88: "313", 90: "552", 91: "553", 92: "535", 93: "319", 94: "11", 
        95: "12", 99: "378", 100: "379", 101: "416", 103: "317", 104: "318", 105: "337", 
        106: "338", 107: "342", 108: "13", 109: "253", 110: "270", 111: "353", 112: "323", 
        113: "275", 114: "26", 115: "26", 116: "27", 117: "28", 118: "29", 119: "30",
        120: "31", 121: "380", 122: "93", 123: "217", 124: "145", 125: "145", 126: "281",
        127: "282", 128: "24", 129: "25", 130: "271", 131: "273", 132: "126", 133: "128",
        135: "225", 136: "37", 137: "329", 138: "325", 139: "373", 140: "374", 
        141: "230", 142: "232", 143: "17", 144: "132", 145: "169", 146: "172", 
        147: "173", 148: "174", 150: "176", 151: "186", 152: "189", 153: "192", 
        154: "315", 155: "316", 157: "18", 158: "19", 159: "20", 160: "21", 161: "22", 
        162: "22", 163: "71", 164: "23", 165: "77", 167: "104", 168: "104", 169: "245",
        171: "95", 172: "96", 173: "135", 174: "2", 178: "4", 179: "5", 180: "6", 
        181: "7", 182: "433", 183: "434", 184: "439", 185: "440", 186: "463", 
        187: "464", 188: "457", 189: "458", 190: "421", 191: "422", 192: "423",
        193: "424", 194: "425", 195: "426", 196: "493", 197: "494", 198: "496",
        199: "497", 200: "529", 201: "530", 202: "531", 232: "33", 233: "38", 237: "155", 
        238: "155", 239: "172", 240: "173", 244: "33", 245: "38", 249: "155", 250: "155", 
        251: "172", 252: "173", 253: "505", 254: "506", 255: "507", 256: "508", 257: "509",
        258: "510", 259: "511", 260: "512", 261: "513", 262: "514", 263: "515", 264: "516", 
        302: "33", 303: "18", 304: "25", 305: "32", 306: "19", 308: "56", 309: "20",
        310: "21", 311: "22", 312: "23", 313: "13", 314: "49", 315: "50", 316: "51",
        317: "52", 318: "53", 319: "54", 320: "55", 321: "56", 322: "57", 323: "58",
        324: "61", 325: "62", 326: "63", 327: "65", 328: "66", 329: "67", 330: "68",
        331: "69", 332: "70", 333: "149", 334: "150", 335: "151", 336: "152", 337: "72",
        339: "34", 340: "40", 342: choice(["238", "239"]), 343: choice(["242", "243", "228"]),
        344: "378", 345: "10", 346: "337", 347: "28", 348: "29", 349: "30", 
        350: choice(["73", "74", "75", "76"]), 351: choice(["97", "98", "99", "100"]), 353: "71",
        354: "59", 356: "25", 357: "32", 358: choice(["403", "404"]), 361: choice(["79", "80"]),
        362: choice(["77", "78"]), 364: choice(["104", "103"]), 365: choice(["104", "103"]),
        366: choice(["245", "246"]), 368: "124", 369: "95", 370: "96", 372: choice(["142", "143"]),
        374: choice(["413", "414"]), 377: "4", 378: "5", 379: choice(["6", "7"]), 381: choice(["6", "7"]),
        383: choice(["6", "7"]), 385: "433", 386: "434", 387: "434", 388: "439", 389: "439", 390: "439",
        391: "463", 392: choice(["464", "465", "466"]), 393: "464", 394: "467", 395: choice(["468", "467"]),
        396: choice(["468", "467"]), 397: "421", 400: "422", 401: "423", 405: "424", 406: "429", 407: "425",
        408: "426", 409: "493", 410: "502", 411: "494", 412: "496", 413: "497", 414: "498", 415: "529",
        416: choice(["529", "530"]), 417: "531", 419: choice(["553", "554"]), 420: "239" 
    }

    pose = dico_pose.get(a, 1)

    dico_rotat_head = {
        18: "19", 19: "6", 28: "6", 57: "4", 115: "12", 125: "6", 162: "12", 165: "12",
        168: "12", 230: "6", 231: "20", 238: "6", 242: "6", 243: "20", 250: "6", 362: "13",
        365: "12", 387: "20", 389: "4",
    }
    rotat_head = dico_rotat_head.get(a, "1")

    if a in [115]:
        flip = 2
    else:
        flip = 1
    
    rotat_pose = 0

    if formulaire.get("shadow") == "oui":
        shadow = "1"
    else:
        shadow = "0"
    main_shadow = "020202"

    l_hand, r_hand = "1", "2"

    if (int(pose) in 
        [4, 5, 18, 22, 23, 25, 30, 39, 56, 58, 59, 63, 67, 68, 77, 78, 103, 104, 139, 152, 
            153, 154, 238, 239, 278]):
        l_hand = "2"
    if int(pose) in [317, 529, 530, 531]:
        r_hand = "1"

    try:
        return pose, rotat_head, flip, rotat_pose, shadow, main_shadow, l_hand, r_hand
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_pose")} {e}")

