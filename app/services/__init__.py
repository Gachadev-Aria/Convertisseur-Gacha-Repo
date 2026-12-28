### -------------------------------------------------------------- ###
                ### Importations de modules externes ###
### -------------------------------------------------------------- ###

import json, math
from collections.abc import Callable
from random import choice

### -------------------------------------------------------------- ###
###                Importations de fichier json                    ###
### -------------------------------------------------------------- ###

with open("app/static/convertion/GC_GL2_poses.json", 
      'r', encoding='utf-8-sig') as fichier:
    GC_GL2_POSES = json.load(fichier)

with open("app/static/convertion/GL_GL2_poses.json", 
      'r', encoding='utf-8-sig') as fichier:
    GL_GL2_POSES = json.load(fichier)

with open("app/static/convertion/donnee_GL.json", 
      'r', encoding='utf-8-sig') as fichier:
    DONNEE_GL = json.load(fichier)

with open("app/static/pages/gl_gc.json", 
      'r', encoding='utf-8-sig') as fichier:
    GL_GC = json.load(fichier)

with open("app/static/convertion/rapport.json", 
      'r', encoding='utf-8-sig') as fichier:
    RA = json.load(fichier)

with open("app/static/convertion/requete.json", 
      'r', encoding='utf-8-sig') as fichier:
    RE = json.load(fichier)


### -------------------------------------------------------------- ###
###             Définitions de listes et dictionnaires             ###
### -------------------------------------------------------------- ###

ATTRIBUTS_GC = [
    'name', 'birthday', 'age', 'profil', 'creator', 'fav_color',
    'fav_food', 'location', 'personnality', 'job', 'fav_character', 'fav_club',
    'fav_title', 'icon', 'xs_height', 'height', 'pose', 'rotat_pose', 'flip',
    'shadow', 'face_layer_order', '1', 'front_hair', 'rear_hair', 'back_hair',
    'ponytail', 'ahoge', 'eyes', 'r_eye', 'eyebrows', 'r_eyebrow', 'pupils',
    'r_pupil', 'mouth', 'glasses', 'face_acc_top', 'face_acc_middle',
    'face_acc_bottom', 'hat', 'acc_top', 'acc_middle1', 'acc_middle2',
    'acc_bottom', 'shirt', 'jacket', 'sleeves', 'r_sleeve', 'pants', 'r_pants',
    'socks', 'r_sock', 'shoes', 'r_shoe', 'belt_skirt1', 'belt_skirt2',
    'gloves', 'r_glove', 'wrists', 'r_wrist', 'cape', 'scarf1', 'scarf2',
    'wings', 'r_wing', 'tail', 'shoulders', 'r_shoulder', 'l_prop', 'r_prop',
    '2', '3', 'shield', 'eyes_view', 'eyes_highlight', 'chin', 'nose', 'blush',
    'head_size', 'xs_head', 'rotat_head', 'blush_position', '4', 'l_hand',
    'r_hand', 'size_l_prop', 'size_r_prop', 'rotat_l_prop', 'rotat_r_prop',
    'size_shield', 'rotat_shield', 'knees', 'r_knee', 'logoshirt',
    'pose_logoshirt', 'face_shadow', 'tint', 'display_outlines','front_effect',
    'xs_front_effect', 'ys_front_effect', 'tint_front_effect', '5',
    'pet_choice', 'ani_blink', 'ani_wings', 'ani_cape', 'ani_tail', 'x_eyes',
    'y_eyes', 'xs_eyes', 'ys_eyes', 'rotat_eyes', 'x_r_eye', 'y_r_eye',
    'xs_r_eye', 'ys_r_eye', 'rotat_r_eye', 'x_pupils', 'y_pupils', 'xs_pupils',
    'ys_pupils', 'rotat_pupils', 'x_r_pupil', 'y_r_pupil', 'xs_r_pupil',
    'ys_r_pupil', 'rotat_r_pupil', 'x_eyebrows', 'y_eyebrows', 'xs_eyebrows',
    'ys_eyebrows', 'rotat_eyebrows', 'x_r_eyebrow', 'y_r_eyebrow',
    'xs_r_eyebrow', 'ys_r_eyebrow', 'rotat_r_eyebrow', 'x_mouth', 'y_mouth',
    'xs_mouth', 'ys_mouth', 'rotat_mouth', 'x_nose', 'y_nose', 'xs_nose',
    'ys_nose', 'rotat_nose', 'x_hat', 'y_hat', 'xs_hat', 'ys_hat', 'rotat_hat',
    'x_glasses', 'y_glasses', 'xs_glasses', 'ys_glasses', 'rotat_glasses',
    'x_acc_top', 'y_acc_top', 'xs_acc_top', 'ys_acc_top', 'rotat_acc_top',
    'x_acc_middle1', 'y_acc_middle1', 'xs_acc_middle1', 'ys_acc_middle1',
    'rotat_acc_middle1', 'x_acc_middle2', 'y_acc_middle2', 'xs_acc_middle2',
    'ys_acc_middle2', 'rotat_acc_middle2', 'x_acc_bottom', 'y_acc_bottom',
    'xs_acc_bottom', 'ys_acc_bottom', 'rotat_acc_bottom', 'x_face_acc_top',
    'y_face_acc_top', 'xs_face_acc_top', 'ys_face_acc_top',
    'rotat_face_acc_top', 'x_face_acc_middle', 'y_face_acc_middle',
    'xs_face_acc_middle', 'ys_face_acc_middle', 'rotat_face_acc_middle',
    'x_face_acc_bottom', 'y_face_acc_bottom', 'xs_face_acc_bottom',
    'ys_face_acc_bottom', 'rotat_face_acc_bottom', 'xs_cape', 'ys_cape',
    'rotat_cape', 'xs_tail', 'ys_tail', 'rotat_tail', 'x_wings', 'y_wings',
    'xs_wings', 'ys_wings', 'rotat_wings', 'preset', 'highlight',
    'x_front_hair', 'y_front_hair', 'xs_front_hair', 'ys_front_hair', 'x_ahoge',
    'y_ahoge', 'xs_ahoge', 'ys_ahoge', 'rotat_front_hair', 'rotat_back_hair',
    'rotat_ahoge', 'pet_shadow', 'pet_position', 'x_pet', 'y_pet', 'xs_pet',
    'ys_pet', 'rotat_pet', 'display_head', 'display_face', 'display_hair',
    'display_body', 'display_shoulder', 'display_hand', 'display_back_shoulder',
    'display_back_hand', 'display_thigh', 'display_foot', 'display_back_thigh',
    'display_back_foot', 'name_font', 'chat_font', 'bubble_type', 'emote',
    'chat_style', 'bg', 'x_bg', 'y_bg', 'xs_bg', 'ys_bg', 'tint_bg', 'fg',
    'tint_fg', 'x_back_hair', 'y_back_hair', 'xs_back_hair', 'ys_back_hair',
    'x_ponytail', 'y_ponytail', 'xs_ponytail', 'ys_ponytail', 'rotat_ponytail',
    'x_cape', 'y_cape', 'x_tail', 'y_tail', 'x_front_effect', 'y_front_effect',
    'behind_effect', 'x_behind_effect', 'y_behind_effect', 'xs_behind_effect',
    'ys_behind_effect', 'tint_behind_effect', 'rotat_front_effect',
    'rotat_behind_effect', 'x_l_prop', 'y_l_prop', 'x_r_prop', 'y_r_prop',
    'x_shield', 'y_shield', 'ani_front_hair', 'ani_back_hair', 'main_skin',
    'outline_skin', 'main_rear_hair', 'outline_rear_hair', 'sub_rear_hair',
    'main_front_hair', 'outline_front_hair', 'sub_front_hair', 'main_back_hair',
    'outline_back_hair', 'sub_back_hair', 'main_ponytail', 'outline_ponytail',
    'sub_ponytail', 'main_ahoge', 'outline_ahoge', 'sub_ahoge', 'acc_color',
    'high_color', 'main_eyes', 'outline_eyes', 'sub_eyes', 'main_r_eye',
    'outline_r_eye', 'sub_r_eye', 'main_pupils', 'outline_pupils',
    'main_r_pupil', 'outline_r_pupil', 'main_eyebrows', 'outline_eyebrows',
    'main_r_eyebrow', 'outline_r_eyebrow', 'main_glasses', 'outline_glasses',
    'sub_glasses', 'main_face_acc_top', 'outline_face_acc_top',
    'sub_face_acc_top', 'main_face_acc_middle', 'outline_face_acc_middle',
    'sub_face_acc_middle', 'main_face_acc_bottom', 'outline_face_acc_bottom',
    'sub_face_acc_bottom', 'main_blush', 'main_shirt_logo', 'main_nose',
    'outline_nose', 'main_mouth', 'outline_mouth', 'sub_mouth', 'main_hat',
    'outline_hat', 'sub_hat', 'main_acc_top','outline_acc_top', 'sub_acc_top',
    'main_acc_middle1', 'outline_acc_middle1', 'sub_acc_middle1',
    'main_acc_middle2', 'outline_acc_middle2', 'sub_acc_middle2',
    'main_acc_bottom', 'outline_acc_bottom', 'sub_acc_bottom', 'main_shirt',
    'outline_shirt', 'sub_shirt', 'main_jacket', 'outline_jacket', 'sub_jacket',
    'main_shoulders', 'outline_shoulders', 'sub_shoulders', 'main_r_shoulder',
    'outline_r_shoulder', 'sub_r_shoulder', 'main_sleeves', 'outline_sleeves',
    'sub_sleeves', 'main_r_sleeve', 'outline_r_sleeve', 'sub_r_sleeve',
    'main_pants', 'outline_pants', 'sub_pants', 'main_r_pants',
    'outline_r_pants', 'sub_r_pants', 'main_belt_skirt1', 'outline_belt_skirt1',
    'sub_belt_skirt1', 'main_belt_skirt2', 'outline_belt_skirt2',
    'sub_belt_skirt2', 'main_gloves', 'outline_gloves', 'sub_gloves',
    'main_r_glove', 'outline_r_glove', 'sub_r_glove', 'main_shoes',
    'outline_shoes', 'sub_shoes', 'main_r_shoe', 'outline_r_shoe', 'sub_r_shoe',
    'main_socks', 'outline_socks', 'sub_socks', 'main_r_sock', 'outline_r_sock',
    'sub_r_sock', 'main_cape', 'outline_cape', 'sub_cape', 'main_scarf1',
    'outline_scarf1', 'sub_scarf1', 'main_scarf2', 'outline_scarf2',
    'sub_scarf2', 'main_wings', 'outline_wings', 'sub_wings', 'main_r_wing',
    'outline_r_wing', 'sub_r_wing', 'main_tail', 'outline_tail', 'sub_tail',
    'main_l_prop', 'outline_l_prop', 'sub_l_prop', 'main_r_prop',
    'outline_r_prop', 'sub_r_prop', 'main_shield', 'outline_shield',
    'sub_shield', 'main_wrists', 'outline_wrists', 'sub_wrists', 'main_r_wrist',
    'outline_r_wrist', 'sub_r_wrist', 'main_knees', 'outline_knees',
    'sub_knees', 'main_r_knee', 'outline_r_knee', 'sub_r_knee', 'main_shadow',
    'main_tint', 'main_front_effect', 'name_font_color', 'chat_font_color',
    'main_bubble', 'outline_bubble', 'bg_tint_color', 'main_bg', 'sub_bg',
    'fg_tint_color', 'main_behind_effect'
]

DICO_POSE_GL_GC = {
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
    238: "155", 239: "172", 240: "173", 244: "33", 245: "38", 249: "161", 250: "161", 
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

DICO_POSE_GL_GN = {
    205: "608", 206: "608", 207: "608", 208: "609", 209: "610", 210: "611", 215: "612",
    216: "612", 217: "612", 218: "613", 219: "614"
}

ATTRIBUTS_POSES = [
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

DICO_FAV_CHARACTER_NAME = {
    frozenset(["Lado", "DJ Lado"]): choice([1, 220]), frozenset(["Luni", "Corrupted Luni", "DJ Luni", "Shadow Luni"]): choice([2, 182, 218, 258]), 
    "Snomallow": 3, "Reef": 4, "Blueberry Pielot": 5, "Glamm": 6, "Dreamy": 7, "Chris": 8, "Cyn": 9, "Sye": 10, "Mizumi": 11, "Saiki": 12, 
    "Sebastian": 13, "Orion": 14, "Felix": 15, "Fade": 16, frozenset(["VI and IV", "VI", "IV"]): 17, "Mash": 18, "Clover": 71, "Ohige Alien": 72,
    frozenset(["Nekomuu", "Cor. Nekomuu", "DJ Nekomuu"]): choice([19, 199, 237]), frozenset(["Angel Emiko", "Emiko", "Corrupted Emiko"]): choice([20, 200]), 
    "Dana": 21, "Fuyumi": 22, frozenset(["Moemura", "m o"]): choice([23, 203]), "Rennin": 24, frozenset(["Evylln", "Corrupted Evylln", "DJ Evylln"]): choice([25, 208, 239]), "Lexia": 26, 
    "Wolfychu": 27, "Kinen": 28, "Stefle": 29, "Zebulon": 30, "Charlotte": 31, frozenset(["TeaCaku", "Cor. TeaCaku"]): choice([32, 185]), 
    frozenset(["Zack6XZ", "Zack"]): 33, "Lyte": 35, "Cykopath": 36, frozenset(["Lemo", "Shadow Lemo", "S. Yuni & Lemo"]): choice([37, 260]), 
    frozenset(["Ramunade", "Cor. Ramunade", "DJ Ramunade"]): choice([38, 183, 219]), "Mofumofu": 39, frozenset(["Thomas Cat", "Thomas"]): 40, "Cedar": 41, 
    "Remmy": 42, frozenset(["Kiwi", "Corrupted Kiwi", "DJ Kiwi"]): choice([43, 187, 222]), "Ziel": 89, "Leon": 90, "Muu": 91, "Hotaru": 92,  
    frozenset(["Manami Lin", "Cor. Manami Lin", "DJ Manami Lin", "Shadow Manami", "Shadow Ryan & Manami"]): choice([44, 189, 232, 262]), "Sylphid": 45, 
    "Seer Lance": 46, "Patkun": 47, frozenset(["Oliver", "Olivier"]): 48, frozenset(["Catgirl", "Catboy"]): 49, "Sammy": 50, "Layne": 51, "Silvia": 52, 
    "Iris": 53, frozenset(["Kazekura", "Kurakaze", "Cor. Kurakaze", "Cor. Kazekura"]): choice([54, 198]), "Pirima-toil": 55, "Midori": 56, "Clara": 57, 
    frozenset(["Nakashima Yuki", "Yuki"]): 58, frozenset(["Romeo", "Roméo"]): 59, "Keito": 60, "Kyon": 61, frozenset(["Jae", "DJ Jae"]): choice([62, 242]), 
    "Aspasdinidies": 63, frozenset(["Spring", "Printemps"]): 67, frozenset(["Meloa & Lenoa", "Meloa", "Leona"]): 68, 
    frozenset(["Jin Nguyen", "Jin", "DJ Jin"]): choice([69, 233]), frozenset(["Shadow Meguna", "Meguna"]): 259, "Lander Blazer": 261, "" : 263,
    frozenset(["Yuni", "Shadow Yuni", "S. Yuni & Lemo"]): choice([73, 260]), "Rinrin": 74, "Vivi": 75, "Lammia Sparkles": 76, "Angelica": 77, "Wikki": 78, 
    "Poppy": 79,  frozenset(["Commander Fierin", "Fierin", "Cor. Fierin", "DJ Fierin"]): choice([80, 188, 231]), "Satsuna": 81, "Lucifer": 82, 
    frozenset(["Yukinachan", "Yukina"]): 83, "Yuna": 84, frozenset(["Radd", "Corrupted Radd", "DJ Radd"]): choice([85, 193, 225]), "1zt_Kal3m": 86, 
    frozenset(["Lilli", "Corrupted Lilli", "DJ Lilli"]): choice([87, 195, 227]), frozenset(["Ichi", "Corrupted Ichi", "DJ Ichi"]): choice([88, 197, 229]), 
    frozenset(["Carma", "Karma", "Corrupted Carma", "Corrupted Karma", "DJ Karma", "DJ Carma"]): choice([93, 201, 230]), 
    frozenset(["FlashyKlau", "Klau", "Corrupted Klau", "DJ Klau"]): choice([94, 204, 234]), "Luluu": 95, "Rose": 96, "Esfirasya": 97, "Elaine": 98, 
    "Matt": 103, "Kou": 104, "X": 107,"Djole": 108, "Rein": 109, "Cleonya": 110, "Caramel": 111, "Kaede": 112, "Mariposa": 113, 
    frozenset(["Picc & Pawket", "Picc", "Pawket"]): 114, "Minty": 115, frozenset(["Hoang Zhao", "Zhao"]): 116, "Michael": 117, 
    frozenset(["Ota & Ris", "Ota", "Ris"]): 118, frozenset(["Senpaibuns", "Corrupted Buns", "DJ Buns"]): choice([119, 191, 223]), 
    frozenset(["Male Buns", "Cor. Male Buns", "DJ Males Buns"]): choice([120, 192, 224]), "Buns": choice([119, 120, 191, 192, 223, 224]), "Roro": 121,
    frozenset(["Crydiaa", "Cry", "Corrupted Cry", "DJ Cry"]): choice([122, 194, 226]), frozenset(["Collin", "Cor. Male Cry"]): choice([123, 211]), 
    frozenset(["Daisy Baka", "Daisy", "Corrupted Daisy", "DJ Daisy"]): choice([124, 196, 228]), "Baka": choice([124]), "Nia": 125, "Alvas": 126, 
    "Nyahal taja": 127, "Meiko": 128, "Yumi": 129, frozenset(["Hatsya", "Dictator Hatsya", "DJ Hats"]): choice([130, 216, 238]), "Mumble": 131, 
    frozenset(["Momo", "Corrupted Momo"]): choice([132, 202]), frozenset(["Kat", "Corrupted Kat", "DJ Kat"]): choice([133, 206, 235]), "Mae": 134, 
    "Aiai": 135, "Tia": 139, "POP STAR": 140, "Eve": 145, "Goddess": 144, "Mily": 145, "Moka": 146, "000": 147, 
    frozenset(["Bex", "Corrupted Bex", "DJ Bex"]): choice([148, 184, 221]), "Vivvle": 149, "Mark": 150, "Apple Pierate": 151, "Wei": 152, "Yang": 153, 
    "Renegade": 154, "TabTab": 155, "Meromero": 156, "KuroKuro": 157, "Claudia": 158, "Robin": 159, "Penelope": 160, "Lonely": 161, "Zyphon Haint": 162, 
    "Alky": 163, "Aria": 164, "Carla": 165, frozenset(["Hatsumi", "DJ Hats"]): choice([166, 238]), "Nemu": 167, "Kiyomi": 168, 
    frozenset(["Ngoc", "Corrupted Ngoc", "DJ Ngoc"]): choice([169, 205, 236]), frozenset(["Mort", "True Mort", "DJ Mort"]): choice([170, 207, 240]), 
    "Shizu": 171, "Roger": 172, "Cherica": 175, "Max": 176, "Melody": 179, "Lilith": 180, "Usalina": 181, "Chaotic OwO": 186, 
    frozenset(["Vileblood Ryan", "Ryan", "DJ Ryan", "Shadow Ryan", "Shadow Ryan & Manami"]): choice([190, 241, 262]), "Kye": 212,
    frozenset(["Bella", "Corrupted Bella"]): 215, "DJ": choice(list(range(216, 242)) + [246, 247, 251]), "DJ Atom": 216, "Alvee": 247, "DJ Asif": 248, 
    "DJ LEAK!!!": 251, "Shadow": choice(range(253, 264)), frozenset(["Shadow Neon", "Neon"]): 253, frozenset(["Shadow Merupo", "Merupo"]): 254, 
    frozenset(["Shadow Lith", "Lith"]): 255, frozenset(["Shadow Phatom", "Phatom"]): 256, frozenset(["Shadow Vinyl", "Vinyl"]): 257, 
}

COLORS_GL_GC = {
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

COLORS_GL_GC_OUTLINE = {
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

COLORS_GL_GC_SKIN = {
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

COLORS_GL_GC_SKIN_OUTLINE = {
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

COLORS_GL_SKIN = {
    1: "FDF9EC", 2: "FDEEE0", 3: "FDE3D2", 4: "FDDAC4", 5: "FDCFB9",
    6: "FACAAB", 7: "E5DAC5", 8: "D9CDB6", 9: "D3A183", 10: "FDB97A",
    11: "FDEFC0", 12: "E3CE9B", 13: "C0A895", 14: "A68978", 15: "8A7063",
    16: "6A5548", 17: "573F31", 18: "402C22", 19: "261C17", 20: "1B1410",
    21: "CEF1FD", 22: "9FC1FD", 23: "B6FDC1", 24: "56B965", 25: "FDC7D3",
    26: "DC6868", 27: "FD8C47", 28: "F4FDA8", 29: "D9CC6F", 30: "B4BFE0",
    31: "8893D5", 32: "485F9F", 33: "7FE5C6", 34: "23713E", 35: "FD76E5",
    36: "A43A3A", 37: "C74F21", 38: "FDDA39", 39: "A67E30", 40: "7E859D",
    41: "2435E3", 42: "2B89F1", 43: "30FDF7", 44: "AFFD49", 45: "D0B2FD",
    46: "FD2B2B", 47: "FDFDFD", 48: "C2C9D0", 49: "2E2E32",50: "0F0F0F"
}

COLORS_GL_SKIN_OUTLINE = {
    1: "7A7267", 2: "7C655A", 3: "58463B", 4: "49382E", 5: "5A4039",
    6: "6C5243", 7: "6F6458", 8: "49423A", 9: "50392D", 10: "50321F",
    11: "71674F", 12: "4C4533", 13: "534840", 14: "3E312C", 15: "2D231D",
    16: "1D1713", 17: "140E0A", 18: "000000", 19: "000000", 20: "000000",
    21: "3A4D55", 22: "374961", 23: "3C6143", 24: "163B1A", 25: "63434C",
    26: "5E2626", 27: "683218", 28: "717040", 29: "73582E", 30: "47546C",
    31: "424768", 32: "1B274C", 33: "2E6C63", 34: "0B2614", 35: "57284F",
    36: "4E1B1B", 37: "6F190F", 38: "635110", 39: "473514", 40: "3A3E49",
    41: "101768", 42: "103863", 43: "0A5658", 44: "395316", 45: "635478",
    46: "5C0F0F", 47: "9F9F9F", 48: "5A5D61", 49: "000000", 50: "000000"
}

COLORS_GL = {
    1: "EFFFD0", 2: "D2FFCB", 3: "D0FFFD", 4: "D4E4FF", 5: "E6D9FF",
    6: "FCD0FF", 7: "FDCEE0", 8: "FDD0D0", 9: "FDE3C9", 10: "FDF5D0",
    11: "E2FF95", 12: "93FD97", 13: "98FDF4", 14: "96CCFD", 15: "A8A1FD",
    16: "EAA6FD", 17: "FDA4D9", 18: "FDA6A6", 19: "FDD0A4", 20: "FDF7A1",
    21: "B2E034", 22: "32E039", 23: "32ECDC", 24: "2FA8EC", 25: "8B40EA",
    26: "F85AE1", 27: "F85D8F", 28: "F85858", 29: "F8A04A", 30: "F8ED5A",
    31: "666F1E", 32: "066F0F", 33: "058185", 34: "2942A9", 35: "602C9D",
    36: "9A2C95", 37: "9E2757", 38: "8F1F1F", 39: "B66322", 40: "BB9B34",
    41: "384202", 42: "003B18", 43: "004253", 44: "062B77", 45: "3F1070",
    46: "700766", 47: "6A133E", 48: "6A0E0E", 49: "762C07", 50: "634409",
    51: "9CB260", 52: "5C9F70", 53: "4F9396", 54: "547AA4", 55: "755197",
    56: "A85D97", 57: "9E5372", 58: "9E4C4C", 59: "9E6C4C", 60: "9E8F4C",
    61: "757A45", 62: "416E4D", 63: "426769", 64: "495976", 65: "675076",
    66: "966082", 67: "865366", 68: "79474B", 69: "6D473C", 70: "7F7243",
    71: "41472D", 72: "39533F", 73: "354A4A", 74: "343C4E", 75: "40364F",
    76: "4B3443", 77: "4A3039", 78: "492D2E", 79: "4B342C", 80: "4C462D",
    81: "F7D0B1", 82: "BD987F", 83: "876650", 84: "49372C", 85: "37291E",
    86: "FFFFFF", 87: "C4C4C4", 88: "888888", 89: "424242", 90: "262626",
    91: "FDF3AD", 92: "FDDD8C", 93: "FDDC71", 94: "74F5C6", 95: "3FBD88",
    96: "0D785D", 97: "CAD7A7", 98: "A7D7AB", 99: "A9D7D5", 100: "A9C1D7",
    101: "AAA7D7", 102: "CDABD7", 103: "D7AFC7", 104: "D7A3A3",
    105: "D7B7A3", 106: "D7D3A3", 107: "A1938B", 108: "B1F5EF",
    109: "6B70A2", 110: "4B95D7", 111: "5377DE", 112: "714EC4",
    113: "8F46BC", 114: "BC4887", 115: "BC2742", 116: "EDE1E1",
    117: "F3D9C4", 118: "D7A485", 119: "ADBCD7", 120: "010101", 
    121: "020202"
}

COLORS_GL_OUTLINE = {
    1: "6B7742", 2: "4C7043", 3: "447274", 4: "495770", 5: "4E4D72",
    6: "695377", 7: "6C5065", 8: "784646", 9: "6A4C38", 10: "76573B",
    11: "414A20", 12: "23491F", 13: "1B4347", 14: "96CCFD", 15: "2D2050",
    16: "4C2050", 17: "401829", 18: "4E1818", 19: "4C2812", 20: "42300F",
    21: "29340B", 22: "0B370D", 23: "0B3935", 24: "071E2B", 25: "180A29",
    26: "290E25", 27: "3E1828", 28: "391212", 29: "472D14", 30: "322609",
    31: "131804", 32: "051B06", 33: "041816", 34: "020D14", 35: "0F061B",
    36: "0F040D", 37: "1F0B14", 38: "230A0A", 39: "1B1007", 40: "161003",
    41: "000000", 42: "000000", 43: "000000", 44: "000000", 45: "000000",
    46: "000000", 47: "000000", 48: "000000", 49: "000000", 50: "000000",
    51: "464C28", 52: "2A3E25", 53: "294547", 54: "293240", 55: "2D2D49",
    56: "402D49", 57: "39222E", 58: "492B2B", 59: "3B2E26", 60: "3E2F21",
    61: "232614", 62: "162214", 63: "152426", 64: "1A2029", 65: "191929",
    66: "281C2D", 67: "1D1117", 68: "1F1212", 69: "1B1411", 70: "1F1710",
    71: "101109", 72: "060A06", 73: "080F11", 74: "0B0D11", 75: "0D0D16",
    76: "160F18", 77: "0A0608", 78: "110A0A", 79: "140E0C", 80: "110D08",
    81: "584437", 82: "392820", 83: "1B120E", 84: "080504", 85: "000000",
    86: "4F4F4F", 87: "373737", 88: "2B2B2B", 89: "010101", 90: "000000",
    91: "A48549", 92: "966D2F", 93: "784823", 94: "297A66", 95: "0B4038",
    96: "031813", 97: "6B714E", 98: "50714D", 99: "4F6C71", 100: "485D71",
    101: "4C4771", 102: "6C4971", 103: "714C60", 104: "713E3E", 105: "715141",
    106: "71613B", 107: "53443E", 108: "689FB2", 109: "1B1D30", 110: "1E3B63",
    111: "14204E", 112: "241D5A", 113: "3C1C55", 114: "471831", 115: "4E0F1A",
    116: "45403F", 117: "55463E", 118: "4A3627", 119: "484E5A", 120: "000000",
    121: "020202"
}

COLORS_GL_GN = {
    1: "FCFFCD", 2: "CBFFD0", 3: "C2FDFF", 4: "E0E1FF", 5: "EBE0FF",
    6: "F5D9FF", 7: "FBC6E0", 8: "F9D7D5", 9: "FFDEC4", 10: "FFF5D4",
    11: "D7FF96", 12: "9DFF95", 13: "8EFBFF", 14: "8ACEFF", 15: "A487FF",
    16: "DEAAF4", 17: "FDADCA", 18: "FC98A3", 19: "F7D4AA", 20: "FFF3A1",
    21: "B5FF3C", 22: "51FF38", 23: "29D6CC", 24: "3FC4FF", 25: "8C3FFF",
    26: "FF48DF", 27: "FF3C87", 28: "FF3F3F", 29: "F3A050", 30: "FFEB58",
    31: "6B6B00", 32: "007904", 33: "007591", 34: "01449F", 35: "6B388A",
    36: "844580", 37: "9F396B", 38: "803723", 39: "AA6D23", 40: "C29831",
    41: "3A3A00", 42: "004322", 43: "003F4F", 44: "003274", 45: "3A027E",
    46: "770463", 47: "720226", 48: "7B0000", 49: "832B01", 50: "513121", 
    51: "A4AA6E", 52: "71AA6D", 53: "597F93", 54: "597F93", 55: "68568C", 
    56: "AA6BA9", 57: "8C5467", 58: "A6434C", 59: "9F7554", 60: "9A8E54",
    61: "7B8052", 62: "3B5D51", 63: "3B595B", 64: "525270", 65: "525270",
    66: "8C5888", 67: "8C5467", 68: "8C4A4A", 69: "6B4637", 70: "74674B",
    71: "433E26", 72: "3B5838", 73: "2F3848", 74: "2F3848", 75: "2F3848",
    76: "432A41", 77: "432A41", 78: "413626", 79: "413626", 80: "513D34",
    81: "F5D3AE", 82: "BB9178", 83: "8A624F", 84: "413626", 85: "382B23",
    86: "FFFFFF", 87: "D4C6BC", 88: "7B7B7B", 89: "514943", 90: "332621",
    91: "FDF3AD", 92: "FDDD8C", 93: "FDDC71", 94: "74F5C6", 95: "3EBD8F",
    96: "0E784C", 97: "D4DEB2", 98: "B1DEB5", 99: "ADDED9", 100: "ADBCD7",
    101: "B2AEDB", 102: "D0B4DB", 103: "DBB2C6", 104: "DBB0B0", 105: "DBBCAC",
    106: "DBD5AA", 107: "A1938B", 108: "B1F5EF", 109: "6C71A4", 110: "4C97D9",
    111: "5478E0", 112: "714EC4", 113: "8F46BC", 114: "BC4887", 115: "BE2843",
    116: "EDE1E1", 117: "F3D9C4", 118: "D7A485", 119: "ADBCD7", 120: "020202"
}

COLORS_GL_GN_OUTLINE = {
    1: "707453", 2: "558052", 3: "52806F", 4: "525270", 5: "525270",
    6: "68568C", 7: "643F61", 8: "694F43", 9: "6B4637", 10: "6D653B",
    11: "433E26", 12: "224D26", 13: "19484D", 14: "8ACEFF", 15: "24214D",
    16: "41224D", 17: "3A232B", 18: "4D2020", 19: "46291B", 20: "46291B",
    21: "1E2C00", 22: "002A15", 23: "00413F", 24: "00232C", 25: "14002C",
    26: "270021", 27: "3A232B", 28: "3A1F17", 29: "46291B", 30: "3A1F17",
    31: "1B1410", 32: "052700", 33: "002322", 34: "020202", 35: "020025",
    36: "020202", 37: "1B1410", 38: "2A000D", 39: "1B1410", 40: "1B1410",
    41: "020202", 42: "020202", 43: "020202", 44: "020202", 45: "020202", 
    46: "020202", 47: "020202", 48: "020202", 49: "020202", 50: "020202",
    51: "433E26", 52: "223320", 53: "2F3848", 54: "252C3C", 55: "303146",
    56: "432A41", 57: "3A232B", 58: "402C22", 59: "382B23", 60: "402C22", 
    61: "261C17", 62: "191919", 63: "191919", 64: "232535", 65: "191919",
    66: "232535", 67: "1B1410", 68: "1B1410", 69: "1B1410", 70: "1B1410",
    71: "1B1410", 72: "020202", 73: "1B1410", 74: "1B1410", 75: "1B1410",
    76: "191919", 77: "020202", 78: "1B1410", 79: "1B1410", 80: "1B1410",
    81: "54473C", 82: "382B23", 83: "1B1410", 84: "020202", 85: "020202",
    86: "514943", 87: "333333", 88: "352E2B", 89: "020202", 90: "020202",
    91: "9A8E54", 92: "AA6D23", 93: "803723", 94: "0E784C", 95: "00413F",
    96: "002A15", 97: "707453", 98: "558052", 99: "52806F", 100: "525270",
    101: "525270", 102: "643F61", 103: "643F61", 104: "6B4637", 105: "694F43",
    106: "6D653B", 107: "54473C", 108: "6D97AA", 109: "232535", 110: "1B384D",
    111: "24214D", 112: "24214D", 113: "41224D", 114: "4D223C", 115: "4D0119",
    116: "514943", 117: "54473C", 118: "413626", 119: "474F5B", 120: "020202"
}

COLORS_GL_GN_SKIN_OUTLINE = {
    1: "796D68", 2: "7D6058", 3: "54473C", 4: "513D34", 5: "5F4536",
    6: "694F43", 7: "74674B", 8: "513D34", 9: "513D34", 10: "513121",
    11: "74674B", 12: "513D34", 13: "514943", 14: "413626", 15: "33251D",
    16: "1B1410", 17: "1B1410", 18: "020202", 19: "020202", 20: "020202",
    21: "394E5D", 22: "394E5D", 23: "3B5838", 24: "223320", 25: "643C4A",
    26: "562D25", 27: "562D25", 28: "6D653B", 29: "6D653B", 30: "414D69",
    31: "414D69", 32: "24214D", 33: "3B595B", 34: "002A15", 35: "4D223C",
    36: "4D2020", 37: "832B01", 38: "6B6B00", 39: "46291B", 40: "2F3848",
    41: "08016D", 42: "003274", 43: "006461", 44: "3A5403", 45: "525270",
    46: "541B00", 47: "989898", 48: "585858", 49: "020202", 50: "020202"
}

COLORS_GL_GN_SKIN = {
    1: "FDF9EC", 2: "FFF0E7", 3: "FFE2D4", 4: "FFD9C2", 5: "F7CCB7",
    6: "FACAAB", 7: "E5DAC5", 8: "D9CDB6", 9: "D3A183", 10: "FFBB7B",
    11: "FDEFC0", 12: "E3CE9B", 13: "C0A895", 14: "A68978", 15: "8A7063",
    16: "6A5548", 17: "573F31", 18: "402C22", 19: "261C17", 20: "1B1410",
    21: "DEECFF", 22: "A2D2FF", 23: "B1FFDA", 24: "71AA6D", 25: "FCC6DB",
    26: "DB966E", 27: "FF9441", 28: "FDF3AD", 29: "EEC07A", 30: "ADBCD7",
    31: "8993CB", 32: "57598C", 33: "74F5C6", 34: "0E784C", 35: "FF93EC",
    36: "A6434C", 37: "B1522F", 38: "FFEB58", 39: "AA6D23", 40: "7F7EA6",
    41: "4638FF", 42: "3A82FF", 43: "3CFFF9", 44: "B5FF3C", 45: "D4BDFF",
    46: "FF3F3F", 47: "FFFFFF", 48: "B4BFCD", 49: "333333", 50: "1B1410"
}

### -------------------------------------------------------------- ###
###                     Fonctions nécessaires                      ###
### -------------------------------------------------------------- ###

def erreur_fct(lg: str, fct: Callable, e: str) -> str:
    """
    Renvoie de manière formatée l'erreur d'exception.
    Args:
        lg: langue du site web.
        fct: fonction dans laquelle erreur_fct est executée.
        e: erreur soulevée.
    """
    return f"{RA[lg]["error_fct"]} #{fct.__name__}: {e}"

def hex_to_rgb(hex_code: str, lg: str) -> tuple[int, int, int]:
    """
    Passe du code héxadécimal d'une couleur à son code RGB.
    Args:
        hex_code: code hexadécimal de la couleur.
        lg: langue du siteweb.
    Returns:
        tuple: code RGB de la couleur.
    """
    r, v, b = tuple(int(hex_code[i:i+2], 16) for i in (0, 2, 4))

    try:
        return r, v, b
    except Exception as e:
        raise Exception(erreur_fct(lg, hex_to_rgb, e))

def rgb_to_hex(r: str, v: str, b: str, lg: str) -> str:
    """
    Passe du code RGB d'une couleur à son code héxadécimal.
    Args:
        r: partie rouge du code RGB de la couleur
        v: partie verte du code RGB de la couleur 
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
        raise Exception(erreur_fct(lg, rgb_to_hex, e))

def fix_x_y_prop(x: str, y: str, lg: str, cote: str) -> tuple[str, str]:
    """
    Adapter les coordoonées x et y GC à celles GL2 pour l'accessoire.
    Args:
        x: coordonnée x de l'accessoire GC.
        y: coordonnée y de l'accessoire GC.
        lg: langue du siteweb.
        cote: "l" pour le coté gauche, "r" pour le coté droit.
    Returns: 
        tuple: coordonnées de l'accessoire GL2.
    """

    angle = {"l": 127, "r": 258}.get(cote)

    x_gc, y_gc = int(x), int(y)

    theta_rad = math.radians(angle)

    cos_theta = math.cos(theta_rad)
    sin_theta = math.sin(theta_rad)

    x_gl2 = round(x_gc * cos_theta + y_gc * sin_theta)
    y_gl2 = round(-x_gc * sin_theta + y_gc * cos_theta)

    try:
        return str(x_gl2), str(y_gl2)
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_x_y_prop, e))
 
