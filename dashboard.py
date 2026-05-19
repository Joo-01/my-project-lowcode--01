import streamlit as st # Importei a biblioteca streamlit que transforma o meus dados tratados de forma interativa (forma web)
import pandas as pd # Importei  pois o pandas trata as tabelas (DataFrame)
import plotly.express as px # Importei uma biblioteca de visualização que cria gráficos interativos 
from processamento import limpar_dados

st.set_page_config(page_title = 'Análise Pesquisa Nacional de Saúde - Violência ', layout = 'wide')
# Primeira Função = define as config.basicas da aba do navegador.
# Segunda Funçaõ = o nome que aparece em cima da aba.
# Terceira Função = faz com que o dashboard ocupe toda  a tela.

st.title('🔴 Análise de Dados: Violência contra a Mulher 🔴')
# Criei um cabeçalho principal da pagina com a fonte em destaque.

st.markdown('Comparativo entre os anos de 2013 e 2019 (Dados: Pesquina Nacional de Saúde/ IBGE)')

@st.cache_data
def carregar_dados():
    return limpar_dados()

df = carregar_dados()

st.sidebar.header('Filtros') # Joguei elementos para a barra lateral e criando um título (header) para organizar o espaço dos filtros.
estado = st.sidebar.multiselect('Selecione o Estado', options = df['Unidade da Federação'].unique())
# Primeira Função = cria um caixa de seleção 
# depois é o rótulo que aparece para o usuário.
# Segunda Função = uso o pandas para pegar todos os nomes da coluna escolhida de forma unica.
# o que o usuario escolher sera armazenado na variável estado como uma lista.

ano = st.selectbox('Selecione o Ano', options = [2013, 2019])
# Criei uma caixa de seleção única 

df_filtrado = df[df['Ano'] == ano] # Criei uma cópia do meu banco de dados contendo somente as linhas do ano selecionado no filtro.

if estado:
    df_filtrado = df_filtrado[df_filtrado['Unidade da Federação'].isin(estado)] # aqui filtrei novamente os dados verificando se a Unidade da Federação está na lista de estados

col1, col2 = st.columns(2)
with col1:
    st.subheader(f'Distrbuição por Cor ou Raça em {ano}') # Cria um subtitulo
    fig_cor =  px.pie(df_filtrado, names = 'Cor ou raça', hole = 0.4) # Crio um gráfico de pizza e define que cada fatia sera uma das categorias da coluna 'Cor ou Raça'
    # 'hole = 0.4' transforma o gráfico de pizza em um gráfico de rosca.
    st.plotly_chart(fig_cor) # desenha efetivamente o gráfico plotly na tela do streamlit.
with col2:
    st.subheader(f'Média de Idade em {ano}') # Cria um subtitulo
    df_idade = df_filtrado.groupby('Unidade da Federação')['Idade'].mean().round(0).reset_index()
    # define uma media de idade por estado e transforma o resultado de volta em um dataframe
    fig_idade = px.bar(df_idade, x='Unidade da Federação', y='Idade', color='Unidade da Federação') 
    # criei um gráfico de barras indiquei estados no eico horizontal e vertcal e dei uma cor diferente a cada coluna (melhor visulaização)
    st.plotly_chart(fig_idade) # desenho o gráfico de barras na tela.

st.divider() # Adiciona uma linha sutil que divide as sessôes.
st.subheader(f'Propoção de ocorrências por área em {ano}') # subtitulo

df_area = df_filtrado['Área'].value_counts().reset_index()
# Criei uma variável selecionei a coluna que quero trabalhar pedi ao python que me desse o total de cada categoria e transformasse em índices.
df_area.columns = ['Área', 'Total'] # Renomeie as colunas para que fiquem legíveis.

fig_area = px.pie( # Iniciei a criação do gráfico em pizza
    df_area, # Indiquei a fonte dos dados
    values = 'Total',
    names = 'Área',
    hole = 0.5,
    color = 'Área',
    color_discrete_map = {'Urbano': 'royalblue', 'Rural': 'seagreen'} # Defini cores fixas para cada área.
)

st.plotly_chart(fig_area, use_container_width = True)
