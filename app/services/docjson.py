### ----------------------------------------------------------------------- ###
                ### Importations de module et de fichier json ###
### ----------------------------------------------------------------------- ###

import json

with open("app/static/document.json", 
          'r', encoding='utf-8') as fichier:
    contenu = json.load(fichier)

lb = contenu.get("rapport_GC_GL2")
la = contenu.get("rapport_GL_GC")
donne_gl = contenu.get("donne_gl")
gl_gc = contenu.get("gl_gc")
