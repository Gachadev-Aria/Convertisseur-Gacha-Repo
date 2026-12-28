### ----------------------------------------------------------------------- ###
                        ### Importations de modules ###
### ----------------------------------------------------------------------- ###

    # Importation de fonction et dictionnaire
from app.services import erreur_fct, DONNEE_GL

    # Importation d'un module externe
from random import choice

### ----------------------------------------------------------------------- ###
                      ### Fonction de transcription ###
### ----------------------------------------------------------------------- ###

def fix_profil(data_gl: dict, formulaire: dict, lg: str) -> tuple:
    """
    Transcrit le profil GL dans GL2.
    Args:
        data_gl: dictionnaire des données du personnage.
        formulaire: réponse aux questions sur le site web.
        lg: langue du siteweb.
    Returns:
        tuple: caractéristiques du profil.
    """
    name = data_gl.get("pname", "")
    birthdate = formulaire.get("birthday", "")
    age = formulaire.get("age", "")
    quote = formulaire.get("quote", "")
    creator = formulaire.get("creator", "")
    fav_color = formulaire.get("favcolor", "")
    fav_food = formulaire.get("favfood", "")
    location = formulaire.get("location", "")
    hobby = formulaire.get("hobby", "")
    goal = formulaire.get("goal", "")
    club = formulaire.get("element")
    pronouns = formulaire.get("pronouns")

    relation = DONNEE_GL.get(lg, {}).get("relation", {}).get(str(data_gl.get("prelat", "")))
    if lg == "fr" and data_gl.get("prelat", "") in [1, 6, 11, 16, 28, 29, 30, 33]:
        relation = relation.get(str(data_gl.get("pgend")))
    if quote == "" and relation == "":
        profil = ""
    elif quote == "":
        profil = f"{DONNEE_GL.get(lg).get("1", "")}{relation}."
    elif relation == "":
        if quote[-1] in [".", "?", "!"]:
            profil = f"{DONNEE_GL.get(lg).get("4", "")}{quote}"
        else:
            profil = f"{DONNEE_GL.get(lg).get("4", "")}{quote}."    
    else:
        if quote[-1] in [".", "?", "!"]:
            profil = f"{DONNEE_GL.get(lg).get("1", "")}{relation}. {DONNEE_GL.get(lg).get("4", "")}{quote}"
        else:
            profil = f"{DONNEE_GL.get(lg).get("1", "")}{relation}. {DONNEE_GL.get(lg).get("4", "")}{quote}."

    rarete = formulaire.get("rarete", "")
    dico_rarete = {
        "1": "50%", "2": "20%", "3": "12%", "4": "8%", "5": "5%", "6": "3%", 
        "7": "1,5%", "8": "0,5%"
    }
    if rarete != "":
        profil += f" {DONNEE_GL.get(lg).get("5")}{dico_rarete.get(rarete)}." 

    personnality = DONNEE_GL.get(lg, {}).get("personnality", {}).get(str(data_gl.get("ptrait", "")))
    if (lg == "fr" and data_gl.get("ptrait", "") in 
        [1, 5, 6, 7, 8, 9, 10, 12, 13, 14, 15, 18, 19, 20, 21, 22, 23, 24, 
            25, 26, 27, 28, 30, 31, 32]):
        personnality = personnality.get(str(data_gl.get("pgend")))

    job = DONNEE_GL.get(lg, {}).get("job", {}).get(str(data_gl.get("pjob", "")))
    if (lg == "fr" and data_gl.get("pjob", "") in 
        [1, 2, 4, 7, 8, 10, 13, 14, 15, 17, 18, 19, 21, 22, 23, 25, 26, 30, 32, 33]):
        job = job.get(str(data_gl.get("pgend")))
    profil += f" {DONNEE_GL.get(lg).get("3")}{job}."

    if club != "":
        profil += f" {DONNEE_GL.get(lg).get("6", "")}{club}."
    if fav_color != "":
        profil += f" {DONNEE_GL.get(lg).get("7", "")}{fav_color}."
    if fav_food != "":
        profil += f" {DONNEE_GL.get(lg).get("8", "")}{fav_food}."
    if location != "":
        profil += f" {DONNEE_GL.get(lg).get("9", "")}{location}."
    if hobby != "":
        profil += f" {DONNEE_GL.get(lg).get("10", "")}{hobby}."
    if goal != "":
        profil += f" {DONNEE_GL.get(lg).get("11", "")}{goal}."

    dico_icon = {
        1: choice(["2", "13", "14", "15", "17"]), 2: choice(["20", "21", "22"])
    }
    icon = dico_icon.get(data_gl.get("pgend"))

    try:
        return name, birthdate, age, profil, creator, pronouns, icon
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_profil, e))