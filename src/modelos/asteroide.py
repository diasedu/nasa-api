from conexoes import mysql

class Asteroide:
    INCLUIR_ASTEROIDE = """
        INSERT INTO ASTEROIDES (
            NOME,
            LINK_NASA_JPL,
            MAGNETUDE,
            POTENCIALMENTE_PERIGOSO,
            SENTRY_MONITORA,
            DIAMETRO_MIN_KM,
            DIAMETRO_MAX_KM,
            DT_APROXIMACAO,
            CORPO_ORBITADO,
            DISTANCIA_TERRA_KM,
            VELOCIDADE_KM_H
        ) VALUES (
            %(nome)s,
            %(link_nasa_jpl)s,
            %(magnetude)s,
            %(potencialmente_perigoso)s,
            %(sentry_monitora)s,
            %(diametro_min_km)s,
            %(diametro_max_km)s,
            %(dt_aproximacao)s,
            %(corpo_orbitado)s,
            %(distancia_terra_km)s,
            %(velocidade_km_h)s
        )              
    """

    def __init__(self):
        mysql_con = mysql.MySQL()
        self.conexao = mysql_con.conectar()

    def inserir(self, dados):
        cursor = self.conexao.cursor()

        cursor.execute(self.INCLUIR_ASTEROIDE, dados)
        self.conexao.commit()

        cursor.close()