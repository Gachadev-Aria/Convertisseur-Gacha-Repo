### ----------------------------------------------------------------------- ###
                            ### Importations ###
### ----------------------------------------------------------------------- ###

    # Importations de modules internes
from app.services.json import la

    # Importation de module externe


### ----------------------------------------------------------------------- ###
                ### Fonctions de convertion pour "Autres" ###
### ----------------------------------------------------------------------- ###

def fix_hide(lg: str) -> tuple:
    """
    Fonction permettant de transcrire la vison du corps GL dans GC.
    Args: 
        lg: langue du siteweb.
    Return: caractéristiques de la vision du corps.
    """
    display = "1", "1", "1", "1", "1", "1", "1", "1", "1", "1", "1", "1"
    face_layer = "1"
    zero = "0"

    try:
        return display, face_layer, zero
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_hide")} {e}")