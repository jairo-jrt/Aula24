import pandas as pd
import polars as pl
from datetime import datetime
import os

SOURCE_DATA = './../DADOS/'

try:
    start = datetime.now()
    print('Carregando dados...')

    lista_arquivos = []
    df_bolsa_familia = None

    lista_dir_arquivos = os.listdir(SOURCE_DATA)
    print(lista_dir_arquivos)

    for arquivo in lista_dir_arquivos:
        if arquivo.endswith('.csv'):
            lista_arquivos.append(arquivo)

    # print(lista_arquivos)
    
    for nome in lista_arquivos:
        print(f'Processando o arquivo {nome}')

        df = pl.read_csv(SOURCE_DATA + nome, separator=';', encoding='iso-8859-1')

        if df_bolsa_familia is None:
            df_bolsa_familia = df
        else:
            df_bolsa_familia = pl.concat([df_bolsa_familia, df])

        del df

        print(f'Arquivo {nome} processado com sucesso!')
        print(df_bolsa_familia.shape)

    end = datetime.now()
    print(f'Runtime: {end - start}')

    # pd 0:05:06.782383
    # pl 0:01:01.735553

except Exception as e:
    print(f'Erro ao obter dados: {e}')