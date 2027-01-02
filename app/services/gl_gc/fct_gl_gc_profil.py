### ----------------------------------------------------------------------- ###
                ### Importation de fonction et de dictionnaires ###
### ----------------------------------------------------------------------- ###

from app.services import erreur_fct, DONNEE_GL, DICO_FAV_CHARACTER_NAME

### ----------------------------------------------------------------------- ###
                      ### Fonction de transcription ###
### ----------------------------------------------------------------------- ###

def fix_profil(data_gl: dict, lg: str) -> tuple:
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
    birthday = ""
    age = ""

    relation = DONNEE_GL.get(lg, {}).get("relation", {}).get(str(data_gl.get("prelat", "")))
    if lg in list_g and data_gl.get("prelat", "") in [1, 6, 11, 16, 28, 29, 30, 33]:
        relation = relation.get(str(data_gl.get("pgend")))

    profil = f"{DONNEE_GL.get(lg).get("1", "")}{relation}."
    
    creator = ""
    fav_color = ""
    fav_food = ""
    location = ""

    personnality = DONNEE_GL.get(lg, {}).get("personnality", {}).get(str(data_gl.get("ptrait", "")))
    if (lg in list_g and data_gl.get("ptrait", "") in 
        [1, 5, 6, 7, 8, 9, 10, 12, 13, 14, 15, 18, 19, 20, 21, 22, 23, 24, 
            25, 26, 27, 28, 30, 31, 32]):
        personnality = personnality.get(str(data_gl.get("pgend")))

    job = DONNEE_GL.get(lg, {}).get("job", {}).get(str(data_gl.get("pjob", "")))
    if (lg in list_g and data_gl.get("pjob", "") in 
        [1, 2, 4, 7, 8, 10, 13, 14, 15, 17, 18, 19, 21, 22, 23, 25, 26, 30, 32, 33]):
        job = job.get(str(data_gl.get("pgend")))

    club = fav_title = 1

    fav_character = 263
    for n in DICO_FAV_CHARACTER_NAME:
        if (isinstance(n, frozenset) and name in n) or name == n:
            fav_character = str(DICO_FAV_CHARACTER_NAME[n])
            break

    try:
        return (
            name, birthday, age, profil, creator, fav_color, fav_food, location, 
            personnality, job, fav_character, club, fav_title
        )
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_profil, e))
