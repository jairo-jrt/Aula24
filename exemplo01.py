import pandas as pd
import polars as pl
from datetime import datetime

SOURCE_DATA = './../DADOS/'

try:
    start = datetime.now()
    print('Carregando dados...')

    # 0:00:19.090539
    # df_bolsa_familia = pd.read_csv(SOURCE_DATA + '202601_NovoBolsaFamilia.csv', sep=';', encoding='iso-8859-1')

    # 0:00:06.412068
    df_bolsa_familia = pl.read_csv(SOURCE_DATA + '202601_NovoBolsaFamilia.csv', separator=';', encoding='iso-8859-1')

    print(df_bolsa_familia)

    end = datetime.now()
    print(f'Runtime: {end - start}')

except Exception as e:
    print(f'Erro ao obter dados: {e}')