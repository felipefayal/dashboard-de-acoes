import pandas as pd
import yfinance as yf
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns

# ==============================================================================
# Título da Aplicação
# ==============================================================================
st.title('Dashboard Financeiro de Ações')

# ==============================================================================
# Barra Lateral (Sidebar) para os Inputs do Usuário
# ==============================================================================
st.sidebar.header('Escolha os Parâmetros')

# Função para obter a lista de tickers da B3 (opcional, mas legal para ter mais opções)
@st.cache_data # Cache para não baixar a lista toda vez
def get_b3_tickers():
    # Esta é uma forma simples, pode não pegar todos os tickers.
    # Para um projeto mais robusto, você poderia usar uma API ou um arquivo CSV.
    url = 'http://bvmf.bmfbovespa.com.br/indices/ResumoCarteiraTeorica.aspx?Indice=IBOV&idioma=pt-br'
    df = pd.read_html(url, decimal=',', thousands='.', index_col='Código')[0]
    return df.index.str.cat(sep='.SA').to_list()

# Lista inicial de tickers
tickers_disponiveis = ['PETR4.SA', 'LREN3.SA', 'MGLU3.SA', 'VALE3.SA', 'ITUB4.SA', 'BBDC4.SA']

# Input para selecionar os tickers
tickers = st.sidebar.multiselect(
    'Selecione as Ações',
    options=tickers_disponiveis,
    default=['PETR4.SA', 'LREN3.SA']
)

# Inputs para selecionar o período
data_inicio = st.sidebar.date_input('Data de Início', pd.to_datetime('2025-01-01'))
data_fim = st.sidebar.date_input('Data Final', pd.to_datetime('2025-10-06'))


# ==============================================================================
# Lógica para Carregar e Exibir os Dados
# ==============================================================================

# Usamos um "cache" para que os dados não sejam baixados novamente a cada interação
# Isso deixa a aplicação muito mais rápida!
@st.cache_data
def carregar_dados(tickers, start, end):
    """Função para baixar os dados das ações usando yfinance."""
    if not tickers:
        return pd.DataFrame()
    dados = yf.download(tickers, start=start, end=end)
    return dados

# Carrega os dados com base nos inputs do usuário
dados = carregar_dados(tickers, data_inicio, data_fim)

# Verifica se algum ticker foi selecionado
if not tickers:
    st.warning('Por favor, selecione pelo menos uma ação na barra lateral.')
else:
    st.header('Gráfico de Preços (Fechamento)')
    
    # O Streamlit tem um gráfico de linha nativo e interativo, que é ótimo para isso!
    # Vamos usar a coluna 'Close' (Fechamento) para o gráfico.
    
    # Se for apenas um ticker, o yfinance não cria um MultiIndex, então tratamos isso.
    if len(tickers) == 1:
        st.line_chart(dados['Close'])
    else:
        st.line_chart(dados['Close'])

    st.header('Dados Brutos')
    st.dataframe(dados)

    # Adicionando um gráfico de Volume
    st.header('Gráfico de Volume')
    if len(tickers) == 1:
        st.bar_chart(dados['Volume'])
    else:
        st.bar_chart(dados['Volume'])