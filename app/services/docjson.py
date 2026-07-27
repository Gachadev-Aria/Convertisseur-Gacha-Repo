### ----------------------------------------------------------------------- ###
                ### Importations de module et de fichier json ###
### ----------------------------------------------------------------------- ###

import json

with open("app/static/donnee_GL.json", 
          'r', encoding='utf-8') as fichier:
    donnee_gl = json.load(fichier)

with open("app/static/gl_gc.json", 
          'r', encoding='utf-8') as fichier:
    gl_gc = json.load(fichier)

with open("app/static/rapport_GC_GL2.json", 
          'r', encoding='utf-8') as fichier:
    lb = json.load(fichier)

with open("app/static/rapport_GL_GC.json", 
          'r', encoding='utf-8') as fichier:
    la = json.load(fichier)

with open("app/static/rapport_GL_GL2.json", 
          'r', encoding='utf-8') as fichier:
    lc = json.load(fichier)
