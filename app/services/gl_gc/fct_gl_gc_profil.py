### ----------------------------------------------------------------------- ###
                ### Importations de module interne  ###
### ----------------------------------------------------------------------- ###
from app.services.json import la, donne_gl, gl_gc

### ----------------------------------------------------------------------- ###
                      ### Fonction de transcription ###
### ----------------------------------------------------------------------- ###

def fix_profil(data_gl: dict, formulaire: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire le profil GL dans GC.
    Args: 
        data_gl: dictionnaire des données du peronnage.
        formulaire, réponse aux questions sur le site.
        lg, langue du siteweb.
    Return: caractéristiques du profil.
    """
    name = data_gl.get("pname", "")
    birthday = formulaire.get("birthday", "")
    age = formulaire.get("age", "")
    quote = formulaire.get("quote", "")

    relation = donne_gl.get(lg).get("relation").get(str(data_gl.get("prelat", "")))
    if lg == "fr" and data_gl.get("prelat", "") in [1, 11, 16, 28, 29, 30, 33]:
        relation = relation.get(str(data_gl.get("pgend")))

    if quote == "" and relation == "":
        profil = ""
    elif quote == "":
        profil = f"Relationship: {relation}."
    elif relation == "":
        if quote[-1] == ".":
            profil = f"Short quote: {quote}"
        else:
            profil = f"Short quote: {quote}."    
    else:
        profil = f"Relationship: {relation}. Short quote: {quote}"

    rarete = formulaire.get("rarity", "")
    dico_rarete = {
        "1": "50%", "2": "20%", "3": "12%", "4": "8%", "5": "5%", "6": "3%", 
        "7": "1,5%", "8": "0,5%"
    }
    if rarete != "":
        profil += f"Rareté: {dico_rarete.get(rarete)}" 
    
    creator = formulaire.get("creator", "")
    fav_color = formulaire.get("fav_color", "")
    fav_food = formulaire.get("fav_food", "")
    location = formulaire.get("location", "")

    personnality = donne_gl.get(lg).get("personnality").get(data_gl.get("ptrait", ""))
    if (lg == "fr" and data_gl.get("ptrait", "") in 
        [1, 5, 6, 7, 8, 9, 10, 12, 13, 14, 15, 18, 19, 20, 21, 22, 23, 24, 
            25, 26, 27, 28, 30, 31, 32]):
        personnality = personnality.get(str(data_gl.get("pgend")))

    job = donne_gl.get(lg).get("job").get(data_gl.get("pjob", ""))
    if (lg == "fr" and data_gl.get("pjob", "") in 
        [1, 2, 4, 7, 8, 10, 13, 14, 15, 17, 18, 19, 21, 22, 23, 25, 26, 30, 32, 33]):
        job = job.get(str(data_gl.get("pgend")))

    club = formulaire.get("element")

    if int(club) in [gl_gc.get(lg).get("e6"), gl_gc.get(lg).get("e7")] :
        profil += f"Club favori: {club}."
    else:
        a = gl_gc.get(lg)
        data_club = {
            a.get("e1"): "2", a.get("e2"): "3", a.get("e3"): "4", a.get("e4"): "5", a.get("e5"): "6" 
        }
        club = data_club.get(club)
    
    dico_fav_character = {
        "1": "1", "2": "37", "3": "73", "4": "109", "5": "145"
    }
    fav_character = dico_fav_character.get(club)

    fav_title = club

    try:
        return (
            name, birthday, age, profil, creator, fav_color, fav_food, location, 
            personnality, job, fav_character, club, fav_title
        )
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_profil")} {e}")

