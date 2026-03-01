from flask import render_template, Flask, send_file
from src.servicos.nasa import Nasa
from dotenv import load_dotenv
import pandas as pd
import datetime

load_dotenv()

app = Flask(__name__)

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/asteroides', methods=['GET'])
def consultar_asteroides():
    n          = Nasa()
    dt_atual = datetime.datetime.now()
    dt_inicio = dt_atual.strftime('%Y-%m-%d')
    dt_fim    = dt_inicio
    asteroides = n.obter_asteroides(dt_inicio=dt_inicio, dt_fim=dt_fim)
    asteroides_formatados = formatar_asteroides(asteroides)
    perigosos = sum(1 for asteroide in asteroides_formatados if asteroide.get('perigoso'))
    mais_proximo = min(asteroides_formatados, key=lambda a: a.get('distancia'))

    asteroide_mais_proximo = mais_proximo.get('nome')

    return render_template('asteroides.html', asteroides=asteroides_formatados, perigosos=perigosos, asteroide_mais_proximo=asteroide_mais_proximo)

@app.route('/exportarAsteroides', methods=['GET'])
def exportar_asteroides():
    n          = Nasa()
    dt_atual   = datetime.datetime.now()
    dt_inicio  = dt_atual.strftime('%Y-%m-%d')
    dt_fim     = dt_inicio
    asteroides = n.obter_asteroides(dt_inicio=dt_inicio, dt_fim=dt_fim)
    asteroides_formatados = formatar_asteroides(asteroides)
    criar_excel(asteroides_formatados)

    return send_file(
        'relatorios/relatorio.xlsx',
        as_attachment=True,
        download_name='relatorio_asteroides.xlsx'
    )


@app.route('/importarAsteroides', methods=['POST'])
def importar_asteroides():
    return {
        'erro'    : False,
        'mensagem': '13 asteroides importados'
    }


def formatar_asteroides(dados):
    lista_formatada = []

    lista_formatada = []

    for data in dados['near_earth_objects']:
        for asteroide in dados['near_earth_objects'][data]:

            diametro_min = asteroide['estimated_diameter']['kilometers']['estimated_diameter_min']
            diametro_max = asteroide['estimated_diameter']['kilometers']['estimated_diameter_max']

            aproximacao = asteroide['close_approach_data'][0]

            perigoso  = asteroide['is_potentially_hazardous_asteroid']
            distancia = float(aproximacao['miss_distance']['kilometers'])

            objeto_formatado = {
                'nome': asteroide['name'],
                'link': asteroide['nasa_jpl_url'],
                'magnetude': asteroide['absolute_magnitude_h'],
                'perigoso': perigoso,
                'sentry_monitora': asteroide['is_sentry_object'],
                'diametro_min': diametro_min,
                'diametro_max': diametro_max,
                'dt_aproximacao': aproximacao['close_approach_date_full'],
                'corpo_orbitado': aproximacao['orbiting_body'],
                'distancia': distancia,
                'velocidade': float(aproximacao['relative_velocity']['kilometers_per_hour'])
            }

            lista_formatada.append(objeto_formatado)


    return lista_formatada

def criar_excel(dados):
    df = pd.DataFrame(dados)
    df.to_excel('relatorios/relatorio.xlsx', index=False, engine='openpyxl')

if __name__ == '__main__':
    app.run(debug=True)