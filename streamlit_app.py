import streamlit as st

st.title("Meu primeiro app em Python")
nome = st.text_input("Digite seu nome:")
if nome:
    st.write(f"Olá, {nome}! Seu app já está no ar.")
