### ----------------------------------------------------------------------- ###
                ### Importation de fonction et dictionnaires ###
### ----------------------------------------------------------------------- ###

from app.services import erreur_fct, DONNEE_GL, gl_gc, DICO_FAV_CHARACTER_NAME

### ----------------------------------------------------------------------- ###
                      ### Fonction de transcription ###
### ----------------------------------------------------------------------- ###

def fix_profil(data_gl: dict, formulaire: dict, lg: str) -> tuple:
    """
    Transcrit le profil GL dans GC/GP.
    Args:
        data_gl: dictionnaire des données du peronnage.
        formulaire: réponse aux questions sur le site.
        lg: langue du siteweb.
    Returns:
        tuple: caractéristiques du profil GC/GP.
    """
    list_g = ["fr"]

    name = data_gl.get("pname", "")[1:-1]
    birthday = formulaire.get("birthday", "")
    age = formulaire.get("age", "")
    quote = formulaire.get("quote", "")

    relation = DONNEE_GL.get(lg, {}).get("relation", {}).get(str(data_gl.get("prelat", "")))
    if lg in list_g and data_gl.get("prelat", "") in [1, 6, 11, 16, 28, 29, 30, 33]:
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
        profil += f" {DONNEE_GL.get(lg).get("5")} {dico_rarete.get(rarete)}." 
    
    creator = formulaire.get("creator", "")
    fav_color = formulaire.get("favcolor", "")
    fav_food = formulaire.get("favfood", "")
    location = formulaire.get("location", "")

    personnality = DONNEE_GL.get(lg, {}).get("personnality", {}).get(str(data_gl.get("ptrait", "")))
    if (lg in list_g and data_gl.get("ptrait", "") in 
        [1, 5, 6, 7, 8, 9, 10, 12, 13, 14, 15, 18, 19, 20, 21, 22, 23, 24, 
            25, 26, 27, 28, 30, 31, 32]):
        personnality = personnality.get(str(data_gl.get("pgend")))

    job = DONNEE_GL.get(lg, {}).get("job", {}).get(str(data_gl.get("pjob", "")))
    if (lg in list_g and data_gl.get("pjob", "") in 
        [1, 2, 4, 7, 8, 10, 13, 14, 15, 17, 18, 19, 21, 22, 23, 25, 26, 30, 32, 33]):
        job = job.get(str(data_gl.get("pgend")))

    club = formulaire.get("element")

    if club not in ["Neutre", "Inconnu", ""]:
        profil += f" {DONNEE_GL.get(lg).get("6", "")} {club}."
    else:
        a = gl_gc.get("fr", {})
        data_club = {
            (a.get("e1")): "2", (a.get("e2")): "3", (a.get("e3")): "4", (a.get("e4")): "5", (a.get("e5")): "6" 
        }
        club = data_club.get(club)
    
    dico_fav_character = {
        "2": "1", "3": "37", "4": "73", "5": "109", "6": "145"
    }
    
    fav_character = dico_fav_character.get(club)
    
    for n in DICO_FAV_CHARACTER_NAME:
        if (isinstance(n, frozenset) and name in n) or name == n:
            fav_character = str(DICO_FAV_CHARACTER_NAME[n])
            break

    fav_title = club

    try:
        return (
            name, birthday, age, profil, creator, fav_color, fav_food, location, 
            personnality, job, fav_character, club, fav_title
        )
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_profil, e))
