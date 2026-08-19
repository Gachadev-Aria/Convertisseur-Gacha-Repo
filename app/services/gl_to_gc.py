### ----------------------------------------------------------------------- ###
            ### Importations de modules internes et externes ###
### ----------------------------------------------------------------------- ###
    # Importations de modules internes
from app.services.gl_gc.fct_gl_gc_profil import fix_profil

from app.services.gl_gc.fct_gl_gc_body import fix_icon, fix_pose, fix_xs_head_size_height
from app.services.gl_gc.fct_gl_gc_body import fix_skin

from app.services.gl_gc.fct_gl_gc_head import fix_front_hair, fix_back_hair, fix_eyes
from app.services.gl_gc.fct_gl_gc_head import fix_rear_hair, fix_ahoge, fix_ponytail
from app.services.gl_gc.fct_gl_gc_head import fix_eyebrows, fix_pupils, fix_mouth, fix_chin
from app.services.gl_gc.fct_gl_gc_head import fix_nose, fix_blush, fix_face_shadow
from app.services.gl_gc.fct_gl_gc_head import fix_preset, fix_highlight, fix_acc_color

from app.services.gl_gc.fct_gl_gc_clothes import fix_glasses, fix_face_acc, fix_hat
from app.services.gl_gc.fct_gl_gc_clothes import fix_acc, fix_shirt, fix_jacket
from app.services.gl_gc.fct_gl_gc_clothes import fix_sleeves, fix_pants, fix_socks
from app.services.gl_gc.fct_gl_gc_clothes import fix_shoes, fix_belt_skirt, fix_gloves
from app.services.gl_gc.fct_gl_gc_clothes import fix_wrists, fix_cape, fix_scarf, fix_wings
from app.services.gl_gc.fct_gl_gc_clothes import fix_tail, fix_shoulders, fix_knees
from app.services.gl_gc.fct_gl_gc_clothes import fix_logoshirt

from app.services.gl_gc.fct_gl_gc_others import fix_hide, fix_props, fix_shield, fix_tint
from app.services.gl_gc.fct_gl_gc_others import fix_effect, fix_pet, fix_animations, fix_chat

from app.services.gl_gc.fct_fix import fix_bg_fg, create_message

from app.services.docjson import la, donnee_gl, gl_gc


### ----------------------------------------------------------------------- ###
                        ### Fonctions de convertion ###
### ----------------------------------------------------------------------- ###

def gl_to_gc(code_gl: str, formulaire: dict, lg: str) -> tuple:
    """
    Fonction qui permet de convertir un code GL à GC.
    Args:
        code_gl: code GL du personnage.
        formulaire: réponses au formulaire du siteweb.
        lg: langue du siteweb.
    Returns:
        tuple: code GC du personnage, rapport de conversion.
    """
        # Création du dictionnaire entre le code du perso et sa signification #
    gl = code_gl.strip().rstrip(";").split(";")
    data_gl = {}
    for p in gl:
        cle, valeur = p.split(" = ")
        if cle == 'pname':
            data_gl[cle] = str(valeur[1:-1])
        else:
            data_gl[cle] = int(valeur)

    if len(data_gl) < 97:
        raise Exception(f"{la.get(lg).get("code_manquant")}")

    try: # Profil #
        (name, birthday, age, profil, creator, fav_color, fav_food, location, personnality, 
            job, fav_character, fav_club, fav_title) = fix_profil(data_gl, formulaire, donnee_gl, gl_gc, lg)
    except Exception as e:
        raise Exception(f"{la.get(lg).get("profil")} {e}")
    
    try: # Body #
        icon = fix_icon(data_gl, lg)
        height, xs_height, head_size, xs_head = fix_xs_head_size_height(data_gl, lg, formulaire)
        pose, rotat_head, flip, rotat_pose, shadow, main_shadow, l_hand, r_hand = fix_pose(data_gl, formulaire, lg)
        main_skin, outline_skin = fix_skin(data_gl, lg)
    except Exception as e:
        raise Exception(f"{la.get(lg).get("body")} {e}")
    
    try: # Head #
        (front_hair, x_front_hair, y_front_hair, rotat_front_hair, xs_front_hair, ys_front_hair,
            main_front_hair, sub_front_hair, outline_front_hair) = fix_front_hair(formulaire, data_gl, lg)
        (back_hair, x_back_hair, y_back_hair, rotat_back_hair, xs_back_hair, ys_back_hair,
            main_back_hair, sub_back_hair, outline_back_hair) = fix_back_hair(formulaire, data_gl, lg)
        rear_hair, main_rear_hair, sub_rear_hair, outline_rear_hair = fix_rear_hair(formulaire, data_gl, lg)
        ahoge, main_ahoge, sub_ahoge, outline_ahoge = (fix_rear_hair(formulaire, data_gl, lg))
        (ponytail, x_ponytail, y_ponytail, rotat_ponytail, xs_ponytail, ys_ponytail, main_ponytail, 
            sub_ponytail, outline_ponytail) = fix_ponytail(formulaire, data_gl, lg)
        (ahoge, x_ahoge, y_ahoge, rotat_ahoge, xs_ahoge, ys_ahoge, main_ahoge, sub_ahoge, outline_ahoge) = (
            fix_ahoge(formulaire, data_gl, lg))
        (eyes, x_eyes, y_eyes, rotat_eyes, xs_eyes, ys_eyes, main_eyes, sub_eyes, outline_eyes, r_eye, 
            x_r_eye, y_r_eye, rotat_r_eye, xs_r_eye, ys_r_eye, main_r_eye, sub_r_eye, outline_r_eye) = (
            fix_eyes(data_gl, lg))
        (eyebrows, x_eyebrows, y_eyebrows, rotat_eyebrows, xs_eyebrows, ys_eyebrows, main_eyebrows, 
            outline_eyebrows, r_eyebrow, x_r_eyebrow, y_r_eyebrow, rotat_r_eyebrow, xs_r_eyebrow, 
            ys_r_eyebrow, main_r_eyebrow, outline_r_eyebrow) = fix_eyebrows(data_gl, lg)
        (pupils, x_pupils, y_pupils, rotat_pupils, xs_pupils, ys_pupils, main_pupils, outline_pupils, 
            r_pupil, x_r_pupil, y_r_pupil, rotat_r_pupil, xs_r_pupil, ys_r_pupil, main_r_pupil, 
            outline_r_pupil, eyes_view, eyes_highlight) = fix_pupils(formulaire, data_gl, lg)
        (mouth, x_mouth, y_mouth, rotat_mouth, xs_mouth, ys_mouth, main_mouth, sub_mouth, outline_mouth) = (
            fix_mouth(data_gl, lg))
        chin = fix_chin(formulaire, lg)
        nose, x_nose, y_nose, rotat_nose, xs_nose, ys_nose, main_nose, outline_nose = fix_nose(data_gl, lg)
        blush, blush_position, main_blush = fix_blush(data_gl, lg)
        face_shadow = fix_face_shadow(data_gl, lg)
        preset = fix_preset(formulaire, lg)
        highlight, high_color = fix_highlight(data_gl, lg)
        acc_color = fix_acc_color(data_gl, lg)
    except Exception as e:
        raise Exception(f"{la.get(lg).get("head")} {e}")
    
    try: # Clothes #
        (glasses, x_glasses, y_glasses, rotat_glasses, xs_glasses, ys_glasses, main_glasses, sub_glasses, 
            outline_glasses) = fix_glasses(data_gl, lg)
        (face_acc_top, x_face_acc_top, y_face_acc_top, rotat_face_acc_top, xs_face_acc_top, ys_face_acc_top, 
            main_face_acc_top, sub_face_acc_top, outline_face_acc_top) = fix_face_acc("top", data_gl, lg)
        (face_acc_middle, x_face_acc_middle, y_face_acc_middle, rotat_face_acc_middle, xs_face_acc_middle, 
            ys_face_acc_middle, main_face_acc_middle, sub_face_acc_middle, outline_face_acc_middle) = (
            fix_face_acc("middle", data_gl, lg))
        (face_acc_bottom, x_face_acc_bottom, y_face_acc_bottom, rotat_face_acc_bottom, xs_face_acc_bottom, 
            ys_face_acc_bottom, main_face_acc_bottom, sub_face_acc_bottom, outline_face_acc_bottom) = (
            fix_face_acc("bottom", data_gl, lg))
        hat, x_hat, y_hat, rotat_hat, xs_hat, ys_hat, main_hat, sub_hat, outline_hat = fix_hat(data_gl, lg)
        (acc_top, x_acc_top, y_acc_top, rotat_acc_top, xs_acc_top, ys_acc_top, main_acc_top, sub_acc_top, 
            outline_acc_top) = fix_acc("top", data_gl, lg)
        (acc_middle1, x_acc_middle1, y_acc_middle1, rotat_acc_middle1, xs_acc_middle1, ys_acc_middle1, 
            main_acc_middle1, sub_acc_middle1, outline_acc_middle1) = fix_acc("middle1", data_gl, lg)
        (acc_middle2, x_acc_middle2, y_acc_middle2, rotat_acc_middle2, xs_acc_middle2, ys_acc_middle2, 
            main_acc_middle2, sub_acc_middle2, outline_acc_middle2) = fix_acc("middle2", data_gl, lg)
        (acc_bottom, x_acc_bottom, y_acc_bottom, rotat_acc_bottom, xs_acc_bottom, ys_acc_bottom, 
            main_acc_bottom, sub_acc_bottom, outline_acc_bottom) = fix_acc("bottom", data_gl, lg)
        shirt, main_shirt, sub_shirt, outline_shirt = fix_shirt(data_gl, lg)
        jacket, main_jacket, sub_jacket, outline_jacket = fix_jacket(data_gl, lg)
        (sleeves, main_sleeves, sub_sleeves, outline_sleeves, r_sleeve, main_r_sleeve, sub_r_sleeve, 
            outline_r_sleeve) = fix_sleeves(data_gl, lg)
        pants, main_pants, sub_pants, outline_pants, r_pants, main_r_pants, sub_r_pants, outline_r_pants = (
            fix_pants(data_gl, lg))
        socks, main_socks, sub_socks, outline_socks, r_sock, main_r_sock, sub_r_sock, outline_r_sock = (
            fix_socks(data_gl, lg))
        shoes, main_shoes, sub_shoes, outline_shoes, r_shoe, main_r_shoe, sub_r_shoe, outline_r_shoe = (
            fix_shoes(data_gl, lg))
        belt_skirt1, main_belt_skirt1, sub_belt_skirt1, outline_belt_skirt1 = fix_belt_skirt("top", data_gl, lg)
        belt_skirt2, main_belt_skirt2, sub_belt_skirt2, outline_belt_skirt2 = fix_belt_skirt("bottom", data_gl, lg)
        gloves, main_gloves, sub_gloves, outline_gloves, r_glove, main_r_glove, sub_r_glove, outline_r_glove = (
            fix_gloves(data_gl, lg))
        wrists, main_wrists, sub_wrists, outline_wrists, r_wrist, main_r_wrist, sub_r_wrist, outline_r_wrist = (
            fix_wrists(data_gl, lg))
        cape, x_cape, y_cape, rotat_cape, xs_cape, ys_cape, main_cape, sub_cape, outline_cape = fix_cape(data_gl, lg)
        scarf1, main_scarf1, sub_scarf1, outline_scarf1 = fix_scarf("top", data_gl, lg)
        scarf2, main_scarf2, sub_scarf2, outline_scarf2 = fix_scarf("bottom", data_gl, lg)
        (wings, main_wings, sub_wings, outline_wings, r_wing, main_r_wing, sub_r_wing, outline_r_wing, x_wings, 
            y_wings, rotat_wings, xs_wings, ys_wings) = fix_wings(data_gl, lg)
        tail, x_tail, y_tail, rotat_tail, xs_tail, ys_tail, main_tail, sub_tail, outline_tail = fix_tail(data_gl, lg)
        (shoulders, main_shoulders, sub_shoulders, outline_shoulders, r_shoulder, main_r_shoulder, sub_r_shoulder, 
            outline_r_shoulder) = fix_shoulders(data_gl, lg)
        knees, main_knees, sub_knees, outline_knees, r_knee, main_r_knee, sub_r_knee, outline_r_knee = fix_knees(data_gl, lg)
        logoshirt, pose_logoshirt, main_shirt_logo = fix_logoshirt(data_gl, lg)
    except Exception as e:
        raise Exception(f"{la.get(lg).get("clothe")} {e}")
    
    try: # Others #
        display, face_layer_order = fix_hide(lg)
        (l_prop, x_l_prop, y_l_prop, size_l_prop, rotat_l_prop, main_l_prop, 
            sub_l_prop, outline_l_prop) = fix_props("left", data_gl, lg)
        (r_prop, x_r_prop, y_r_prop, size_r_prop, rotat_r_prop, main_r_prop, 
            sub_r_prop, outline_r_prop) = fix_props("right", data_gl, lg)
        (shield, x_shield, y_shield, size_shield, rotat_shield, main_shield, 
            sub_shield, outline_shield) = fix_shield(data_gl, lg)
        tint, main_tint = fix_tint(lg)
        (front_effect, x_front_effect, y_front_effect, rotat_front_effect, 
            xs_front_effect, ys_front_effect, tint_front_effect, main_front_effect) = fix_effect(lg)
        (behind_effect, x_behind_effect, y_behind_effect, rotat_behind_effect, 
            xs_behind_effect, ys_behind_effect, tint_behind_effect, main_behind_effect) = fix_effect(lg)
        pet_choice, x_pet, y_pet, rotat_pet, xs_pet, ys_pet, pet_position, pet_shadow = fix_pet(lg)
        ani_blink, ani_wings, ani_front_hair, ani_back_hair, ani_cape, ani_tail = fix_animations(lg)
        (name_font, chat_font, bubble_type, emote, chat_style, name_font_color, chat_font_color, main_bubble, 
            outline_bubble) = fix_chat(lg)
    except Exception as e:
        raise Exception(f"{la.get(lg).get("others")} {e}")
    
    try: # Background et foreground #
        (bg, x_bg, y_bg, xs_bg, ys_bg, tint_bg, bg_tint_color, main_bg, sub_bg, fg, 
            tint_fg, fg_tint_color) = fix_bg_fg(lg)
    except Exception as e:
        raise Exception(f"{la.get(lg).get("bg_fg")} {e}")
    

    nombre = "1"
    liste_elements = [name, birthday, age, profil, creator, fav_color,
    fav_food, location, personnality, job, fav_character, fav_club,
    fav_title, icon, xs_height, height, pose, rotat_pose, flip,
    shadow, face_layer_order, nombre, front_hair, rear_hair, back_hair,
    ponytail, ahoge, eyes, r_eye, eyebrows, r_eyebrow, pupils,
    r_pupil, mouth, glasses, face_acc_top, face_acc_middle,
    face_acc_bottom, hat, acc_top, acc_middle1, acc_middle2,
    acc_bottom, shirt, jacket, sleeves, r_sleeve, pants, r_pants,
    socks, r_sock, shoes, r_shoe, belt_skirt1, belt_skirt2,
    gloves, r_glove, wrists, r_wrist, cape, scarf1, scarf2,
    wings, r_wing, tail, shoulders, r_shoulder, l_prop, r_prop,
    nombre, nombre, shield, eyes_view, eyes_highlight, chin, nose, blush,
    head_size, xs_head, rotat_head, blush_position, nombre, l_hand,
    r_hand, size_l_prop, rotat_l_prop, size_r_prop, rotat_r_prop,
    size_shield, rotat_shield, knees, r_knee, logoshirt,
    pose_logoshirt, face_shadow, tint, display, front_effect,
    xs_front_effect, ys_front_effect, tint_front_effect, nombre,
    pet_choice, ani_blink, ani_wings, ani_cape, ani_tail, x_eyes,
    y_eyes, xs_eyes, ys_eyes, rotat_eyes, x_r_eye, y_r_eye,
    xs_r_eye, ys_r_eye, rotat_r_eye, x_pupils, y_pupils, xs_pupils,
    ys_pupils, rotat_pupils, x_r_pupil, y_r_pupil, xs_r_pupil,
    ys_r_pupil, rotat_r_pupil, x_eyebrows, y_eyebrows, xs_eyebrows,
    ys_eyebrows, rotat_eyebrows, x_r_eyebrow, y_r_eyebrow,
    xs_r_eyebrow, ys_r_eyebrow, rotat_r_eyebrow, x_mouth, y_mouth,
    xs_mouth, ys_mouth, rotat_mouth, x_nose, y_nose, xs_nose,
    ys_nose, rotat_nose, x_hat, y_hat, xs_hat, ys_hat, rotat_hat,
    x_glasses, y_glasses, xs_glasses, ys_glasses, rotat_glasses,
    x_acc_top, y_acc_top, xs_acc_top, ys_acc_top, rotat_acc_top,
    x_acc_middle1, y_acc_middle1, xs_acc_middle1, ys_acc_middle1,
    rotat_acc_middle1, x_acc_middle2, y_acc_middle2, xs_acc_middle2,
    ys_acc_middle2, rotat_acc_middle2, x_acc_bottom, y_acc_bottom,
    xs_acc_bottom, ys_acc_bottom, rotat_acc_bottom, x_face_acc_top,
    y_face_acc_top, xs_face_acc_top, ys_face_acc_top,
    rotat_face_acc_top, x_face_acc_middle, y_face_acc_middle,
    xs_face_acc_middle, ys_face_acc_middle, rotat_face_acc_middle,
    x_face_acc_bottom, y_face_acc_bottom, xs_face_acc_bottom,
    ys_face_acc_bottom, rotat_face_acc_bottom, xs_cape, ys_cape,
    rotat_cape, xs_tail, ys_tail, rotat_tail, x_wings, y_wings,
    xs_wings, ys_wings, rotat_wings, preset, highlight,
    x_front_hair, y_front_hair, xs_front_hair, ys_front_hair, x_ahoge,
    y_ahoge, xs_ahoge, ys_ahoge, rotat_front_hair, rotat_back_hair,
    rotat_ahoge, pet_shadow, pet_position, x_pet, y_pet, xs_pet,
    ys_pet, rotat_pet, display, display, display, display, display, 
    display, display, display, display, display, display, display, 
    name_font, chat_font, bubble_type, emote, chat_style, bg, x_bg, 
    y_bg, xs_bg, ys_bg, tint_bg, fg, tint_fg, x_back_hair, y_back_hair, 
    xs_back_hair, ys_back_hair, x_ponytail, y_ponytail, xs_ponytail, 
    ys_ponytail, rotat_ponytail, x_cape, y_cape, x_tail, y_tail, 
    x_front_effect, y_front_effect, behind_effect, x_behind_effect, 
    y_behind_effect, xs_behind_effect, ys_behind_effect, tint_behind_effect, 
    rotat_front_effect, rotat_behind_effect, x_l_prop, y_l_prop, x_r_prop, 
    y_r_prop, x_shield, y_shield, ani_front_hair, ani_back_hair, main_skin,
    outline_skin, main_rear_hair, outline_rear_hair, sub_rear_hair,
    main_front_hair, outline_front_hair, sub_front_hair, main_back_hair,
    outline_back_hair, sub_back_hair, main_ponytail, outline_ponytail,
    sub_ponytail, main_ahoge, outline_ahoge, sub_ahoge, acc_color,
    high_color, main_eyes, outline_eyes, sub_eyes, main_r_eye,
    outline_r_eye, sub_r_eye, main_pupils, outline_pupils,
    main_r_pupil, outline_r_pupil, main_eyebrows, outline_eyebrows,
    main_r_eyebrow, outline_r_eyebrow, main_glasses, outline_glasses,
    sub_glasses, main_face_acc_top, outline_face_acc_top,
    sub_face_acc_top, main_face_acc_middle, outline_face_acc_middle,
    sub_face_acc_middle, main_face_acc_bottom, outline_face_acc_bottom,
    sub_face_acc_bottom, main_blush, main_shirt_logo, main_nose,
    outline_nose, main_mouth, outline_mouth, sub_mouth, main_hat,
    outline_hat, sub_hat, main_acc_top,outline_acc_top, sub_acc_top,
    main_acc_middle1, outline_acc_middle1, sub_acc_middle1,
    main_acc_middle2, outline_acc_middle2, sub_acc_middle2,
    main_acc_bottom, outline_acc_bottom, sub_acc_bottom, main_shirt,
    outline_shirt, sub_shirt, main_jacket, outline_jacket, sub_jacket,
    main_shoulders, outline_shoulders, sub_shoulders, main_r_shoulder,
    outline_r_shoulder, sub_r_shoulder, main_sleeves, outline_sleeves,
    sub_sleeves, main_r_sleeve, outline_r_sleeve, sub_r_sleeve,
    main_pants, outline_pants, sub_pants, main_r_pants,
    outline_r_pants, sub_r_pants, main_belt_skirt1, outline_belt_skirt1,
    sub_belt_skirt1, main_belt_skirt2, outline_belt_skirt2,
    sub_belt_skirt2, main_gloves, outline_gloves, sub_gloves,
    main_r_glove, outline_r_glove, sub_r_glove, main_shoes,
    outline_shoes, sub_shoes, main_r_shoe, outline_r_shoe, sub_r_shoe,
    main_socks, outline_socks, sub_socks, main_r_sock, outline_r_sock,
    sub_r_sock, main_cape, outline_cape, sub_cape, main_scarf1,
    outline_scarf1, sub_scarf1, main_scarf2, outline_scarf2,
    sub_scarf2, main_wings, outline_wings, sub_wings, main_r_wing,
    outline_r_wing, sub_r_wing, main_tail, outline_tail, sub_tail,
    main_l_prop, outline_l_prop, sub_l_prop, main_r_prop,
    outline_r_prop, sub_r_prop, main_shield, outline_shield,
    sub_shield, main_wrists, outline_wrists, sub_wrists, main_r_wrist,
    outline_r_wrist, sub_r_wrist, main_knees, outline_knees,
    sub_knees, main_r_knee, outline_r_knee, sub_r_knee, main_shadow,
    main_tint, main_front_effect, name_font_color, chat_font_color,
    main_bubble, outline_bubble, bg_tint_color, main_bg, sub_bg,
    fg_tint_color, main_behind_effect]
    
    try:
        data_final = "|".join(str(e) for e in liste_elements) # Chaque valeur doit être un string
        message = create_message(formulaire, data_gl, lg)
        return data_final, message
    except Exception as e:
        raise Exception(f"{la.get(lg).get("gl_to_gc")} {e}") 
