import os
import sqlite3

def get_db_connection():

    pasta_local = os.path.dirname(os.path.abspath(__file__))
<<<<<<< HEAD
    db = os.path.join(pasta_local, "pesquisadores.db")
=======
    db = os.path.join(pasta_local, "parque_dinossauros.db")
>>>>>>> f34789ec0f2a5f7de573fd40515b3a2378c60567
    conexao = sqlite3.connect(db)

    return conexao