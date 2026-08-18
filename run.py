### ----------------------------------------------------------------------- ###
                    ### Point d'entrée du site web ###
### ----------------------------------------------------------------------- ###

### ----------------------------------------------------------------------- ###
            ### Importations de modules internes et externes ###
### ----------------------------------------------------------------------- ###

# Importations de modules internes
from app import create_app

# Importations de modules externe
import os, ssl

### ----------------------------------------------------------------------- ###
                                ### Application ###
### ----------------------------------------------------------------------- ###

app = create_app()

context = ssl.SSLContext(ssl.PROTOCOL_TLSv1_2)
context.load_cert_chain('cert.pem', 'key.pem')

if __name__ == "__main__":
    port = int(os.environ.get('PORT', 10000)) 
    app.run(port=port, ssl_context=context, debug=False)
