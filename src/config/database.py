import os
from dotenv import load_dotenv

class Database:
    def __init__(self):
        load_dotenv()
        self.host    = os.getenv('DB_HOST')
        self.porta   = os.getenv('DB_PORTA')
        self.usuario = os.getenv('DB_USUARIO')
        self.senha   = os.getenv('DB_SENHA')