### ----------------------------------------------------------------------- ###
                            ### Importations ###
### ----------------------------------------------------------------------- ###
    # Importation de module interne
from app.services.docjson import la

    # Importation de module externe
from random import choice
### ----------------------------------------------------------------------- ###
                      ### Fonction de transcription ###
### ----------------------------------------------------------------------- ###

def fix_profil(data_gl: dict, formulaire: dict, donnee_gl: dict, gl_gc: dict, lg: str) -> tuple:
    """
    Fonction permettant de transcrire le profil GL dans GC.
    Args:
        data_gl: dictionnaire des données du peronnage.
        formulaire: réponse aux questions sur le site.
        donnee_gl: données sur le profil GL.
        gl_gc: données sur le site web.
        lg: langue du siteweb.
    Returns:
        tuple: caractéristiques du profil.
    """
    name = data_gl.get("pname", "")
    birthday = formulaire.get("birthday", "")
    age = formulaire.get("age", "")
    quote = formulaire.get("quote", "")

    relation = donnee_gl.get(lg, {}).get("relation", {}).get(str(data_gl.get("prelat", "")))
    if lg == "fr" and data_gl.get("prelat", "") in [1, 11, 16, 28, 29, 30, 33]:
        relation = relation.get(str(data_gl.get("pgend")))
    if quote == "" and relation == "":
        profil = ""
    elif quote == "":
        profil = f"{donnee_gl.get(lg).get("1", "")} {relation}."
    elif relation == "":
        if quote[-1] in [".", "?", "!"]:
            profil = f"{donnee_gl.get(lg).get("4", "")} {quote}"
        else:
            profil = f"{donnee_gl.get(lg).get("4", "")} {quote}."    
    else:
        if quote[-1] in [".", "?", "!"]:
            profil = f"{donnee_gl.get(lg).get("1", "")} {relation}. {donnee_gl.get(lg).get("4", "")} {quote}"
        else:
            profil = f"{donnee_gl.get(lg).get("1", "")} {relation}. {donnee_gl.get(lg).get("4", "")} {quote}."

    rarete = formulaire.get("rarete", "")
    dico_rarete = {
        "1": "50%", "2": "20%", "3": "12%", "4": "8%", "5": "5%", "6": "3%", 
        "7": "1,5%", "8": "0,5%"
    }
    if rarete != "":
        profil += f" {donnee_gl.get(lg).get("5")} {dico_rarete.get(rarete)}." 
    
    creator = formulaire.get("creator", "")
    fav_color = formulaire.get("favcolor", "")
    fav_food = formulaire.get("favfood", "")
    location = formulaire.get("location", "")

    personnality = donnee_gl.get(lg, {}).get("personnality", {}).get(str(data_gl.get("ptrait", "")))
    if (lg == "fr" and data_gl.get("ptrait", "") in 
        [1, 5, 6, 7, 8, 9, 10, 12, 13, 14, 15, 18, 19, 20, 21, 22, 23, 24, 
            25, 26, 27, 28, 30, 31, 32]):
        personnality = personnality.get(str(data_gl.get("pgend")))

    job = donnee_gl.get(lg, {}).get("job", {}).get(str(data_gl.get("pjob", "")))
    if (lg == "fr" and data_gl.get("pjob", "") in 
        [1, 2, 4, 7, 8, 10, 13, 14, 15, 17, 18, 19, 21, 22, 23, 25, 26, 30, 32, 33]):
        job = job.get(str(data_gl.get("pgend")))

    club = formulaire.get("element")

    if club in [gl_gc.get(lg, {}).get("e6", ""), gl_gc.get(lg, {}).get("e7", "")] :
        profil += f" {donnee_gl.get(lg).get("6", "")} {club}."
    else:
        a = gl_gc.get(lg, {})
        data_club = {
            (a.get("e1")): "2", (a.get("e2")): "3", (a.get("e3")): "4", (a.get("e4")): "5", (a.get("e5")): "6" 
        }
        club = data_club.get(club)
    

    dico_fav_character = {
        "2": "1", "3": "37", "4": "73", "5": "109", "6": "145"
    }
    dico_fav_character_name = {
        frozenset(["Lado", "DJ Lado"]): choice([1, 220]), frozenset(["Luni", "Corrupted Luni", "DJ Luni", "Shadow Luni"]): choice([2, 182, 218, 258]), 
        "Snomallow": 3, "Reef": 4, "Blueberry Pielot": 5, "Glamm": 6, "Dreamy": 7, "Chris": 8, "Cyn": 9, "Sye": 10, "Mizumi": 11, "Saiki": 12, 
        "Sebastian": 13, "Orion": 14, "Felix": 15, "Fade": 16, frozenset(["VI and IV", "VI", "IV"]): 17, "Mash": 18, "Clover": 71, "Ohige Alien": 72,
        frozenset(["Nekomuu", "Cor. Nekomuu", "DJ Nekomuu"]): choice([19, 199, 237]), frozenset(["Angel Emiko", "Emiko", "Corrupted Emiko"]): choice([20, 200]), 
        "Dana": 21, "Fuyumi": 22, frozenset(["Moemura", "m o"]): choice([23, 203]), "Rennin": 24, frozenset(["Evylln", "Corrupted Evylln", "DJ Evylln"]): choice([25, 208, 239]), "Lexia": 26, 
        "Wolfychu": 27, "Kinen": 28, "Stefle": 29, "Zebulon": 30, "Charlotte": 31, frozenset(["TeaCaku", "Cor. TeaCaku"]): choice([32, 185]), 
        frozenset(["Zack6XZ", "Zack"]): 33, "Lyte": 35, "Cykopath": 36, frozenset(["Lemo", "Shadow Lemo", "S. Yuni & Lemo"]): choice([37, 260]), 
        frozenset(["Ramunade", "Cor. Ramunade", "DJ Ramunade"]): choice([38, 183, 219]), "Mofumofu": 39, frozenset(["Thomas Cat", "Thomas"]): 40, "Cedar": 41, 
        "Remmy": 42, frozenset(["Kiwi", "Corrupted Kiwi", "DJ Kiwi"]): choice([43, 187, 222]), "Ziel": 89, "Leon": 90, "Muu": 91, "Hotaru": 92,  
        frozenset(["Manami Lin", "Cor. Manami Lin", "DJ Manami Lin", "Shadow Manami", "Shadow Ryan & Manami"]): choice([44, 189, 232, 262]), "Sylphid": 45, 
        "Seer Lance": 46, "Patkun": 47, frozenset(["Oliver", "Olivier"]): 48, frozenset(["Catgirl", "Catboy"]): 49, "Sammy": 50, "Layne": 51, "Silvia": 52, 
        "Iris": 53, frozenset(["Kazekura", "Kurakaze", "Cor. Kurakaze", "Cor. Kazekura"]): choice([54, 198]), "Pirima-toil": 55, "Midori": 56, "Clara": 57, 
        frozenset(["Nakashima Yuki", "Yuki"]): 58, frozenset(["Romeo", "Roméo"]): 59, "Keito": 60, "Kyon": 61, frozenset(["Jae", "DJ Jae"]): choice([62, 242]), 
        "Aspasdinidies": 63, frozenset(["Spring", "Printemps"]): 67, frozenset(["Meloa & Lenoa", "Meloa", "Leona"]): 68, 
        frozenset(["Jin Nguyen", "Jin", "DJ Jin"]): choice([69, 233]), frozenset(["Shadow Meguna", "Meguna"]): 259, "Lander Blazer": 261, "" : 263,
        frozenset(["Yuni", "Shadow Yuni", "S. Yuni & Lemo"]): choice([73, 260]), "Rinrin": 74, "Vivi": 75, "Lammia Sparkles": 76, "Angelica": 77, "Wikki": 78, 
        "Poppy": 79,  frozenset(["Commander Fierin", "Fierin", "Cor. Fierin", "DJ Fierin"]): choice([80, 188, 231]), "Satsuna": 81, "Lucifer": 82, 
        frozenset(["Yukinachan", "Yukina"]): 83, "Yuna": 84, frozenset(["Radd", "Corrupted Radd", "DJ Radd"]): choice([85, 193, 225]), "1zt_Kal3m": 86, 
        frozenset(["Lilli", "Corrupted Lilli", "DJ Lilli"]): choice([87, 195, 227]), frozenset(["Ichi", "Corrupted Ichi", "DJ Ichi"]): choice([88, 197, 229]), 
        frozenset(["Carma", "Karma", "Corrupted Carma", "Corrupted Karma", "DJ Karma", "DJ Carma"]): choice([93, 201, 230]), 
        frozenset(["FlashyKlau", "Klau", "Corrupted Klau", "DJ Klau"]): choice([94, 204, 234]), "Luluu": 95, "Rose": 96, "Esfirasya": 97, "Elaine": 98, 
        "Matt": 103, "Kou": 104, "X": 107,"Djole": 108, "Rein": 109, "Cleonya": 110, "Caramel": 111, "Kaede": 112, "Mariposa": 113, 
        frozenset(["Picc & Pawket", "Picc", "Pawket"]): 114, "Minty": 115, frozenset(["Hoang Zhao", "Zhao"]): 116, "Michael": 117, 
        frozenset(["Ota & Ris", "Ota", "Ris"]): 118, frozenset(["Senpaibuns", "Corrupted Buns", "DJ Buns"]): choice([119, 191, 223]), 
        frozenset(["Male Buns", "Cor. Male Buns", "DJ Males Buns"]): choice([120, 192, 224]), "Buns": choice([119, 120, 191, 192, 223, 224]), "Roro": 121,
        frozenset(["Crydiaa", "Cry", "Corrupted Cry", "DJ Cry"]): choice([122, 194, 226]), frozenset(["Collin", "Cor. Male Cry"]): choice([123, 211]), 
        frozenset(["Daisy Baka", "Daisy", "Corrupted Daisy", "DJ Daisy"]): choice([124, 196, 228]), "Baka": choice([124]), "Nia": 125, "Alvas": 126, 
        "Nyahal taja": 127, "Meiko": 128, "Yumi": 129, frozenset(["Hatsya", "Dictator Hatsya", "DJ Hats"]): choice([130, 216, 238]), "Mumble": 131, 
        frozenset(["Momo", "Corrupted Momo"]): choice([132, 202]), frozenset(["Kat", "Corrupted Kat", "DJ Kat"]): choice([133, 206, 235]), "Mae": 134, 
        "Aiai": 135, "Tia": 139, "POP STAR": 140, "Eve": 145, "Goddess": 144, "Mily": 145, "Moka": 146, "000": 147, 
        frozenset(["Bex", "Corrupted Bex", "DJ Bex"]): choice([148, 184, 221]), "Vivvle": 149, "Mark": 150, "Apple Pierate": 151, "Wei": 152, "Yang": 153, 
        "Renegade": 154, "TabTab": 155, "Meromero": 156, "KuroKuro": 157, "Claudia": 158, "Robin": 159, "Penelope": 160, "Lonely": 161, "Zyphon Haint": 162, 
        "Alky": 163, "Aria": 164, "Carla": 165, frozenset(["Hatsumi", "DJ Hats"]): choice([166, 238]), "Nemu": 167, "Kiyomi": 168, 
        frozenset(["Ngoc", "Corrupted Ngoc", "DJ Ngoc"]): choice([169, 205, 236]), frozenset(["Mort", "True Mort", "DJ Mort"]): choice([170, 207, 240]), 
        "Shizu": 171, "Roger": 172, "Cherica": 175, "Max": 176, "Melody": 179, "Lilith": 180, "Usalina": 181, "Chaotic OwO": 186, 
        frozenset(["Vileblood Ryan", "Ryan", "DJ Ryan", "Shadow Ryan", "Shadow Ryan & Manami"]): choice([190, 241, 262]), "Kye": 212,
        frozenset(["Bella", "Corrupted Bella"]): 215, "DJ": choice(list(range(216, 242)) + [246, 247, 251]), "DJ Atom": 216, "Alvee": 247, "DJ Asif": 248, 
        "DJ LEAK!!!": 251, "Shadow": choice(range(253, 264)), frozenset(["Shadow Neon", "Neon"]): 253, frozenset(["Shadow Merupo", "Merupo"]): 254, 
        frozenset(["Shadow Lith", "Lith"]): 255, frozenset(["Shadow Phatom", "Phatom"]): 256, frozenset(["Shadow Vinyl", "Vinyl"]): 257, 
    }
    fav_character = dico_fav_character.get(club)
    
    for n in dico_fav_character_name:  # n est une clé du dictionnaire (ex: un frozenset)
        if (isinstance(n, frozenset) and name in n) or name == n:
            fav_character = str(dico_fav_character_name[n])  # Utilise n comme clé
            break

    fav_title = club

    try:
        return (
            name, birthday, age, profil, creator, fav_color, fav_food, location, 
            personnality, job, fav_character, club, fav_title
        )
    except Exception as e:
        raise Exception(f"{la.get(lg).get("fix_profil")} {e}")

