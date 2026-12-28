### ----------------------------------------------------------------------- ###
                    ### Importations de fonctions ###
### ----------------------------------------------------------------------- ###

from app.services.gc_gn.fct_gc_gn_profil import fix_profil

from app.services.gc_gn.fct_gc_gn_body import fix_icon, fix_pose, fix_xs_head_size_height

from app.services.gc_gn.fct_gc_gn_head import fix_front_hair, fix_back_hair
from app.services.gc_gn.fct_gc_gn_head import fix_rear_hair, fix_ahoge, fix_ponytail
from app.services.gc_gn.fct_gc_gn_head import fix_eyebrows, fix_pupils, fix_mouth
from app.services.gc_gn.fct_gc_gn_head import fix_nose, fix_blush, fix_face_shadow
from app.services.gc_gn.fct_gc_gn_head import fix_ears, fix_r_eye, fix_side_hair
from app.services.gc_gn.fct_gc_gn_head import fix_eyes_highlight, fix_eyes

from app.services.gc_gn.fct_gc_gn_clothes import fix_glasses, fix_face_acc, fix_hat
from app.services.gc_gn.fct_gc_gn_clothes import fix_acc, fix_shirt, fix_jacket
from app.services.gc_gn.fct_gc_gn_clothes import fix_sleeves, fix_pants, fix_socks
from app.services.gc_gn.fct_gc_gn_clothes import fix_shoes, fix_belt_skirt, fix_gloves
from app.services.gc_gn.fct_gc_gn_clothes import fix_wrists, fix_cape, fix_scarf
from app.services.gc_gn.fct_gc_gn_clothes import fix_tail, fix_shoulders, fix_knees
from app.services.gc_gn.fct_gc_gn_clothes import fix_logoshirt, fix_wings

from app.services.gc_gn.fct_gc_gn_others import fix_hide, fix_props, fix_shield
from app.services.gc_gn.fct_gc_gn_others import fix_effect, fix_pet, fix_chat

from app.services.gc_gn.fct_fix import fix_bg_fg, create_message

from app.services import ATTRIBUTS_GC, RA, erreur_fct

### ----------------------------------------------------------------------- ###
                        ### Fonction de convertion ###
### ----------------------------------------------------------------------- ###

def gc_to_gn(code_gc: str, options: dict, lg: str) -> tuple:
    """
    Convertit un code GC/GP à GN (windows v1.6).

    Args:
        code_gc: code GC du personnage.
        options: réponses aux questions dans le questionnaire sur le site web.
        lg: langue du siteweb.
        
    Returns:
        tuple: code GN (windows v1.6) du personnage, rapport de conversion.
    """
        # Création d'un dictionnaire entre le code du perso et sa signification #
    liste_code_gc = code_gc.split('|')
    data_gc = dict(zip(ATTRIBUTS_GC, liste_code_gc))

    try: # Profil #
        (name, birthday, age, profil, creator, fav_color, fav_food, location, 
            personality, job, gender, sexuality, pronouns) = fix_profil(data_gc, options, lg)
    except Exception as e:
        raise Exception(f"{RA.get(lg).get("profil_cvrt")} {e}")   
    
    try: # Body #
        icon = fix_icon(data_gc, lg)
        height, xs_height, head_size, xs_headsize = fix_xs_head_size_height(data_gc, lg)
        (pose, rotat_head, flip, rotat_pose, shadow, main_shadow, l_hand,
            r_hand, head_layer, body_mark, feet_layer, body_layer, main_skin, 
            outline_skin, tint, main_tint, headshape) = fix_pose(data_gc, lg)
    except Exception as e:
        raise Exception(f"{RA.get(lg).get("body_cvrt")} {e}")

    try: # Head #
        (front_hair, x_front_hair, y_front_hair, rotat1_front_hair, 
            rotat2_front_hair, xs_front_hair, ys_front_hair, main_front_hair, 
            sub_front_hair, outline_front_hair, highlight, high_color
            ) = fix_front_hair(data_gc, lg)
        (rear_hair1, x_rear_hair1, y_rear_hair1, xs_rear_hair1, 
            ys_rear_hair1, rotat_rear_hair1, main_rear_hair1, 
            sub_rear_hair1, outline_rear_hair1, acc_color_rear_hair1
            ) = fix_rear_hair(data_gc, lg)
        (back_hair1, x_back_hair1, y_back_hair1, rotat_back_hair1,
            xs_back_hair1, ys_back_hair1, main_back_hair1, sub_back_hair1,
            outline_back_hair1) = fix_back_hair('1', data_gc, lg)
        (ponytail, x_ponytail, y_ponytail, rotat_ponytail, xs_ponytail, 
            ys_ponytail, main_ponytail, sub_ponytail, outline_ponytail
            ) = fix_ponytail('l', data_gc, lg)
        (r_ponytail, x_r_ponytail, y_r_ponytail, rotat_r_ponytail, 
            xs_r_ponytail, ys_r_ponytail, main_r_ponytail, sub_r_ponytail, 
            outline_r_ponytail) = fix_ponytail('r', data_gc, lg)
        (ahoge1, x_ahoge1, y_ahoge1, rotat_ahoge1, xs_ahoge1, ys_ahoge1, 
            main_ahoge1, sub_ahoge1, outline_ahoge1) = fix_ahoge('1', data_gc, lg)
        acc_color = data_gc.get("acc_color")
        (eyes, x_eyes, y_eyes, rotat_eyes, xs_eyes, ys_eyes, x_eyeballs, 
            y_eyeballs, rotat_eyeballs, xs_eyeballs, ys_eyeballs, main_eyes, 
            sub_eyes, outline_eyes, scelera_eyes) = fix_eyes(data_gc, lg)
        (r_eye, x_r_eye, y_r_eye, rotat_r_eye, xs_r_eye, ys_r_eye, x_r_eyeball, 
            y_r_eyeball, rotat_r_eyeball, xs_r_eyeball, ys_r_eyeball, main_r_eye, 
            sub_r_eye, outline_r_eye, scelera_r_eye) = fix_r_eye(data_gc, lg)
        (eyebrows1, x_eyebrows1, y_eyebrows1, rotat_eyebrows1, xs_eyebrows1, 
            ys_eyebrows1, main_eyebrows1, outline_eyebrows1, r_eyebrow1, 
            x_r_eyebrow1,y_r_eyebrow1, rotat_r_eyebrow1, xs_r_eyebrow1, 
            ys_r_eyebrow1,main_r_eyebrow1, outline_r_eyebrow1
            ) = fix_eyebrows(data_gc, lg)
        (pupils, x_pupils, y_pupils, rotat_pupils, xs_pupils, ys_pupils, 
            main_pupils, outline_pupils, r_pupil, x_r_pupil, y_r_pupil, 
            rotat_r_pupil, xs_r_pupil, ys_r_pupil, main_r_pupil, outline_r_pupil
            ) = fix_pupils(data_gc, lg)
        (mouth, x_mouth, y_mouth, rotat_mouth, xs_mouth, ys_mouth, main_mouth, 
            sub_mouth, outline_mouth) = fix_mouth(data_gc, lg)
        (nose, x_nose, y_nose, rotat_nose, xs_nose, ys_nose, main_nose, outline_nose
            ) = fix_nose(data_gc, lg)
        (blush1, x_blush1, y_blush1, rotat_blush1, xs_blush1, ys_blush1, main_blush1
            ) = fix_blush(data_gc, lg)
        (face_shadow, x_face_shadow, y_face_shadow, rotat_face_shadow, xs_face_shadow, 
            ys_face_shadow, main_face_shadow) = fix_face_shadow(data_gc, lg)
        preset = data_gc.get("preset")
        (side_hair1, x_side_hair1, y_side_hair1, rotat_side_hair1, xs_side_hair1, 
            ys_side_hair1, main_side_hair1, sub_side_hair1, outline_side_hair1, 
            acc_color_side_hair1) = fix_side_hair(lg)
        (r_side_hair1, x_r_side_hair1, y_r_side_hair1, rotat_r_side_hair1, 
            xs_r_side_hair1, ys_r_side_hair1, main_r_side_hair1, sub_r_side_hair1, 
            outline_r_side_hair1, acc_color_r_side_hair1) = fix_side_hair(lg)
        (ahoge2, x_ahoge2, y_ahoge2, rotat_ahoge2, xs_ahoge2, ys_ahoge2, main_ahoge2, 
        sub_ahoge2, outline_ahoge2) = fix_ahoge('2', data_gc, lg)
        (ears, x_ears, y_ears, rotat_ears, xs_ears, ys_ears, main_ears, sub_ears, 
            outline_ears) = fix_ears('l', data_gc, lg)
        (r_ear, x_r_ear, y_r_ear, rotat_r_ear, xs_r_ear, ys_r_ear, main_r_ear, 
            sub_r_ear, outline_r_ear) = fix_ears('r', data_gc, lg)
        (eyes_high, x_eyes_high, y_eyes_high, rotat_eyes_high, xs_eyes_high, 
            ys_eyes_high, main_eyes_high, r_eye_high, x_r_eye_high, y_r_eye_high, 
            rotat_r_eye_high, xs_r_eye_high, ys_r_eye_high, main_r_eye_high
            ) = fix_eyes_highlight(lg)
        (back_hair2, x_back_hair2, y_back_hair2, rotat_back_hair2, xs_back_hair2, 
            ys_back_hair2, main_back_hair2, sub_back_hair2, outline_back_hair2
            ) = fix_back_hair('2', data_gc, lg)
    except Exception as e:
        raise Exception(f"{RA.get(lg).get("head_cvrt")} {e}")

    try: # Clothes #
        (glasses1, x_glasses1, y_glasses1, rotat_glasses1, xs_glasses1, 
            ys_glasses1, main_glasses1, sub_glasses1, outline_glasses1
            ) = fix_glasses(data_gc, lg)
        (face_acc1, x_face_acc1, y_face_acc1, rotat_face_acc1, xs_face_acc1, 
            ys_face_acc1, main_face_acc1, sub_face_acc1, outline_face_acc1
            ) = fix_face_acc('top', data_gc, lg)
        (face_acc2, x_face_acc2, y_face_acc2, rotat_face_acc2, xs_face_acc2, 
            ys_face_acc2, main_face_acc2, sub_face_acc2, outline_face_acc2
            ) = fix_face_acc('middle', data_gc, lg)
        (face_acc3, x_face_acc3, y_face_acc3, rotat_face_acc3, xs_face_acc3, 
            ys_face_acc3, main_face_acc3, sub_face_acc3, outline_face_acc3
            ) = fix_face_acc('bottom', data_gc, lg)
        (hat1, x_hat1, y_hat1, rotat_hat1, xs_hat1, ys_hat1, main_hat1, sub_hat1, 
            outline_hat1) = fix_hat('1', data_gc, lg)
        (acc1, x_acc1, y_acc1, rotat_acc1, xs_acc1, ys_acc1, main_acc1, sub_acc1, 
            outline_acc1) = fix_acc("top", data_gc, lg)
        (acc2, x_acc2, y_acc2, rotat_acc2, xs_acc2, ys_acc2, main_acc2, sub_acc2, 
            outline_acc2) = fix_acc("top", data_gc, lg)
        (acc3, x_acc3, y_acc3, rotat_acc3, xs_acc3, ys_acc3, main_acc3, sub_acc3, 
            outline_acc3) = fix_acc("top", data_gc, lg)
        (acc4, x_acc4, y_acc4, rotat_acc4, xs_acc4, ys_acc4, main_acc4, sub_acc4, 
            outline_acc4) = fix_acc("top", data_gc, lg)
        (shirt, x_shirt, y_shirt, rotat_shirt, xs_shirt, ys_shirt, x_shirt_bottom, 
            y_shirt_bottom, rotat_shirt_bottom, xs_shirt_bottom, ys_shirt_bottom,
            main_shirt, sub_shirt, outline_shirt, chest) = fix_shirt(data_gc, lg)
        (jacket1, x_jacket1, y_jacket1, rotat_jacket1, xs_jacket1, ys_jacket1, 
            x_jacket1_bottom, y_jacket1_bottom, rotat_jacket1_bottom, 
            xs_jacket1_bottom, ys_jacket1_bottom, main_jacket1, sub_jacket1, 
            outline_jacket1) = fix_jacket(data_gc, lg)
        (sleeves, x_sleeves, y_sleeves, rotat_sleeves, xs_sleeves, ys_sleeves, 
            x_sleeves_bottom, y_sleeves_bottom, rotat_sleeves_bottom, 
            xs_sleeves_bottom, ys_sleeves_bottom, main_sleeves, sub_sleeves, 
            outline_sleeves, r_sleeve, x_r_sleeve, y_r_sleeve, rotat_r_sleeve, 
            xs_r_sleeve, ys_r_sleeve, x_r_sleeve_bottom, y_r_sleeve_bottom, 
            rotat_r_sleeve_bottom, xs_r_sleeve_bottom, ys_r_sleeve_bottom, 
            main_r_sleeve, sub_r_sleeve, outline_r_sleeve) = fix_sleeves(data_gc, lg)
        (pants, main_pants, sub_pants, outline_pants, r_pants, main_r_pants, 
            sub_r_pants, outline_r_pants) = fix_pants(data_gc, lg)
        (socks, main_socks, sub_socks, outline_socks, r_sock, main_r_sock, sub_r_sock, 
            outline_r_sock) = fix_socks(data_gc, lg)
        (shoes, x_shoes, y_shoes, rotat_shoes, xs_shoes, ys_shoes, main_shoes, 
            sub_shoes, outline_shoes, r_shoe, x_r_shoe, y_r_shoe, rotat_r_shoe, 
            xs_r_shoe, ys_r_shoe, main_r_shoe, sub_r_shoe, outline_r_shoe
            ) = fix_shoes(data_gc, lg)
        (belt_skirt1, x_belt_skirt1, y_belt_skirt1, rotat_belt_skirt1, xs_belt_skirt1, 
            ys_belt_skirt1, main_belt_skirt1, sub_belt_skirt1, outline_belt_skirt1
            ) = fix_belt_skirt('1', data_gc, lg)
        (belt_skirt2, x_belt_skirt2, y_belt_skirt2, rotat_belt_skirt2, xs_belt_skirt2, 
            ys_belt_skirt2, main_belt_skirt2, sub_belt_skirt2, outline_belt_skirt2
            ) = fix_belt_skirt('2', data_gc, lg)
        (gloves, main_gloves, sub_gloves, outline_gloves, r_glove, main_r_glove, 
            sub_r_glove, outline_r_glove) = fix_gloves(data_gc, lg)
        (wrists, x_wrists, y_wrists, rotat_wrists, xs_wrists, ys_wrists, main_wrists, 
            sub_wrists, outline_wrists, r_wrist, x_r_wrist, y_r_wrist, rotat_r_wrist, 
            xs_r_wrist, ys_r_wrist, main_r_wrist, sub_r_wrist, outline_r_wrist
            ) = fix_wrists(data_gc, lg)
        (cape1, x_cape1, y_cape1, rotat_cape1, xs_cape1, ys_cape1, main_cape1, sub_cape1, 
            outline_cape1) = fix_cape('1',data_gc, lg)
        (scarf1, x_scarf1, y_scarf1, rotat_scarf1, xs_scarf1, ys_scarf1, main_scarf1, 
            sub_scarf1, outline_scarf1) = fix_scarf('1', data_gc, lg)
        (scarf2, x_scarf2, y_scarf2, rotat_scarf2, xs_scarf2, ys_scarf2, main_scarf2, 
            sub_scarf2,outline_scarf2) = fix_scarf('2', data_gc, lg)
        (wings1, x_wings1, y_wings1, rotat_wings1, xs_wings1, ys_wings1, main_wings1, 
            sub_wings1, outline_wings1, r_wing1, x_r_wing1, y_r_wing1, rotat_r_wing1, 
            xs_r_wing1, ys_r_wing1, main_r_wing1, sub_r_wing1, outline_r_wing1
            ) = fix_wings('1', data_gc, lg)
        (tail1, x_tail1, y_tail1, rotat_tail1, xs_tail1, ys_tail1, main_tail1, sub_tail1, 
            outline_tail1) = fix_tail('1', data_gc, lg)
        (shoulders, x_shoulders, y_shoulders, rotat_shoulders, xs_shoulders, ys_shoulders, 
            main_shoulders, sub_shoulders, outline_shoulders, r_shoulder, x_r_shoulder, 
            y_r_shoulder, rotat_r_shoulder, xs_r_shoulder, ys_r_shoulder, main_r_shoulder, 
            sub_r_shoulder, outline_r_shoulder) = fix_shoulders(data_gc, lg)
        (wings2, x_wings2, y_wings2, rotat_wings2, xs_wings2, ys_wings2, main_wings2, 
            sub_wings2, outline_wings2, r_wing2, x_r_wing2, y_r_wing2, rotat_r_wing2, 
            xs_r_wing2, ys_r_wing2, main_r_wing2, sub_r_wing2, outline_r_wing2
            ) = fix_wings('2', data_gc, lg)
        (knees, x_knees, y_knees, rotat_knees, xs_knees, ys_knees, main_knees, sub_knees, 
            outline_knees, r_knee, x_r_knee, y_r_knee, rotat_r_knee, xs_r_knee, ys_r_knee, 
            main_r_knee, sub_r_knee, outline_r_knee) = fix_knees(data_gc, lg)
        (logoshirt1, pose_logoshirt1, x_logoshirt1, y_logoshirt1, rotat_logoshirt1, 
            xs_logoshirt1, ys_logoshirt1, main_logoshirt1, sub_logoshirt1, 
            outline_logoshirt1) = fix_logoshirt(data_gc, lg)
        (face_acc4, x_face_acc4, y_face_acc4, rotat_face_acc4, xs_face_acc4, ys_face_acc4,
            main_face_acc4, sub_face_acc4, outline_face_acc4) = fix_face_acc('4', data_gc, lg)
        (hat2, x_hat2, y_hat2, rotat_hat2, xs_hat2, ys_hat2, main_hat2, sub_hat2, 
            outline_hat2) = fix_hat('2', data_gc, lg)
        (tail2, x_tail2, y_tail2, rotat_tail2, xs_tail2, ys_tail2, main_tail2, sub_tail2, 
            outline_tail2) = fix_tail('2', data_gc, lg)
        (cape2, x_cape2, y_cape2, rotat_cape2, xs_cape2, ys_cape2, main_cape2, sub_cape2, 
            outline_cape2) = fix_cape('2', data_gc, lg)
    except Exception as e:
            raise Exception(f"{RA.get(lg).get("clothes_cvrt")} {e}")

    try: # Others #
        (l_prop, x_l_prop, y_l_prop, xs_l_prop, ys_l_prop, rotat_l_prop, main_l_prop, 
            sub_l_prop, outline_l_prop) = fix_props('left', data_gc, lg)
        (r_prop, x_r_prop, y_r_prop, xs_r_prop, ys_r_prop, rotat_r_prop, main_r_prop, 
            sub_r_prop, outline_r_prop) = fix_props('right', data_gc, lg)
        (shield, x_shield, y_shield, xs_shield, ys_shield, rotat_shield, main_shield, 
            sub_shield, outline_shield) = fix_shield(data_gc, lg)
        (display_outlines, display_head, display_face, display_hair, display_body, 
            display_shoulder, display_hand, display_back_shoulder, display_back_hand, 
            display_thigh, display_foot, display_back_thigh, display_back_foot, 
            display_colors) = fix_hide(data_gc, lg)
        fx1, x_FX1, y_FX1, rotat_FX1, xs_FX1, ys_FX1, main_FX1, sub_FX1, outline_FX1 = (
            fix_effect(lg))
        fx2, x_FX2, y_FX2, rotat_FX2, xs_FX2, ys_FX2, main_FX2, sub_FX2, outline_FX2 = (
            fix_effect(lg))
        pet_choice, x_pet, y_pet, rotat_pet, xs_pet, ys_pet, pet_position, pet_shadow = (
            fix_pet(data_gc, lg))
        (name_font, chat_font, bubble_type, emote, chat_style, name_font_color, 
            chat_font_color, main_bubble, outline_bubble, x_emote, y_emote, rotat_emote, 
            xs_emote, ys_emote) = fix_chat(data_gc, lg)
    except Exception as e:
        raise Exception(f"{RA.get(lg).get("others_cvrt")} {e}")

    try: # Background and Foreground #
        (bg, x_bg, y_bg, xs_bg, ys_bg, tint_bg, bg_tint_color, main_bg, sub_bg, fg, tint_fg, fg_tint_color) = fix_bg_fg(data_gc, lg)
    except Exception as e:
        raise Exception(f"{RA.get(lg).get("bg_fg_cvrt")} {e}")
          
    liste_elements = [
        name, birthday, age, profil, creator, fav_color, fav_food, location, 
        personality, job, '2', '1', '1', icon, xs_height, height, pose, rotat_pose, 
        flip, shadow, head_layer, 1, front_hair, rear_hair1, back_hair1, 
        ponytail, ahoge1, eyes, r_eye, eyebrows1, r_eyebrow1, pupils, r_pupil, 
        mouth, glasses1, face_acc1, face_acc2, face_acc3, hat1, acc1, acc2, 
        acc3, acc4, shirt, jacket1, sleeves, r_sleeve, pants, r_pants, socks, 
        r_sock, shoes, r_shoe, belt_skirt1, belt_skirt2, gloves, r_glove, 
        wrists, r_wrist, cape1, scarf1, scarf2, wings1, r_wing1, tail1, 
        shoulders, r_shoulder, l_prop, r_prop, 1, 1, shield, 1, 1, headshape,
        nose, blush1, xs_headsize, head_size, rotat_head, y_blush1, 1, l_hand, 
        r_hand, xs_l_prop, xs_r_prop, rotat_l_prop, rotat_r_prop, xs_shield, 
        rotat_shield, knees, r_knee, logoshirt1, y_logoshirt1, face_shadow,
        tint, display_outlines, fx1, xs_FX1, ys_FX1, pet_choice, 1, 0, 0, 0, 
        0, 0, x_eyes, y_eyes, xs_eyes, ys_eyes, rotat_eyes, x_r_eye, y_r_eye, 
        xs_r_eye, ys_r_eye, rotat_r_eye, x_pupils, y_pupils, xs_pupils, 
        ys_pupils, rotat_pupils, x_r_pupil, y_r_pupil, xs_r_pupil, ys_r_pupil, 
        rotat_r_pupil, x_eyebrows1, y_eyebrows1, xs_eyebrows1, ys_eyebrows1, 
        rotat_eyebrows1, x_r_eyebrow1, y_r_eyebrow1, xs_r_eyebrow1, ys_r_eyebrow1, 
        rotat_r_eyebrow1, x_mouth, y_mouth, xs_mouth, ys_mouth, rotat_mouth, 
        x_nose, y_nose, xs_nose, ys_nose, rotat_nose, x_hat1, y_hat1, xs_hat1, 
        ys_hat1, rotat_hat1, x_glasses1, y_glasses1, xs_glasses1, ys_glasses1, 
        rotat_glasses1, x_acc1, y_acc1, xs_acc1, ys_acc1, rotat_acc1, x_acc2, 
        y_acc2, xs_acc2, ys_acc2, rotat_acc2, x_acc3, y_acc3, xs_acc3, ys_acc3, 
        rotat_acc3, x_acc4, y_acc4, xs_acc4, ys_acc4, rotat_acc4, x_face_acc1, 
        y_face_acc1, xs_face_acc1, ys_face_acc1, rotat_face_acc1, x_face_acc2, 
        y_face_acc2, xs_face_acc2, ys_face_acc2, rotat_face_acc2, x_face_acc3, 
        y_face_acc3, xs_face_acc3, ys_face_acc3, rotat_face_acc3, xs_cape1, 
        ys_cape1, rotat_cape1, xs_tail1, ys_tail1, rotat_tail1, x_wings1, y_wings1, 
        xs_wings1, ys_wings1, rotat_wings1, preset, highlight, x_front_hair, 
        y_front_hair, xs_front_hair, ys_front_hair, x_ahoge1, y_ahoge1, xs_ahoge1,
        ys_ahoge1, rotat1_front_hair, rotat_back_hair1, rotat_ahoge1, pet_shadow,
        pet_position, x_pet, y_pet, xs_pet, ys_pet, rotat_pet, display_head, 
        display_face, display_hair, display_body, display_shoulder, display_hand, 
        display_back_shoulder, display_back_hand, display_thigh, display_foot,
        display_back_thigh, display_back_foot, name_font, chat_font, bubble_type, 
        emote, chat_style, bg, x_bg, y_bg, xs_bg, ys_bg, tint_bg, fg, tint_fg, 
        x_back_hair1, y_back_hair1, xs_back_hair1, ys_back_hair1, x_ponytail, 
        y_ponytail, xs_ponytail, ys_ponytail, rotat_ponytail, x_cape1, y_cape1, 
        x_tail1, y_tail1, x_FX1, y_FX1, fx2, x_FX2, y_FX2, xs_FX2, ys_FX2, 1, 
        rotat_FX1, rotat_FX2, x_l_prop, y_l_prop, x_r_prop, y_r_prop, x_shield, 
        y_shield, 0, 0, main_skin, outline_skin, main_rear_hair1, outline_rear_hair1, 
        sub_rear_hair1, main_front_hair, outline_front_hair, sub_front_hair, 
        main_back_hair1, outline_back_hair1, sub_back_hair1, main_ponytail, 
        outline_ponytail, sub_ponytail, main_ahoge1, outline_ahoge1, sub_ahoge1, 
        acc_color, high_color, main_eyes, outline_eyes, sub_eyes, main_r_eye, 
        outline_r_eye, sub_r_eye, main_pupils, outline_pupils, main_r_pupil, 
        outline_r_pupil, main_eyebrows1, outline_eyebrows1, main_r_eyebrow1, 
        outline_r_eyebrow1, main_glasses1, outline_glasses1, sub_glasses1, 
        main_face_acc1, outline_face_acc1, sub_face_acc1, main_face_acc2, 
        outline_face_acc2, sub_face_acc2, main_face_acc3, outline_face_acc3, 
        sub_face_acc3, main_blush1, main_logoshirt1, main_nose, outline_nose, 
        main_mouth, outline_mouth, sub_mouth, main_hat1, outline_hat1, sub_hat1, 
        main_acc1, outline_acc1, sub_acc1, main_acc2, outline_acc2, sub_acc2, 
        main_acc3, outline_acc3, sub_acc3, main_acc4, outline_acc4, sub_acc4, 
        main_shirt, outline_shirt, sub_shirt, main_jacket1, outline_jacket1, 
        sub_jacket1, main_shoulders, outline_shoulders, sub_shoulders, main_r_shoulder, 
        outline_r_shoulder, sub_r_shoulder, main_sleeves, outline_sleeves, 
        sub_sleeves, main_r_sleeve, outline_r_sleeve, sub_r_sleeve, main_pants, 
        outline_pants, sub_pants, main_r_pants, outline_r_pants, sub_r_pants, 
        main_belt_skirt1, outline_belt_skirt1, sub_belt_skirt1, main_belt_skirt2, 
        outline_belt_skirt2, sub_belt_skirt2, main_gloves, outline_gloves, 
        sub_gloves, main_r_glove, outline_r_glove, sub_r_glove, main_shoes, 
        outline_shoes, sub_shoes, main_r_shoe, outline_r_shoe, sub_r_shoe, 
        main_socks, outline_socks, sub_socks, main_r_sock, outline_r_sock, 
        sub_r_sock, main_cape1, outline_cape1, sub_cape1, main_scarf1, 
        outline_scarf1, sub_scarf1, main_scarf2, outline_scarf2, sub_scarf2, 
        main_wings1, outline_wings1, sub_wings1, main_r_wing1, outline_r_wing1, 
        sub_r_wing1, main_tail1, outline_tail1, sub_tail1, main_l_prop, 
        outline_l_prop, sub_l_prop, main_r_prop, outline_r_prop, sub_r_prop, 
        main_shield, outline_shield, sub_shield, main_wrists, outline_wrists, 
        sub_wrists, main_r_wrist, outline_r_wrist, sub_r_wrist, main_knees, 
        outline_knees, sub_knees, main_r_knee, outline_r_knee, sub_r_knee, 
        main_face_shadow, main_tint, '020202', name_font_color, chat_font_color, 
        main_bubble, outline_bubble, bg_tint_color, main_bg, sub_bg, fg_tint_color, 
        '020202', scelera_eyes, scelera_r_eye, x_scarf1, y_scarf1, xs_scarf1, 
        ys_scarf1, rotat_scarf1, x_scarf2, y_scarf2, xs_scarf2, ys_scarf2, 
        rotat_scarf2, x_belt_skirt1, y_belt_skirt1, xs_belt_skirt1, ys_belt_skirt1, 
        rotat_belt_skirt1, x_belt_skirt2, y_belt_skirt2, xs_belt_skirt2, 
        ys_belt_skirt2, rotat_belt_skirt2, x_shoes, y_shoes, xs_shoes, ys_shoes, 
        rotat_shoes, x_r_shoe, y_r_shoe, xs_r_shoe, ys_r_shoe, rotat_r_shoe, 
        rotat2_front_hair, x_rear_hair1, y_rear_hair1, xs_rear_hair1, ys_rear_hair1, 
        rotat_rear_hair1, x_blush1, xs_blush1, ys_blush1, rotat_blush1, 
        x_face_shadow, y_face_shadow, xs_face_shadow, ys_face_shadow, 
        rotat_face_shadow, x_logoshirt1, xs_logoshirt1, ys_logoshirt1, rotat_logoshirt1, 
        pose_logoshirt1, x_jacket1, y_jacket1, xs_jacket1, ys_jacket1, rotat_jacket1, 
        x_jacket1_bottom, y_jacket1_bottom, xs_jacket1_bottom, ys_jacket1_bottom, 
        rotat_jacket1_bottom, x_r_wing1, y_r_wing1, xs_r_wing1, ys_r_wing1, 
        rotat_r_wing1, main_shadow, feet_layer, x_shoulders, y_shoulders, 
        xs_shoulders, ys_shoulders, rotat_shoulders, x_r_shoulder, y_r_shoulder, 
        xs_r_shoulder, ys_r_shoulder, rotat_r_shoulder, x_wrists, y_wrists, 
        xs_wrists, ys_wrists, rotat_wrists, x_r_wrist, y_r_wrist, xs_r_wrist, 
        ys_r_wrist, rotat_r_wrist, display_colors, x_knees, y_knees, xs_knees, 
        ys_knees, rotat_knees, x_r_knee, y_r_knee, xs_r_knee, ys_r_knee, rotat_r_knee, 
        body_mark, 1, 1, body_layer, side_hair1, r_side_hair1, main_side_hair1, 
        outline_side_hair1, sub_side_hair1, acc_color_side_hair1, main_r_side_hair1, 
        outline_r_side_hair1, sub_r_side_hair1, acc_color_r_side_hair1, x_side_hair1, 
        y_side_hair1, xs_side_hair1, ys_side_hair1, rotat_side_hair1, x_r_side_hair1, 
        y_r_side_hair1, xs_r_side_hair1, ys_r_side_hair1, rotat_r_side_hair1, chest, 
        ahoge2, x_ahoge2, y_ahoge2, xs_ahoge2, ys_ahoge2, rotat_ahoge2, main_ahoge2, 
        outline_ahoge2, sub_ahoge2, r_ponytail, x_r_ponytail, y_r_ponytail, 
        xs_r_ponytail, ys_r_ponytail, rotat_r_ponytail, main_r_ponytail, 
        outline_r_ponytail, sub_r_ponytail, x_eyeballs, y_eyeballs, xs_eyeballs, 
        ys_eyeballs, rotat_eyeballs, x_r_eyeball, y_r_eyeball, xs_r_eyeball, 
        ys_r_eyeball, rotat_r_eyeball, ears, r_ear, main_ears, outline_ears, sub_ears, 
        main_r_ear, outline_r_ear, sub_r_ear, x_ears, y_ears, xs_ears, ys_ears, 
        rotat_ears, x_r_ear, y_r_ear, xs_r_ear, ys_r_ear, rotat_r_ear, eyes_high, 
        r_eye_high, main_eyes_high, main_r_eye_high, x_eyes_high, y_eyes_high, 
        xs_eyes_high, ys_eyes_high, rotat_eyes_high, x_r_eye_high, y_r_eye_high, 
        xs_r_eye_high, ys_r_eye_high, rotat_r_eye_high, acc_color_rear_hair1, pronouns, 
        main_FX1, outline_FX1, sub_FX1, main_FX2, outline_FX2, sub_FX2, ys_r_prop, 
        ys_l_prop, ys_shield, hat2, x_hat2, y_hat2, xs_hat2, ys_hat2, rotat_hat2, main_hat2, 
        outline_hat2, sub_hat2, face_acc4, x_face_acc4, y_face_acc4, xs_face_acc4, ys_face_acc4, 
        rotat_face_acc4, main_face_acc4, outline_face_acc4, sub_face_acc4, 
        back_hair2, x_back_hair2, y_back_hair2, xs_back_hair2, ys_back_hair2, 
        rotat_back_hair2, main_back_hair2, outline_back_hair2, sub_back_hair2, gender, 
        sexuality, x_shirt, y_shirt, xs_shirt, ys_shirt, rotat_shirt, x_shirt_bottom, 
        y_shirt_bottom, xs_shirt_bottom, ys_shirt_bottom, rotat_shirt_bottom, x_sleeves, 
        y_sleeves, xs_sleeves, ys_sleeves, rotat_sleeves, x_r_sleeve, y_r_sleeve, 
        xs_r_sleeve, ys_r_sleeve, rotat_r_sleeve, x_sleeves_bottom, y_sleeves_bottom, 
        xs_sleeves_bottom, ys_sleeves_bottom, rotat_sleeves_bottom, x_r_sleeve_bottom, 
        y_r_sleeve_bottom, xs_r_sleeve_bottom, ys_r_sleeve_bottom, rotat_r_sleeve_bottom, 
        tail2, x_tail2, y_tail2, xs_tail2, ys_tail2, rotat_tail2, main_tail2, 
        outline_tail2, sub_tail2, cape2, x_cape2, y_cape2, xs_cape2, ys_cape2, 
        rotat_cape2, main_cape2, outline_cape2, sub_cape2, wings2, x_wings2, y_wings2, 
        xs_wings2, ys_wings2, rotat_wings2, main_wings2, outline_wings2, sub_wings2, 
        r_wing2, x_r_wing2, y_r_wing2, xs_r_wing2, ys_r_wing2, rotat_r_wing2, main_r_wing2, 
        outline_r_wing2, sub_r_wing2, outline_logoshirt1, sub_logoshirt1, x_emote, y_emote, 
        xs_emote, ys_emote, rotat_emote
    ]
    
    try:
        data_final = "|".join(str(e) for e in liste_elements)
        message = create_message(data_gc, lg)
        return data_final, message
    except Exception as e:
        raise Exception(erreur_fct(lg, gc_to_gn, e))    