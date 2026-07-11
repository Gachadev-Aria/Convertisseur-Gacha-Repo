### ----------------------------------------------------------------------- ###
                    ### Importation de module interne ###
### ----------------------------------------------------------------------- ###
from app.services.docjson import lb

### ----------------------------------------------------------------------- ###
                      ### Fonction de transcription ###
### ----------------------------------------------------------------------- ###

def fix_profil(question: str, data_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire le profil GC dans GL2.
    Args:
        question: "Quels sont les pronoms de ton personnage ?"
        data_gc: dictionnaire des données du peronnage.
        lg: langue du siteweb.
    Returns:
        tuple: caractéristiques du profil.
    """
    dico_icon = { 1: 2, 2: 20, 3: 4, 4: 29, 5: 13, 6: 24, 7: 5, 8: 26, 9: 7,
        10: 30, 11: 16, 12: 31, 13: 18, 14: 23 }

    name = data_gc.get('name', "")
    creator = data_gc.get('creator', "")
    birthday = data_gc.get('birthday', "")
    age = data_gc.get('age', "")
    pronouns = question
    profil = data_gc.get('profil', "")
    icon = str(dico_icon.get(int(data_gc.get('icon', ""))))
    nombre = '13'

    try:
        return name, creator, birthday, age, pronouns, profil, icon, nombre
    except Exception as e:
        raise Exception(f"{lb.get(lg).get('fix_profil')} {e}")