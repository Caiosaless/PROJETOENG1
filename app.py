import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Sci-Fi Data Explorer",
    layout="centered"
)

st.title(" Sci-Fi e Fantasia Analytics")
st.write("""
Teste de Site analítico focado em filmes de Sci-Fi e Fantasy.
Use os filtros na barra lateral para explorar diferentes métricas 
""")

data = {
    'Título': ['Duna: Parte 2', 'O Senhor dos Anéis: O Retorno do Rei', 'Star Wars: O Império Contra-Ataca', 'Blade Runner 2049', 'Matrix', 'Interestelar', 'A Chegada'],
    'Gênero': ['Sci-Fi', 'Fantasy', 'Sci-Fi', 'Sci-Fi', 'Sci-Fi', 'Sci-Fi', 'Sci-Fi'],
    'Ano': [2024, 2003, 1980, 2017, 1999, 2014, 2016],
    'Nota IMDB': [8.9, 9.0, 8.7, 8.0, 8.7, 8.7, 7.9],
    'Bilheteria (Milhões $)': [711, 1146, 538, 259, 467, 731, 203]
}
df = pd.DataFrame(data)

st.sidebar.header("Filtros")
genero = st.sidebar.selectbox("Filtrar por Gênero", ["Todos"] + list(df['Gênero'].unique()))
nota_min = st.sidebar.slider("Nota Mínima (IMDB)", 0.0, 10.0, 7.5)

df_filtrado = df[df['Nota IMDB'] >= nota_min]
if genero != "Todos":
    df_filtrado = df_filtrado[df_filtrado['Gênero'] == genero]

col1, col2 = st.columns(2)
col1.metric("Filmes Encontrados", len(df_filtrado))
col2.metric("Média de Notas", round(df_filtrado['Nota IMDB'].mean(), 2))

st.dataframe(df_filtrado, use_container_width=True)

if not df_filtrado.empty:
    st.subheader(" Performance de Bilheteria")
    st.bar_chart(df_filtrado.set_index('Título')['Bilheteria (Milhões $)'])
else:
    st.warning("Nenhum filme encontrado com esses filtros!")

st.divider()
st.subheader(" Deixe seu Feedback")
with st.form("feedback_form"):
    nome = st.text_input("Seu Nome")
    comentario = st.text_area("O que achou da análise?")
    enviado = st.form_submit_button("Enviar Feedback")

    if enviado:
        st.success(f"Obrigado, {nome}! Feedback recebido (Simulação).")