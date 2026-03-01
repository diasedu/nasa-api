from src.servicos.request import Request
import os
from dotenv import load_dotenv

class Nasa:
    def __init__(self):
        self.r = Request()
        load_dotenv()

    def obter_asteroides(self, dt_inicio, dt_fim):
        api_key = os.getenv('API_KEY')
        url     = 'https://api.nasa.gov/neo/rest/v1/feed'

        parametros = {
            'api_key'   : api_key,
            'start_date': dt_inicio,
            'end_date'  : dt_fim
        }

        asteroides = self.r.enviar_requisicao(parametros=parametros, url=url)

        return asteroides