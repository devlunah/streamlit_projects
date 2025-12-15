import pandas as pd
import streamlit as st

df = pd.read_csv("01 Spotify.csv")

st.title("Spotify Dash")
st.write("Dataframe original: ")
df

# ------ filtro para músicas com stream maior que 1 bilhão
st.write("Músicas com stream maior que 1 bilhão: ")
st.write(df[df["Stream"] > 1000000000])

# ------ gráfico de linhas
st.write("Gráfico com artistas com stream maior que 1 bilhão")
df.set_index("Artist", inplace=True) #pegar a coluna artista
df_filtrado = df[df["Stream"] > 1_000_000_000]
st.line_chart(df_filtrado[["Stream"]]) #gráfico de linhas
