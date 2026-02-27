from src.servicos.request import Request
import os
from dotenv import load_dotenv

class Nasa:
    def __init__(self):
        self.r = Request()
        load_dotenv()

    def obter_asteroides(self):
        api_key = os.getenv('API_KEY')
        url     = 'https://api.nasa.gov/neo/rest/v1/feed'

        parametros = {
            'api_key'   : api_key,
            'start_date': '2026-02-26',
            'end_date'  : '2026-02-26'
        }

        asteroides = self.r.enviar_requisicao(parametros=parametros, url=url)

        return asteroides