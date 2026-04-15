import pandas as pd # Importei a biblioteca pandas.
import numpy as np # Importei a biblioteca numpy.
def limpar_dados():
    
    df_2013 = pd.read_csv('pns_violencia_fem_2013.csv') # Criei uma variável a atribui o valor de um arquivo.
    df_2019 = pd.read_csv('pns_violencia_fem_2019.csv') # Criei uma variável a atribui o valor de um arquivo.

    df_2013['Ano'] = 2013 # Criei uma coluna e atribui um ano.
    df_2019['Ano'] = 2019 # Criei uma coluna e atribui um ano.

    df = pd.concat([df_2013, df_2019], ignore_index = True) # Juntei as colunas.

    df_violencia = df[['Unidade da Federação',
    'Área',
    'Sexo',
    'Idade',
    'Cor ou raça',
    'Tipo de violência',
    'Meio de violência',
    'Local da violência',
    'Autor da violência',
    'Vitima buscou ajuda',
    'Vitima registrou ocorrência',
    'Frequência da violência',
    'Tipo de violência sofrida',
    'Meio utilizado na violência',
    'Local da agressão',                                                                # Defini as colunas que quero trabalhar
    'Parentesco com agressor',
    'Vitima denunciou',
    'Agressor foi responsabilizado', 'Ano']]

    # Remove colunas que tenham mais de 80% de valores vazios
    limite = len(df_violencia) * 0.8
    df_analise = df_violencia.dropna(thresh=limite, axis=1)
    return df_analise
