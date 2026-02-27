from dotenv import load_dotenv
import os
import requests as r
import pandas as pd
import ast

def enviar_requisicao(url, parametros):
    requisicao = r.get(url, params=parametros)

    return requisicao.json()

def exportar_excel(dados):
    df = pd.DataFrame(dados)

    colunas_a_remover = [
        'links', 
        'estimated_diameter', 
        'id', 
        'neo_reference_id', 
        'close_approach_data'
    ]

    df[['km_diametro_estimado_min', 'km_diametro_estimado_max']] = df['estimated_diameter'].apply(
        lambda x: pd.Series([
            x['kilometers']['estimated_diameter_min'],
            x['kilometers']['estimated_diameter_max']
        ])
    )

    df[[
        'data_aproximacao',
        'corpo_orbitado',
        'distancia_km',
        'velocidade_km_h'
    ]] = df['close_approach_data'].apply(
        lambda x: pd.Series([
            x[0]['close_approach_date_full'],
            x[0]['orbiting_body'],
            float(x[0]['miss_distance']['kilometers']),
            float(x[0]['relative_velocity']['kilometers_per_hour'])
        ])
    )

    df = df.drop(columns=colunas_a_remover)
    df = df.rename(columns={
        "name": "Nome do Asteroide",
        "nasa_jpl_url": "Link NASA JPL",
        "absolute_magnitude_h": "Magnitude Absoluta",
        "is_potentially_hazardous_asteroid": "Potencialmente Perigoso",
        "is_sentry_object": "Monitorado pelo Sentry",
        "km_diametro_estimado_min": "Diâmetro Mínimo (km)",
        "km_diametro_estimado_max": "Diâmetro Máximo (km)",
        "data_aproximacao": "Data da Aproximação",
        "corpo_orbitado": "Corpo Orbitado",
        "distancia_km": "Distância da Terra (km)",
        "velocidade_km_h": "Velocidade (km/h)"
    })
    df.to_excel('relatorios/relatorio.xlsx', index=False, engine='openpyxl')


load_dotenv()
api_key = os.getenv('API_KEY')

url = 'https://api.nasa.gov/neo/rest/v1/feed'

parametros = {
    'api_key'   : api_key,
    'start_date': '2026-02-26',
    'end_date'  : '2026-02-26'
}

asteroides = enviar_requisicao(url, parametros)
exportar_excel(asteroides['near_earth_objects']['2026-02-26'])
