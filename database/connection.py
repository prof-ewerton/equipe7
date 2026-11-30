import os
import sqlite3

def get_db_connection():

    pasta_local = os.path.dirname(os.path.abspath(__file__))
    db = os.path.join(pasta_local, "parque_dinossauros.db")
    conexao = sqlite3.connect(db)

    return conexao
