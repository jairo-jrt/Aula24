import pandas as pd
import polars as pl
from datetime import datetime

SOURCE_DATA = './../DADOS/'

try:
    start = datetime.now()
    print('Carregando dados...')

    df_bolsa_familia = None

    lista_arquivos = ['202601_NovoBolsaFamilia.csv', '202602_NovoBolsaFamilia.csv']

    for nome in lista_arquivos:
        print(f'Processando o arquivo {nome}')

        # 0:00:42.010598
        # df = pd.read_csv(SOURCE_DATA + nome, sep=';', encoding='iso-8859-1')

        # 0:00:12.313018
        df = pl.read_csv(SOURCE_DATA + nome, separator=';', encoding='iso-8859-1')

        if df_bolsa_familia is None:
            df_bolsa_familia = df

        else:
            # df_bolsa_familia = pd.concat([df_bolsa_familia, df])
            df_bolsa_familia = pl.concat([df_bolsa_familia, df])
        
        del df

    print(df_bolsa_familia)

    end = datetime.now()
    print(f'Runtime: {end - start}')

except Exception as e:
    print(f'Erro ao obter dados: {e}')