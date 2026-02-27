from config import database
import mysql.connector

config = database.Database()

class MySQL:
    def conectar(self):
        conexao = mysql.connector.connect(
            host=config.host,
            port=config.porta,
            user=config.usuario,
            password=config.senha
        )

        return conexao