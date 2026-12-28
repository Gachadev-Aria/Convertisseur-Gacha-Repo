### ----------------------------------------------------------------------- ###
                        ### Importation de fonction ###
### ----------------------------------------------------------------------- ###

from app.services import erreur_fct

### ----------------------------------------------------------------------- ###
                      ### Fonction de transcription ###
### ----------------------------------------------------------------------- ###

def fix_profil(data_gc: dict, formulaire: dict, lg: str) -> tuple:
    """
    Récupére les éléments du profil pour GN.
    Args:
        data_gc: dictionnaire des données du peronnage.
        formulaire: réponse aux questions sur le site.
        lg: langue du siteweb.
    Returns:
        tuple: caractéristiques du profil.
    """
    name = data_gc.get("name", "")
    birthday = data_gc.get("birthday", "")
    age = data_gc.get("age", "")
    profil = data_gc.get("profil", "")
    creator = data_gc.get("creator", "")
    fav_color = data_gc.get("fav_color","")
    fav_food = data_gc.get("fav_food", "")
    location = data_gc.get("location", "")
    personality = data_gc.get("personnality", "")
    job = data_gc.get("job", "")
    gender = formulaire.get("gender", "")
    sexuality = formulaire.get("sexuality", "")
    pronouns = formulaire.get("pronouns", "")
    
    try:
        return (
            name, birthday, age, profil, creator, fav_color, 
            fav_food, location, personality, job, gender, 
            sexuality, pronouns
        )
    except Exception as e:
        raise Exception(erreur_fct(lg, fix_profil, e))
