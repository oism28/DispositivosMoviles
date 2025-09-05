from flask_mysqldb import MySQL
import os
import dotenv import load_dotenv

# Cargar de .env las variables de entorno
load_dotenv()

# Crear instancia de MySQL
mysql = MySQL()

# Funcion para conectarme a la base de datos
def init_db(app):

    app.config['MYSQL_HOST']=os.getenv("DB_HOST")
    app.config['MYSQL_USER']=os.getenv("DB_USER")
    app.config['MYSQL_PASSWORD']=os.getenv("DB_PASSWORD")
    app.config['MYSQL_DB']=os.getenv("DB_NAME")
    app.config['MYSQL_PORT']=int[os.getenv("DB_PORT")]

    # Inicializamos la conexion
    mysql.init_db(app)

# Definimos el cursor
def get_db_connection():
    '''Devuelve un cursor para interactuar con la base de datos'''
    try: 
        connection = mysql.connection
        return connection.cursor
    except Exception as e:
        raise RuntimeError(f"Error al conectar a la base de datos: {e}")