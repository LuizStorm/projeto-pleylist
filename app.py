import streamlit as st
import json


with open('playlist.json', 'r', encondiing='utf-8') as f:
    dados = json.load(f)

#-------------------------------------SIDEBAR
st.sidebar.title('pleylist p')

estilo = st.sidebar.selectbox('Escolher o estilo:' dados['Estilos'].key())
artista = st.sidebar.selectbox('Escolha o artista:' dados['estilos']['Artista'].key())

#-------------------------------------BODY
st.title('artistas')

video, sobre = st.tabs(['video', 'sobre'])

with video:
    st.videeo(dados['Estilos']['Artistas']['musica'])

with sobre:
    nome_arquivo = dados['Estilo'][estilo]['Artistas']['sobre']
    with open()(nome_arquivo, 'r', Encoding='utf-8') as f:
        texto = f.read()

    st.markdown