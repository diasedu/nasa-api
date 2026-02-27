from flask import render_template, Flask, send_file
import pandas as pd
from src.servicos.nasa import Nasa

app = Flask(__name__)

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/asteroides', methods=['GET'])
def consultar_asteroides():
    n          = Nasa()
    asteroides = n.obter_asteroides()
    asteroides_formatados = formatar_asteroides(asteroides)

    return render_template('asteroides.html', asteroides=asteroides_formatados)

@app.route('/exportarAsteroides', methods=['GET'])
def exportar_asteroides():
    n          = Nasa()
    asteroides = n.obter_asteroides()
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

            potencialmente_perigoso = asteroide['is_potentially_hazardous_asteroid']
            perigoso = 'Sim' if potencialmente_perigoso else 'Não'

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
                'distancia': float(aproximacao['miss_distance']['kilometers']),
                'velocidade': float(aproximacao['relative_velocity']['kilometers_per_hour'])
            }

            lista_formatada.append(objeto_formatado)


    return lista_formatada

def criar_excel(dados):
    df = pd.DataFrame(dados)
    df.to_excel('relatorios/relatorio.xlsx', index=False, engine='openpyxl')

if __name__ == '__main__':
    app.run(debug=True)