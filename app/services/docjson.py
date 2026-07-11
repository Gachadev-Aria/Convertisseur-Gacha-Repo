### ----------------------------------------------------------------------- ###
                ### Importations de module et de fichier json ###
### ----------------------------------------------------------------------- ###

import json

with open("app/static/document.json", 
          'r', encoding='utf-8') as fichier:
    contenu = json.load(fichier)

lb = contenu.get("rapport_GC_GL2")
la = contenu.get("rapport_GL_GC")
lc = contenu.get("rapport_GL_GL2")
donnee_gl = contenu.get("donnee_gl")
gl_gc = contenu.get("gl_gc")
