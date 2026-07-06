### ----------------------------------------------------------------------- ###
            ### Importations de modules internes et externes ###
### ----------------------------------------------------------------------- ###

    # Importations de modules internes
from app.services.gc_gl2.fct_gc_to_gl2_profil import fix_profil

from app.services.gc_gl2.fct_gc_to_gl2_body import fix_ani_hair_cape_tail_wings, fix_arms, fix_blink, fix_calfs
from app.services.gc_gl2.fct_gc_to_gl2_body import fix_ears, fix_forearms, fix_face_layer, fix_hand, fix_head
from app.services.gc_gl2.fct_gc_to_gl2_body import fix_headshape, fix_height, fix_torso, fix_thighs, fix_skin_display
from app.services.gc_gl2.fct_gc_to_gl2_body import fix_shadow, fix_line_opacity, fix_skin_colors
from app.services.gc_gl2.fct_gc_to_gl2_body import custom_pose, fix_xs_height

from app.services.gc_gl2.fct_gc_to_gl2_hair import fix_back_hair, fix_front_hair, fix_front_highlight, fix_ponytail
from app.services.gc_gl2.fct_gc_to_gl2_hair import fix_hair_tip, fix_r_ponytail, fix_rear_highlight, fix_rear_hair
from app.services.gc_gl2.fct_gc_to_gl2_hair import fix_side_hair

from app.services.gc_gl2.fct_gc_to_gl2_face import fix_eyebrows, fix_eyes, fix_eyes_highlight, fix_iris, fix_mouth
from app.services.gc_gl2.fct_gc_to_gl2_face import fix_nose, fix_pupils, fix_r_eye, fix_r_eye_highlight, fix_r_eyebrow
from app.services.gc_gl2.fct_gc_to_gl2_face import fix_r_iris, fix_r_pupil

from app.services.gc_gl2.fct_gc_to_gl2_head import fix_face_acc, fix_glasses, fix_hat, fix_neck, fix_other

from app.services.gc_gl2.fct_gc_to_gl2_upper import fix_glove, fix_jacket, fix_shirt, fix_shoulder, fix_sleeve
from app.services.gc_gl2.fct_gc_to_gl2_upper import fix_wrist

from app.services.gc_gl2.fct_gc_to_gl2_lower import fix_foot_acc, fix_belt_skirt, fix_pants, fix_shoe, fix_sock
from app.services.gc_gl2.fct_gc_to_gl2_lower import fix_thigh_acc

from app.services.gc_gl2.fct_gc_to_gl2_extra import fix_FXs, fix_logohat, fix_props, fix_cape, fix_logoshirt
from app.services.gc_gl2.fct_gc_to_gl2_extra import fix_tail, fix_wings

from app.services.listes import attributs_gc
from app.services.gc_gl2.fct_fix import create_message
from app.services.docjson import lb

    # Importation de module externe
import random
from random import choice

### ----------------------------------------------------------------------- ###
                        ### Fonctions de convertion ###
### ----------------------------------------------------------------------- ###

def gc_to_gl2(code_gc: str, options: dict, lg: str) -> tuple:
    """
    Fonction qui permet de convertir un code GC à GL2.

    Args:
        code_gc: code GC du personnage.
        options: réponses aux questions dans le questionnaire sur le site web.
        lg: langue du siteweb.
        
    Returns:
        tuple: code GL2 du personnage, code pose GL2 du personnage, rapport de conversion.
    """

        # Création d'un dictionnaire entre le code du perso et sa signification #
    liste_code_gc = code_gc.split('|')
    data_gc = dict(zip(attributs_gc, liste_code_gc))
    
        # Réponses aux questions #
    question_pronouns = options.get("pronouns")
    question_ears = options.get("ears")
    question_custom_pose = options.get("custom_pose")
    question_l_forearm = options.get("l_forearm")
    question_r_forearm = options.get("r_forearm")
    question_l_arm = options.get("l_arm")
    question_r_arm = options.get("r_arm")
    question_l_thigh = options.get("l_thigh")
    question_r_thigh = options.get("r_thigh")
    question_l_calf = options.get("l_calf")
    question_r_calf = options.get("r_calf")
    question_head = options.get("head")
    question_torso = options.get("torso")
    question_blush = options.get("blush")

    questions_corps = {
        "l_arm": question_l_arm, "l_calf": question_l_calf,
        "l_forearm": question_l_forearm, "l_thigh": question_l_thigh,
        "r_arm": question_r_arm, "r_calf": question_r_calf,
        "r_forearm": question_r_forearm, "r_thigh": question_r_thigh,
        "torso": question_torso
    }

    try: # Profil #
        name, creator, birthdate, age, pronouns, profil, icon, nombre = (
            fix_profil(question_pronouns, data_gc, lg)
        )
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("profil")} {e}")

    try: # Body #
        xs_height = fix_xs_height(data_gc.get('xs_height'), lg)
        height = fix_height(data_gc.get('height'), lg)
        headshape = fix_headshape(data_gc.get('chin'), lg)
        (ears, r_ear, x_ears, x_r_ear, y_ears, y_r_ear, rotat_ears, rotat_r_ear,
            xs_ears, xs_r_ear, ys_ears, ys_r_ear, xskew_ears, xskew_r_ear,
            yskew_ears, yskew_r_ear, base_ears, base_r_ear, trim_ears, trim_r_ear,
            shade_ears, shade_r_ear, line_ears, line_r_ear, opacity_ears,
            opacity_r_ear
        ) = fix_ears(question_ears, data_gc, lg)
        tint = data_gc.get('tint')
        base_tint = data_gc.get('main_tint')
        (shadow, x_shadow, y_shadow, rotat_shadow, xs_shadow, ys_shadow,
            opacity_shadow, xskew_shadow, yskew_shadow, base_shadow
        ) = fix_shadow(data_gc.get('shadow'), data_gc, lg)
        base_skin, trim_skin, line_skin = fix_skin_colors(data_gc, lg)
        ani_blink = fix_blink(data_gc.get('ani_blink'), lg)
        ani_front_hair = fix_ani_hair_cape_tail_wings(data_gc.get('ani_front_hair'), lg)
        ani_back_hair = fix_ani_hair_cape_tail_wings(data_gc.get('ani_back_hair'), lg)
        if data_gc.get('ani_cape') == data_gc.get('ani_tail'):
            ani_cape_tail = fix_ani_hair_cape_tail_wings(data_gc.get('ani_cape'), lg)
        elif data_gc.get('cape') == 0 and data_gc.get('tail') != 0:
            ani_cape_tail = fix_ani_hair_cape_tail_wings(data_gc.get('cape'), lg)
        elif data_gc.get('tail') == 0 and data_gc.get('cap') != 0:
            ani_cape_tail = fix_ani_hair_cape_tail_wings(data_gc.get('tail'), lg)
        else:
            choice_ani_cape_tail = random.choice([data_gc.get('ani_cape'), data_gc.get('ani_tail')])
            ani_cape_tail = fix_ani_hair_cape_tail_wings(choice_ani_cape_tail, lg)
        ani_wings = fix_ani_hair_cape_tail_wings(data_gc.get('ani_wings'), lg)
        skin_display = fix_skin_display(data_gc, lg)
        face_layer = fix_face_layer(data_gc.get('face_layer_order'), data_gc, lg)
        hand_layer = feet_layer = '1'
        color_opacity = all_opacity = '20'
        line_opacity = fix_line_opacity(data_gc.get('display_outlines'), lg)
        pose_layer = '1'
        pose = question_custom_pose
        (l_hand, r_hand, x_r_hand, x_l_hand, y_r_hand, y_l_hand, rotat_l_hand,
            rotat_r_hand, xs_r_hand, xs_l_hand, ys_r_hand, ys_l_hand
        ) = fix_hand(data_gc.get('r_hand'), data_gc.get('l_hand'), data_gc, lg)
        (x_l_forearm, x_r_forearm, y_l_forearm, y_r_forearm, rotat_l_forearm,
            rotat_r_forearm, xs_l_forearm, xs_r_forearm, ys_l_forearm, ys_r_forearm,
            xskew_l_forearm, xskew_r_forearm, yskew_l_forearm, yskew_r_forearm
        ) = fix_forearms(question_l_forearm, question_r_forearm, data_gc, lg)
        (x_l_arm, x_r_arm, y_l_arm, y_r_arm, rotat_l_arm, rotat_r_arm, xs_l_arm,
            xs_r_arm, ys_l_arm, ys_r_arm, xskew_l_arm, xskew_r_arm, yskew_l_arm,
            yskew_r_arm
        ) = fix_arms(question_l_arm, question_r_arm, data_gc, lg)
        (x_l_thigh, x_r_thigh, y_l_thigh, y_r_thigh, rotat_l_thigh, rotat_r_thigh,
            xs_l_thigh, xs_r_thigh, ys_l_thigh, ys_r_thigh, xskew_l_thigh,
            xskew_r_thigh, yskew_l_thigh, yskew_r_thigh
        ) = fix_thighs(question_l_thigh, question_r_thigh, data_gc, lg)
        (x_l_calf, x_r_calf, y_l_calf, y_r_calf, rotat_l_calf, rotat_r_calf,
            xs_l_calf, xs_r_calf, ys_l_calf, ys_r_calf, xskew_l_calf, xskew_r_calf,
            yskew_l_calf, yskew_r_calf
        ) = fix_calfs(question_l_calf, question_r_calf, data_gc, lg)
        (x_head, y_head, rotat_head, xs_head, ys_head, xskew_head, yskew_head
        ) = fix_head(question_head, data_gc, lg)
        (x_torso, y_torso, rotat_torso, xs_torso, ys_torso, xskew_torso, yskew_torso
        ) = fix_torso(question_torso, data_gc, lg)
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("corps")} {e}")

    try: # Hair #
        if data_gc.get("front_hair") == 1: 
            acc_color = data_gc.get('base_front_hair')
        else:
            acc_color = data_gc.get('acc_color')
        (rear_hair, x_rear_hair, y_rear_hair, rotat_rear_hair, xs_rear_hair,
            ys_rear_hair, opacity_rear_hair, xskew_rear_hair, yskew_rear_hair,
            base_rear_hair, trim_rear_hair, shade_rear_hair, line_rear_hair
        ) = fix_rear_hair(data_gc.get('rear_hair'), data_gc, lg)
        (front_hair, x_front_hair, y_front_hair, rotat_front_hair, xs_front_hair,
            ys_front_hair, opacity_front_hair, xskew_front_hair, yskew_front_hair,
            base_front_hair, trim_front_hair, shade_front_hair, line_front_hair
        ) = fix_front_hair(data_gc.get('front_hair'), data_gc, lg)
        (side_hair, x_side_hair, y_side_hair, rotat_side_hair, xs_side_hair,
            ys_side_hair, opacity_side_hair, xskew_side_hair, yskew_side_hair,
            base_side_hair, trim_side_hair, shade_side_hair, line_side_hair
        ) = fix_side_hair(data_gc, lg)
        (r_side_hair, x_r_side_hair, y_r_side_hair, rotat_r_side_hair,
            xs_r_side_hair, ys_r_side_hair, opacity_r_side_hair, xskew_r_side_hair,
            yskew_r_side_hair, base_r_side_hair, trim_r_side_hair,
            shade_r_side_hair, line_r_side_hair
        ) = fix_side_hair(data_gc, lg)
        (hair_tip, x_hair_tip, y_hair_tip, rotat_hair_tip, xs_hair_tip, ys_hair_tip,
            opacity_hair_tip, xskew_hair_tip, yskew_hair_tip, base_hair_tip,
            trim_hair_tip, shade_hair_tip, line_hair_tip
        ) = fix_hair_tip(data_gc.get('ahoge'), data_gc, lg)
        (back_hair, x_back_hair, y_back_hair, rotat_back_hair, xs_back_hair,
            ys_back_hair, opacity_back_hair, xskew_back_hair, yskew_back_hair,
            base_back_hair, trim_back_hair, shade_back_hair, line_back_hair
        ) = fix_back_hair(data_gc.get('back_hair'), data_gc, lg)
        (ponytail, x_ponytail, y_ponytail, rotat_ponytail, xs_ponytail, ys_ponytail,
            opacity_ponytail, xskew_ponytail, yskew_ponytail, base_ponytail,
            trim_ponytail, shade_ponytail, line_ponytail
        ) = fix_ponytail(data_gc.get('ponytail'), data_gc, lg)
        (r_ponytail, x_r_ponytail, y_r_ponytail, rotat_r_ponytail, xs_r_ponytail,
            ys_r_ponytail, opacity_r_ponytail, xskew_r_ponytail, yskew_r_ponytail,
            base_r_ponytail, trim_r_ponytail, shade_r_ponytail, line_r_ponytail
        ) = fix_r_ponytail(data_gc.get('ponytail'), data_gc, lg)
        (rear_highlight, x_rear_highlight, y_rear_highlight, rotat_rear_highlight,
            xs_rear_highlight, ys_rear_highlight, xskew_rear_highlight,
            yskew_rear_highlight, base_rear_highlight
        ) = fix_rear_highlight(data_gc, lg)
        (front_highlight, x_front_highlight, y_front_highlight,
            rotat_front_highlight, xs_front_highlight, ys_front_highlight,
            xskew_front_highlight, yskew_front_highlight, base_front_highlight
        ) = fix_front_highlight(data_gc.get('highlight'), data_gc, lg)
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("cheveux")} {e}")

    try: # Face #
        (eyes, x_eyes, y_eyes, rotat_eyes, xs_eyes, ys_eyes, opacity_eyes,
            xskew_eyes, yskew_eyes, base_eyes, trim_eyes, line_eyes, scelera_eyes
        ) = fix_eyes(data_gc.get('eyes'), data_gc, lg)
        (r_eye, x_r_eye, y_r_eye, rotat_r_eye, xs_r_eye, ys_r_eye, opacity_r_eye,
            xskew_r_eye, yskew_r_eye, base_r_eye, trim_r_eye, line_r_eye,
            scelera_r_eye
        ) = fix_r_eye(data_gc.get('r_eye'), data_gc, lg)
        #print("Eyes done")
        (iris, x_iris, y_iris, rotat_iris, xs_iris, ys_iris, opacity_iris,
            xskew_iris, yskew_iris, base_iris, trim_iris, shade_iris, line_iris
        ) = fix_iris(data_gc.get('eyes'), data_gc, lg)
        #print("Iris done")
        (r_iris, x_r_iris, y_r_iris, rotat_r_iris, xs_r_iris, ys_r_iris,
            opacity_r_iris, xskew_r_iris, yskew_r_iris, base_r_iris, trim_r_iris,
            shade_r_iris, line_r_iris
        ) = fix_r_iris(data_gc.get('r_eye'), data_gc, lg)
        #print("Irises done")
        (pupils, x_pupils, y_pupils, rotat_pupils, xs_pupils, ys_pupils,
            xskew_pupils, yskew_pupils, base_pupils, line_pupils
        ) = fix_pupils(data_gc.get('pupils'), data_gc, lg)
        (r_pupil, x_r_pupil, y_r_pupil, rotat_r_pupil, xs_r_pupil, ys_r_pupil,
            xskew_r_pupil, yskew_r_pupil, base_r_pupil, line_r_pupil
        ) = fix_r_pupil(data_gc.get('r_pupil'), data_gc, lg)
        #print("Pupils done")
        (eyes_high, x_eyes_high, y_eyes_high, rotat_eyes_high, xs_eyes_high,
            ys_eyes_high, xskew_eyes_high, yskew_eyes_high, base_eyes_high
        ) = fix_eyes_highlight(data_gc.get('eyes'), data_gc, lg)
        (r_eye_high, x_r_eye_high, y_r_eye_high, rotat_r_eye_high, xs_r_eye_high,
            ys_r_eye_high, xskew_r_eye_high, yskew_r_eye_high, base_r_eye_high
        ) = fix_r_eye_highlight(data_gc.get('r_eye'), data_gc, lg)
        #print("Eyes highlights done")
        (eyebrows, x_eyebrows, y_eyebrows, rotat_eyebrows, xs_eyebrows, ys_eyebrows,
            xskew_eyebrows, yskew_eyebrows, base_eyebrows, line_eyebrows
        ) = fix_eyebrows(data_gc.get('eyebrows'), data_gc, lg)
        (r_eyebrow, x_r_eyebrow, y_r_eyebrow, rotat_r_eyebrow, xs_r_eyebrow,
            ys_r_eyebrow, xskew_r_eyebrow, yskew_r_eyebrow, base_r_eyebrow,
            line_r_eyebrow
        ) = fix_r_eyebrow(data_gc.get('r_eyebrow'), data_gc, lg)
        #print("Eyebrows done")
        (mouth, x_mouth, y_mouth, rotat_mouth, xs_mouth, ys_mouth, xskew_mouth,
            yskew_mouth, opacity_mouth, base_mouth, trim_mouth, shade_mouth,
            line_mouth
        ) = fix_mouth(data_gc.get('mouth'), data_gc, lg)
        #print("Mouth done")
        (nose, x_nose, y_nose, rotat_nose, xs_nose, ys_nose, xskew_nose, yskew_nose,
            base_nose, line_nose
        ) = fix_nose(data_gc.get('nose'), data_gc, lg)
        #print("Nose done")

    except Exception as e:
        raise Exception(f"{lb.get(lg).get("visage")} {e}")

    try: # Head #
        (hat_f, x_hat_f, y_hat_f, rotat_hat_f, xs_hat_f, ys_hat_f, xskew_hat_f,
            yskew_hat_f, opacity_hat_f, base_hat_f, trim_hat_f, shade_hat_f,
            line_hat_f, hat_b, x_hat_b, y_hat_b, rotat_hat_b, xs_hat_b, ys_hat_b,
            xskew_hat_b, yskew_hat_b, opacity_hat_b, base_hat_b, trim_hat_b,
            shade_hat_b, line_hat_b
        ) = fix_hat(data_gc.get('hat'), data_gc, lg)
        (other1, x_other1, y_other1, rotat_other1, xs_other1, ys_other1,
            xskew_other1, yskew_other1, opacity_other1, base_other1, trim_other1,
            shade_other1, line_other1
        ) = fix_other('acc_top', question_ears, data_gc, lg)
        (other2, x_other2, y_other2, rotat_other2, xs_other2, ys_other2,
            xskew_other2, yskew_other2, opacity_other2, base_other2, trim_other2,
            shade_other2, line_other2
        ) = fix_other('acc_middle1', question_ears, data_gc, lg)
        (other3, x_other3, y_other3, rotat_other3, xs_other3, ys_other3,
            xskew_other3, yskew_other3, opacity_other3, base_other3, trim_other3,
            shade_other3, line_other3
        ) = fix_other('acc_middle2', question_ears, data_gc, lg)
        (other4, x_other4, y_other4, rotat_other4, xs_other4, ys_other4,
            xskew_other4, yskew_other4, opacity_other4, base_other4, trim_other4,
            shade_other4, line_other4
        ) = fix_other('acc_bottom', question_ears, data_gc, lg)
        (glasses_f, x_glasses_f, y_glasses_f, rotat_glasses_f, xs_glasses_f,
            ys_glasses_f, xskew_glasses_f, yskew_glasses_f, opacity_glasses_f,
            base_glasses_f, trim_glasses_f, shade_glasses_f, line_glasses_f,
            glasses_b, x_glasses_b, y_glasses_b, rotat_glasses_b, xs_glasses_b,
            ys_glasses_b, xskew_glasses_b, yskew_glasses_b, opacity_glasses_b,
            base_glasses_b, trim_glasses_b, shade_glasses_b, line_glasses_b
        ) = fix_glasses(data_gc.get('glasses'), data_gc, lg)
        (face_acc_f, x_face_acc_f, y_face_acc_f, rotat_face_acc_f, xs_face_acc_f,
            ys_face_acc_f, xskew_face_acc_f, yskew_face_acc_f, opacity_face_acc_f,
            base_face_acc_f, trim_face_acc_f, shade_face_acc_f, line_face_acc_f
        ) = fix_face_acc('top', data_gc, question_blush, lg)
        (face_acc_b, x_face_acc_b, y_face_acc_b, rotat_face_acc_b, xs_face_acc_b,
            ys_face_acc_b, xskew_face_acc_b, yskew_face_acc_b, opacity_face_acc_b,
            base_face_acc_b, trim_face_acc_b, shade_face_acc_b, line_face_acc_b
        ) = fix_face_acc('middle', data_gc, question_blush, lg)
        (neck_f, x_neck_f, y_neck_f, rotat_neck_f, xs_neck_f, ys_neck_f,
            xskew_neck_f, yskew_neck_f, opacity_neck_f, base_neck_f, trim_neck_f,
            shade_neck_f, line_neck_f
        ) = fix_neck('1', data_gc, lg)
        (neck_b, x_neck_b, y_neck_b, rotat_neck_b, xs_neck_b, ys_neck_b,
            xskew_neck_b, yskew_neck_b, opacity_neck_b, base_neck_b, trim_neck_b,
            shade_neck_b, line_neck_b
        ) = fix_neck('2', data_gc, lg)
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("tête")} {e}")

    try: # Upper #
        (shirt, shirt_length, x_shirt_length, y_shirt_length, rotat_shirt_length,
            xs_shirt_length, ys_shirt_length, xskew_shirt_length,
            yskew_shirt_length, base_shirt, base_shirt_length, trim_shirt,
            trim_shirt_length, shade_shirt, shade_shirt_length, line_shirt,
            line_shirt_length, opacity_shirt, opacity_shirt_length
        ) = fix_shirt(data_gc.get('shirt'), data_gc, lg)
        (jacket, jacket_length, x_jacket_length, y_jacket_length,
            rotat_jacket_length, xs_jacket_length, ys_jacket_length,
            xskew_jacket_length, yskew_jacket_length, base_jacket,
            base_jacket_length, trim_jacket, trim_jacket_length, shade_jacket,
            shade_jacket_length, line_jacket, line_jacket_length, opacity_jacket,
            opacity_jacket_length
        ) = fix_jacket(data_gc.get('jacket'), data_gc, lg)
        (sleeves, base_sleeves, trim_sleeves, shade_sleeves, line_sleeves,
            opacity_sleeves
        ) = fix_sleeve('sleeves', data_gc, lg)
        (r_sleeve, base_r_sleeve, trim_r_sleeve, shade_r_sleeve, line_r_sleeve,
            opacity_r_sleeve
        ) = fix_sleeve('r_sleeve', data_gc, lg)
        (gloves, base_gloves, trim_gloves, shade_gloves, line_gloves, opacity_gloves
        ) = fix_glove('gloves', data_gc, lg)
        (r_glove, base_r_glove, trim_r_glove, shade_r_glove, line_r_glove,
            opacity_r_glove
        ) = fix_glove('r_glove', data_gc, lg)
        (wrists, x_wrists, y_wrists, rotat_wrists, xs_wrists, ys_wrists,
            xskew_wrists, yskew_wrists, base_wrists, trim_wrists, shade_wrists,
            line_wrists, opacity_wrists
        ) = fix_wrist('wrists', data_gc, lg)
        (r_wrist, x_r_wrist, y_r_wrist, rotat_r_wrist, xs_r_wrist, ys_r_wrist,
            xskew_r_wrist, yskew_r_wrist, base_r_wrist, trim_r_wrist, shade_r_wrist,
            line_r_wrist, opacity_r_wrist
        ) = fix_wrist('r_wrist', data_gc, lg)
        (shoulders, x_shoulders, y_shoulders, rotat_shoulders, xs_shoulders,
            ys_shoulders, xskew_shoulders, yskew_shoulders, base_shoulders,
            trim_shoulders, shade_shoulders, line_shoulders, opacity_shoulders
        ) = fix_shoulder('shoulders', data_gc, lg)
        (r_shoulder, x_r_shoulder, y_r_shoulder, rotat_r_shoulder, xs_r_shoulder,
            ys_r_shoulder, xskew_r_shoulder, yskew_r_shoulder, base_r_shoulder,
            trim_r_shoulder, shade_r_shoulder, line_r_shoulder, opacity_r_shoulder,
        ) = fix_shoulder('r_shoulder', data_gc, lg)
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("haut_du_corps")} {e}")

    try:  # Lower #
        (pants, base_pants, trim_pants, shade_pants, line_pants, opacity_pants
        ) = fix_pants('pants', data_gc, lg)
        (r_pants, base_r_pants, trim_r_pants, shade_r_pants, line_r_pants, opacity_r_pants
        ) = fix_pants('r_pants', data_gc, lg)
        socks, base_socks, trim_socks, shade_socks, line_socks, opacity_socks = fix_sock('socks', data_gc, lg)
        r_sock, base_r_sock, trim_r_sock, shade_r_sock, line_r_sock, opacity_r_sock = fix_sock('r_sock', data_gc, lg)
        (shoes, x_shoes, y_shoes, rotat_shoes, xs_shoes, ys_shoes, xskew_shoes,
            yskew_shoes, base_shoes, trim_shoes, shade_shoes, line_shoes,
            opacity_shoes
        ) = fix_shoe('shoes', data_gc, lg)
        (r_shoe, x_r_shoe, y_r_shoe, rotat_r_shoe, xs_r_shoe, ys_r_shoe,
            xskew_r_shoe, yskew_r_shoe, base_r_shoe, trim_r_shoe, shade_r_shoe,
            line_r_shoe, opacity_r_shoe
        ) = fix_shoe('r_shoe', data_gc, lg)
        (belt_skirt_f, x_belt_skirt_f, y_belt_skirt_f, rotat_belt_skirt_f,
            xs_belt_skirt_f, ys_belt_skirt_f, xskew_belt_skirt_f,
            yskew_belt_skirt_f, base_belt_skirt_f, trim_belt_skirt_f,
            shade_belt_skirt_f, line_belt_skirt_f, opacity_belt_skirt_f
        ) = fix_belt_skirt('front', data_gc, lg)
        (belt_skirt_b, x_belt_skirt_b, y_belt_skirt_b, rotat_belt_skirt_b,
            xs_belt_skirt_b, ys_belt_skirt_b, xskew_belt_skirt_b,
            yskew_belt_skirt_b, base_belt_skirt_b, trim_belt_skirt_b,
            shade_belt_skirt_b, line_belt_skirt_b, opacity_belt_skirt_b
        ) = fix_belt_skirt('behind', data_gc, lg)
        (thigh_acc, r_thigh_acc, x_thigh_acc, x_r_thigh_acc, y_thigh_acc,
            y_r_thigh_acc, rotat_thigh_acc, rotat_r_thigh_acc, xs_thigh_acc,
            xs_r_thigh_acc, ys_thigh_acc, ys_r_thigh_acc, xskew_thigh_acc,
            xskew_r_thigh_acc, yskew_thigh_acc, yskew_r_thigh_acc, base_thigh_acc,
            base_r_thigh_acc, trim_thigh_acc, trim_r_thigh_acc, shade_thigh_acc,
            shade_r_thigh_acc, line_thigh_acc, line_r_thigh_acc, opacity_thigh_acc,
            opacity_r_thigh_acc
        ) = fix_thigh_acc(lg)
        (feet_acc, x_feet_acc, y_feet_acc, rotat_feet_acc, xs_feet_acc, ys_feet_acc,
            xskew_feet_acc, yskew_feet_acc, base_feet_acc, trim_feet_acc,
            shade_feet_acc, line_feet_acc, opacity_feet_acc
        ) = fix_foot_acc('knees', data_gc, lg)
        (r_foot_acc, x_r_foot_acc, y_r_foot_acc, rotat_r_foot_acc, xs_r_foot_acc,
            ys_r_foot_acc, xskew_r_foot_acc, yskew_r_foot_acc, base_r_foot_acc,
            trim_r_foot_acc, shade_r_foot_acc, line_r_foot_acc, opacity_r_foot_acc
        ) = fix_foot_acc('r_knee', data_gc, lg)
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("bas_du_corps")} {e}")

    try:  # Extra #
        (l_prop, x_l_prop, y_l_prop, rotat_l_prop, xs_l_prop, ys_l_prop,
            opacity_l_prop, xskew_l_prop, yskew_l_prop, base_l_prop, trim_l_prop,
            shade_l_prop, line_l_prop
        ) = fix_props('left', data_gc, lg)
        (r_prop, x_r_prop, y_r_prop, rotat_r_prop, xs_r_prop, ys_r_prop,
            opacity_r_prop, xskew_r_prop, yskew_r_prop, base_r_prop, trim_r_prop,
            shade_r_prop, line_r_prop
        ) = fix_props('right', data_gc, lg)
        (cape_f, x_cape_f, y_cape_f, rotat_cape_f, xs_cape_f, ys_cape_f, xskew_cape_f, yskew_cape_f, opacity_cape_f,
            base_cape_f, trim_cape_f, shade_cape_f, line_cape_f, cape_b, x_cape_b, y_cape_b, rotat_cape_b, xs_cape_b, 
            ys_cape_b, xskew_cape_b, yskew_cape_b, opacity_cape_b, base_cape_b, trim_cape_b, shade_cape_b, line_cape_b
        ) = fix_cape(data_gc.get('cape'), data_gc, lg)
        (tail_f, x_tail_f, y_tail_f, rotat_tail_f, xs_tail_f, ys_tail_f, xskew_tail_f, yskew_tail_f, opacity_tail_f,
            base_tail_f, trim_tail_f, shade_tail_f, line_tail_f, tail_b, x_tail_b, y_tail_b, rotat_tail_b, xs_tail_b, 
            ys_tail_b, xskew_tail_b, yskew_tail_b, opacity_tail_b, base_tail_b, trim_tail_b, shade_tail_b, line_tail_b
        ) = fix_tail(data_gc.get('tail'), data_gc, lg)
        (wings1, x_wings1, y_wings1, rotat_wings1, xs_wings1, ys_wings1,
            opacity_wings1, xskew_wings1, yskew_wings1, base_wings1,
            trim_wings1, shade_wings1, line_wings1, r_wing1, x_r_wing1,
            y_r_wing1, rotat_r_wing1, xs_r_wing1, ys_r_wing1, opacity_r_wing1,
            xskew_r_wing1, yskew_r_wing1, base_r_wing1, trim_r_wing1,
            shade_r_wing1, line_r_wing1, wings2, x_wings2, y_wings2,
            rotat_wings2, xs_wings2, ys_wings2, opacity_wings2, xskew_wings2,
            yskew_wings2, base_wings2, trim_wings2, shade_wings2, line_wings2,
            r_wing2, x_r_wing2, y_r_wing2, rotat_r_wing2, xs_r_wing2,
            ys_r_wing2, opacity_r_wing2, xskew_r_wing2, yskew_r_wing2,
            base_r_wing2, trim_r_wing2, shade_r_wing2, line_r_wing2
        ) = fix_wings(data_gc, lg)
        (logoshirt, x_logoshirt, y_logoshirt, rotat_logoshirt, xs_logoshirt,
            ys_logoshirt, xskew_logoshirt, yskew_logoshirt, base_logoshirt
        ) = fix_logoshirt(data_gc.get('logoshirt'), data_gc, lg)
        (logohat, x_logohat, y_logohat, rotat_logohat, xs_logohat, ys_logohat,
            xskew_logohat, yskew_logohat, base_logohat
        ) = fix_logohat(data_gc, lg)
        opacity_loghat = opacity_logoshirt = '5'
        (face_acc3, x_face_acc3, y_face_acc3, rotat_face_acc3, xs_face_acc3,
            ys_face_acc3, xskew_face_acc3, yskew_face_acc3, opacity_face_acc3,
            base_face_acc3, trim_face_acc3, shade_face_acc3, line_face_acc3
        ) = fix_face_acc('bottom', data_gc, question_blush, lg)
        (face_acc4, x_face_acc4, y_face_acc4, rotat_face_acc4, xs_face_acc4,
            ys_face_acc4, xskew_face_acc4, yskew_face_acc4, opacity_face_acc4,
            base_face_acc4, trim_face_acc4, shade_face_acc4, line_face_acc4
        ) = fix_face_acc('0', data_gc, question_blush, lg)
        (fx1, x_FX1, y_FX1, rotat_FX1, xs_FX1, ys_FX1, opacity_FX1, xskew_FX1,
            yskew_FX1, base_FX1, trim_FX1, shade_FX1, line_FX1, fx2, x_FX2, y_FX2,
            rotat_FX2, xs_FX2, ys_FX2, opacity_FX2, xskew_FX2, yskew_FX2, base_FX2,
            trim_FX2, shade_FX2, line_FX2
        ) = fix_FXs('front', data_gc, lg)
        (fx3, x_FX3, y_FX3, rotat_FX3, xs_FX3, ys_FX3, opacity_FX3, xskew_FX3,
            yskew_FX3, base_FX3, trim_FX3, shade_FX3, line_FX3, fx4, x_FX4, y_FX4,
            rotat_FX4, xs_FX4, ys_FX4, opacity_FX4, xskew_FX4, yskew_FX4, base_FX4,
            trim_FX4, shade_FX4, line_FX4
        ) = fix_FXs('behind', data_gc, lg)
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("extra")} {e}")

    liste_elements = [name, creator, birthdate, age, pronouns, profil, icon,
        nombre, xs_height, height, headshape, ears, x_ears, y_ears, rotat_ears,
        xs_ears, ys_ears, tint, shadow, x_shadow, y_shadow, rotat_shadow,
        xs_shadow, ys_shadow, opacity_shadow, ani_blink, ani_front_hair,
        ani_back_hair, ani_cape_tail, ani_wings, skin_display, face_layer,
        hand_layer, feet_layer, color_opacity, line_opacity, all_opacity,
        pose_layer, pose, l_hand, r_hand, x_l_hand, y_l_hand, rotat_l_hand,
        xs_l_hand, ys_l_hand, x_r_hand, y_r_hand, rotat_r_hand, xs_r_hand,
        ys_r_hand, x_l_forearm, y_l_forearm, rotat_l_forearm, xs_l_forearm,
        ys_l_forearm, x_r_forearm, y_r_forearm, rotat_r_forearm, xs_r_forearm,
        ys_r_forearm, x_l_arm, y_l_arm, rotat_l_arm, xs_l_arm, ys_l_arm,
        x_r_arm, y_r_arm, rotat_r_arm, xs_r_arm, ys_r_arm, x_l_thigh, y_l_thigh,
        rotat_l_thigh, xs_l_thigh, ys_l_thigh, x_r_thigh, y_r_thigh,
        rotat_r_thigh, xs_r_thigh, ys_r_thigh, x_l_calf, y_l_calf, rotat_l_calf,
        xs_l_calf, ys_l_calf, x_r_calf, y_r_calf, rotat_r_calf, xs_r_calf,
        ys_r_calf, x_head, y_head, rotat_head, xs_head, ys_head, x_torso,
        y_torso, rotat_torso, xs_torso, ys_torso, rear_hair, front_hair,
        side_hair, r_side_hair, hair_tip, back_hair, ponytail, r_ponytail,
        rear_highlight, front_highlight, x_rear_hair, y_rear_hair,
        rotat_rear_hair, xs_rear_hair, ys_rear_hair, opacity_rear_hair,
        x_front_hair, y_front_hair, rotat_front_hair, xs_front_hair,
        ys_front_hair, opacity_front_hair, x_side_hair, y_side_hair,
        rotat_side_hair, xs_side_hair, ys_side_hair, opacity_side_hair,
        x_r_side_hair, y_r_side_hair, rotat_r_side_hair, xs_r_side_hair,
        ys_r_side_hair, opacity_r_side_hair, x_hair_tip, y_hair_tip,
        rotat_hair_tip, xs_hair_tip, ys_hair_tip, opacity_hair_tip, x_back_hair,
        y_back_hair, rotat_back_hair, xs_back_hair, ys_back_hair,
        opacity_back_hair, x_ponytail, y_ponytail, rotat_ponytail, xs_ponytail,
        ys_ponytail, opacity_ponytail, x_r_ponytail, y_r_ponytail,
        rotat_r_ponytail, xs_r_ponytail, ys_r_ponytail, opacity_r_ponytail,
        x_rear_highlight, y_rear_highlight, rotat_rear_highlight,
        xs_rear_highlight, ys_rear_highlight, x_front_highlight,
        y_front_highlight, rotat_front_highlight, xs_front_highlight,
        ys_front_highlight, eyes, r_eye, iris, r_iris, pupils, r_pupil,
        eyes_high, r_eye_high, eyebrows, r_eyebrow, mouth, nose,
        x_eyes, y_eyes, rotat_eyes, xs_eyes, ys_eyes, opacity_eyes, x_r_eye,
        y_r_eye, rotat_r_eye, xs_r_eye, ys_r_eye, opacity_r_eye, x_iris, y_iris,
        rotat_iris, xs_iris, ys_iris, opacity_iris, x_r_iris, y_r_iris, rotat_r_iris,
        xs_r_iris, ys_r_iris, opacity_r_iris, x_pupils, y_pupils, rotat_pupils, 
        xs_pupils, ys_pupils, x_r_pupil, y_r_pupil, rotat_r_pupil, xs_r_pupil, 
        ys_r_pupil, x_eyes_high, y_eyes_high, rotat_eyes_high, xs_eyes_high, 
        ys_eyes_high, x_r_eye_high, y_r_eye_high, rotat_r_eye_high, xs_r_eye_high,
        ys_r_eye_high, x_eyebrows, y_eyebrows, rotat_eyebrows, xs_eyebrows, 
        ys_eyebrows, x_r_eyebrow, y_r_eyebrow, rotat_r_eyebrow, xs_r_eyebrow, 
        ys_r_eyebrow, x_mouth, y_mouth, rotat_mouth, xs_mouth, ys_mouth, 
        opacity_mouth, x_nose, y_nose, rotat_nose, xs_nose, ys_nose, hat_f, hat_b, 
        other1, other2, other3, other4, glasses_f, glasses_b, face_acc_f, face_acc_b, 
        neck_f, neck_b, x_hat_f, y_hat_f, rotat_hat_f, xs_hat_f, ys_hat_f, 
        opacity_hat_f, x_hat_b, y_hat_b, rotat_hat_b, xs_hat_b, ys_hat_b, 
        opacity_hat_b, x_other1, y_other1, rotat_other1, xs_other1, ys_other1, 
        opacity_other1, x_other2, y_other2, rotat_other2, xs_other2, ys_other2, 
        opacity_other2, x_other3, y_other3, rotat_other3, xs_other3, ys_other3, 
        opacity_other3, x_other4, y_other4, rotat_other4, xs_other4, ys_other4, 
        opacity_other4, x_glasses_f, y_glasses_f, rotat_glasses_f, xs_glasses_f, 
        ys_glasses_f, opacity_glasses_f, x_glasses_b, y_glasses_b, rotat_glasses_b, 
        xs_glasses_b, ys_glasses_b, opacity_glasses_b, x_face_acc_f, y_face_acc_f, 
        rotat_face_acc_f, xs_face_acc_f, ys_face_acc_f, opacity_face_acc_f, 
        x_face_acc_b, y_face_acc_b, rotat_face_acc_b, xs_face_acc_b, ys_face_acc_b, 
        opacity_face_acc_b, x_neck_f, y_neck_f, rotat_neck_f, xs_neck_f, ys_neck_f, 
        opacity_neck_f, x_neck_b, y_neck_b, rotat_neck_b, xs_neck_b, ys_neck_b, 
        opacity_neck_b, shirt, shirt_length, jacket, jacket_length, sleeves, 
        r_sleeve, gloves, r_glove, wrists, r_wrist, shoulders, r_shoulder, 
        opacity_shirt, opacity_jacket, x_shirt_length, y_shirt_length, 
        rotat_shirt_length, xs_shirt_length, ys_shirt_length, opacity_shirt_length, 
        x_jacket_length, y_jacket_length, rotat_jacket_length, xs_jacket_length,
        ys_jacket_length, opacity_jacket_length, opacity_sleeves,
        opacity_r_sleeve, opacity_gloves, opacity_r_glove, x_wrists, y_wrists,
        rotat_wrists, xs_wrists, ys_wrists, opacity_wrists, x_r_wrist,
        y_r_wrist, rotat_r_wrist, xs_r_wrist, ys_r_wrist, opacity_r_wrist,
        x_shoulders, y_shoulders, rotat_shoulders, xs_shoulders, ys_shoulders,
        opacity_shoulders, x_r_shoulder, y_r_shoulder, rotat_r_shoulder,
        xs_r_shoulder, ys_r_shoulder, opacity_r_shoulder, pants, r_pants, socks,
        r_sock, shoes, r_shoe, belt_skirt_f, belt_skirt_b, thigh_acc,
        r_thigh_acc, feet_acc, r_foot_acc, opacity_pants, opacity_r_pants,
        opacity_socks, opacity_r_sock, x_shoes, y_shoes, rotat_shoes, xs_shoes,
        ys_shoes, opacity_shoes, x_r_shoe, y_r_shoe, rotat_r_shoe, xs_r_shoe,
        ys_r_shoe, opacity_r_shoe, x_belt_skirt_f, y_belt_skirt_f,
        rotat_belt_skirt_f, xs_belt_skirt_f, ys_belt_skirt_f,
        opacity_belt_skirt_f, x_belt_skirt_b, y_belt_skirt_b,
        rotat_belt_skirt_b, xs_belt_skirt_b, ys_belt_skirt_b,
        opacity_belt_skirt_b, x_thigh_acc, y_thigh_acc, rotat_thigh_acc,
        xs_thigh_acc, ys_thigh_acc, opacity_thigh_acc, x_r_thigh_acc,
        y_r_thigh_acc, rotat_r_thigh_acc, xs_r_thigh_acc, ys_r_thigh_acc,
        opacity_r_thigh_acc, x_feet_acc, y_feet_acc, rotat_feet_acc,
        xs_feet_acc, ys_feet_acc, opacity_feet_acc, x_r_foot_acc, y_r_foot_acc,
        rotat_r_foot_acc, xs_r_foot_acc, ys_r_foot_acc, opacity_r_foot_acc,
        l_prop, r_prop, cape_f, cape_b, tail_f, tail_b, wings1, r_wing1, wings2,
        r_wing2, logoshirt, logohat, x_l_prop, y_l_prop, rotat_l_prop,
        xs_l_prop, ys_l_prop, opacity_l_prop, x_r_prop, y_r_prop, rotat_r_prop,
        xs_r_prop, ys_r_prop, opacity_r_prop, x_cape_f, y_cape_f, rotat_cape_f,
        xs_cape_f, ys_cape_f, opacity_cape_f, x_cape_b, y_cape_b, rotat_cape_b,
        xs_cape_b, ys_cape_b, opacity_cape_b, x_tail_f, y_tail_f, rotat_tail_f,
        xs_tail_f, ys_tail_f, opacity_tail_f, x_tail_b, y_tail_b, rotat_tail_b,
        xs_tail_b, ys_tail_b, opacity_tail_b, x_wings1, y_wings1, rotat_wings1,
        xs_wings1, ys_wings1, opacity_wings1, x_r_wing1, y_r_wing1,
        rotat_r_wing1, xs_r_wing1, ys_r_wing1, opacity_r_wing1, x_wings2,
        y_wings2, rotat_wings2, xs_wings2, ys_wings2, opacity_wings2, x_r_wing2,
        y_r_wing2, rotat_r_wing2, xs_r_wing2, ys_r_wing2, opacity_r_wing2,
        x_logoshirt, y_logoshirt, rotat_logoshirt, xs_logoshirt, ys_logoshirt,
        opacity_logoshirt, x_logohat, y_logohat, rotat_logohat, xs_logohat,
        ys_logohat, opacity_loghat, face_acc3, face_acc4, fx1, fx2, fx3, fx4,
        x_face_acc3, y_face_acc3, rotat_face_acc3, xs_face_acc3, ys_face_acc3,
        opacity_face_acc3, x_face_acc4, y_face_acc4, rotat_face_acc4,
        xs_face_acc4, ys_face_acc4, opacity_face_acc4, x_FX1, y_FX1, rotat_FX1,
        xs_FX1, ys_FX1, opacity_FX1, x_FX2, y_FX2, rotat_FX2, xs_FX2, ys_FX2,
        opacity_FX2, x_FX3, y_FX3, rotat_FX3, xs_FX3, ys_FX3, opacity_FX3,
        x_FX4, y_FX4, rotat_FX4, xs_FX4, ys_FX4, opacity_FX4, xskew_shadow,
        yskew_shadow, xskew_ears, yskew_ears, xskew_shoulders, yskew_shoulders,
        xskew_r_shoulder, yskew_r_shoulder, xskew_l_forearm, yskew_l_forearm,
        xskew_r_forearm, yskew_r_forearm, xskew_l_arm, yskew_l_arm,
        xskew_r_arm, yskew_r_arm, xskew_l_thigh, yskew_l_thigh, xskew_r_thigh,
        yskew_r_thigh, xskew_l_calf, yskew_l_calf, xskew_r_calf, yskew_r_calf,
        xskew_head, yskew_head, xskew_torso, yskew_torso, xskew_rear_hair,
        yskew_rear_hair, xskew_front_hair, yskew_front_hair, xskew_side_hair,
        yskew_side_hair, xskew_r_side_hair, yskew_r_side_hair, xskew_hair_tip,
        yskew_hair_tip, xskew_back_hair, yskew_back_hair, xskew_ponytail,
        yskew_ponytail, xskew_r_ponytail, yskew_r_ponytail,
        xskew_rear_highlight, yskew_rear_highlight, xskew_front_highlight,
        yskew_front_highlight, xskew_eyes, yskew_eyes, xskew_r_eye,
        yskew_r_eye, xskew_iris, yskew_iris, xskew_r_iris, yskew_r_iris,
        xskew_pupils, yskew_pupils, xskew_r_pupil, yskew_r_pupil,
        xskew_eyes_high, yskew_eyes_high, xskew_r_eye_high, yskew_r_eye_high,
        xskew_eyebrows, yskew_eyebrows, xskew_r_eyebrow, yskew_r_eyebrow,
        xskew_mouth, yskew_mouth, xskew_nose, yskew_nose, xskew_hat_f,
        yskew_hat_f, xskew_hat_b, yskew_hat_b, xskew_other1, yskew_other1,
        xskew_other2, yskew_other2, xskew_other3, yskew_other3, xskew_other4,
        yskew_other4, xskew_glasses_f, yskew_glasses_f, xskew_glasses_b,
        yskew_glasses_b, xskew_face_acc_f, yskew_face_acc_f, xskew_face_acc_b,
        yskew_face_acc_b, xskew_neck_f, yskew_neck_f, xskew_neck_b,
        yskew_neck_b, xskew_shirt_length, yskew_shirt_length, xskew_jacket_length, 
        yskew_jacket_length, xskew_wrists, yskew_wrists,
        xskew_r_wrist, yskew_r_wrist, xskew_shoes, yskew_shoes, xskew_r_shoe,
        yskew_r_shoe, xskew_belt_skirt_f, yskew_belt_skirt_f,
        xskew_belt_skirt_b, yskew_belt_skirt_b, xskew_thigh_acc,
        yskew_thigh_acc, xskew_r_thigh_acc, yskew_r_thigh_acc, xskew_feet_acc,
        yskew_feet_acc, xskew_r_foot_acc, yskew_r_foot_acc, xskew_l_prop,
        yskew_l_prop, xskew_r_prop, yskew_r_prop, xskew_cape_f, yskew_cape_f,
        xskew_cape_b, yskew_cape_b, xskew_tail_f, yskew_tail_f, xskew_tail_b,
        yskew_tail_b, xskew_wings1, yskew_wings1, xskew_r_wing1,
        yskew_r_wing1, xskew_wings2, yskew_wings2, xskew_r_wing2,
        yskew_r_wing2, xskew_logoshirt, yskew_logoshirt, xskew_logohat,
        yskew_logohat, xskew_face_acc3, yskew_face_acc3, xskew_face_acc4,
        yskew_face_acc4, xskew_FX1, yskew_FX1, xskew_FX2, yskew_FX2, xskew_FX3,
        yskew_FX3, xskew_FX4, yskew_FX4, base_skin, trim_skin, line_skin, 
        base_shadow, base_tint, base_rear_hair, trim_rear_hair, shade_rear_hair,
        line_rear_hair, base_front_hair, trim_front_hair, shade_front_hair,
        line_front_hair, base_side_hair, trim_side_hair, shade_side_hair,
        line_side_hair, base_r_side_hair, trim_r_side_hair, shade_r_side_hair,
        line_r_side_hair, base_hair_tip, trim_hair_tip, shade_hair_tip,
        line_hair_tip, base_back_hair, trim_back_hair, shade_back_hair,
        line_back_hair, base_ponytail, trim_ponytail, shade_ponytail,
        line_ponytail, base_r_ponytail, trim_r_ponytail, shade_r_ponytail,
        line_r_ponytail, base_rear_highlight, base_front_highlight, acc_color, 
        acc_color, acc_color, acc_color, acc_color, base_eyes, trim_eyes, 
        line_eyes, scelera_eyes, base_r_eye, trim_r_eye, line_r_eye, scelera_r_eye, 
        base_iris, trim_iris, shade_iris, line_iris, base_r_iris, trim_r_iris, 
        shade_r_iris, line_r_iris, base_pupils, line_pupils, base_r_pupil, 
        line_r_pupil, base_eyes_high, base_r_eye_high, base_eyebrows, line_eyebrows, 
        base_r_eyebrow, line_r_eyebrow, base_nose, line_nose, base_mouth, trim_mouth,
        shade_mouth, line_mouth, base_hat_f, trim_hat_f, shade_hat_f,
        line_hat_f, base_hat_b, trim_hat_b, shade_hat_b, line_hat_b,
        base_other1, trim_other1, shade_other1, line_other1, base_other2,
        trim_other2, shade_other2, line_other2, base_other3, trim_other3,
        shade_other3, line_other3, base_other4, trim_other4, shade_other4,
        line_other4, base_glasses_f, trim_glasses_f, shade_glasses_f,
        line_glasses_f, base_glasses_b, trim_glasses_b, shade_glasses_b,
        line_glasses_b, base_face_acc_f, trim_face_acc_f, shade_face_acc_f,
        line_face_acc_f, base_face_acc_b, trim_face_acc_b, shade_face_acc_b,
        line_face_acc_b, base_neck_f, trim_neck_f, shade_neck_f, line_neck_f,
        base_neck_b, trim_neck_b, shade_neck_b, line_neck_b, base_shirt,
        trim_shirt, shade_shirt, line_shirt, base_shirt_length,
        trim_shirt_length, shade_shirt_length, line_shirt_length,
        base_jacket, trim_jacket, shade_jacket, line_jacket, base_jacket_length,
        trim_jacket_length, shade_jacket_length, line_jacket_length, base_sleeves,
        trim_sleeves, shade_sleeves, line_sleeves, base_r_sleeve, trim_r_sleeve,
        shade_r_sleeve, line_r_sleeve, base_gloves, trim_gloves, shade_gloves,
        line_gloves, base_r_glove, trim_r_glove, shade_r_glove, line_r_glove,
        base_wrists, trim_wrists, shade_wrists, line_wrists, base_r_wrist,
        trim_r_wrist, shade_r_wrist, line_r_wrist, base_shoulders,
        trim_shoulders, shade_shoulders, line_shoulders, base_r_shoulder,
        trim_r_shoulder, shade_r_shoulder, line_r_shoulder, base_pants,
        trim_pants, shade_pants, line_pants, base_r_pants, trim_r_pants,
        shade_r_pants, line_r_pants, base_socks, trim_socks, shade_socks,
        line_socks, base_r_sock, trim_r_sock, shade_r_sock, line_r_sock,
        base_shoes, trim_shoes, shade_shoes, line_shoes, base_r_shoe,
        trim_r_shoe, shade_r_shoe, line_r_shoe, base_belt_skirt_f,
        trim_belt_skirt_f, shade_belt_skirt_f, line_belt_skirt_f,
        base_belt_skirt_b, trim_belt_skirt_b, shade_belt_skirt_b,
        line_belt_skirt_b, base_thigh_acc, trim_thigh_acc, shade_thigh_acc,
        line_thigh_acc, base_r_thigh_acc, trim_r_thigh_acc, shade_r_thigh_acc,
        line_r_thigh_acc, base_feet_acc, trim_feet_acc, shade_feet_acc,
        line_feet_acc, base_r_foot_acc, trim_r_foot_acc, shade_r_foot_acc,
        line_r_foot_acc, base_l_prop, trim_l_prop, shade_l_prop, line_l_prop,
        base_r_prop, trim_r_prop, shade_r_prop, line_r_prop, base_cape_f,
        trim_cape_f, shade_cape_f, line_cape_f, base_cape_b, trim_cape_b,
        shade_cape_b, line_cape_b, base_tail_f, trim_tail_f, shade_tail_f, 
        line_tail_f, base_tail_b, trim_tail_b, shade_tail_b, line_tail_b,
        base_wings1, trim_wings1, shade_wings1, line_wings1, base_r_wing1,
        trim_r_wing1, shade_r_wing1, line_r_wing1, base_wings2, trim_wings2,
        shade_wings2, line_wings2, base_r_wing2, trim_r_wing2, shade_r_wing2,
        line_r_wing2, base_logoshirt, base_logohat, base_face_acc3,
        trim_face_acc3, shade_face_acc3, line_face_acc3, base_face_acc4,
        trim_face_acc4, shade_face_acc4, line_face_acc4, base_FX1, trim_FX1,
        shade_FX1, line_FX1, base_FX2, trim_FX2, shade_FX2, line_FX2, base_FX3,
        trim_FX3, shade_FX3, line_FX3, base_FX4, trim_FX4, shade_FX4, line_FX4,
        acc_color, acc_color, acc_color, r_ear, x_r_ear, y_r_ear, rotat_r_ear,
        xs_r_ear, ys_r_ear, xskew_r_ear, yskew_r_ear, opacity_ears,
        opacity_r_ear, base_ears, trim_ears, shade_ears, line_ears, base_r_ear,
        trim_r_ear, shade_r_ear, line_r_ear]

    try:
        data_final = "|".join(str(e) for e in liste_elements) # Chaque valeur doit être un string
        code_pose = custom_pose(data_gc.get('pose'), questions_corps, data_gc, lg)
        message = create_message(data_gc, lg)
        return data_final, code_pose, message
    except Exception as e:
        raise Exception(f"{lb.get(lg).get("gc_to_gl2")} {e}")    
    
