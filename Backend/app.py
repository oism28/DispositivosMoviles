from flask import Flask
import os
from dotenv import load_dotenv
from config.db import init_db

#Importamos la ruta del blueprint
from Routes.tareas import tareas_bp

#Cargar variables de entorno
load_dotenv()

def create_app():

    #Instancia de la app
    app = Flask (__name__)

    init_db(app)

    app.register_blueprint(tareas_bp, url_prefix='/tareass')

    return app

#Crear la app
app = create_app()

if __name__ == "__main__":

    #Obtenemos el puerto
    port = int(os.getenv("PORT",8080))

    #Corremos la app
    app.run(host='0.0.0.0',port=port, debug=True)
