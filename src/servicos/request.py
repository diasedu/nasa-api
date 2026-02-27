import requests as r

class Request:
    def enviar_requisicao(self, url, parametros):
        requisicao = r.get(url, params=parametros)

        return requisicao.json()