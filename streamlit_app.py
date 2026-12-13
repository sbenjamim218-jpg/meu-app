import math
import streamlit as st

st.title("Resolvedor Matemático Inteligente")
st.write("Digite os valores da equação de 2º grau (ax² + bx + c = 0) abaixo:")

col1, col2, col3 = st.columns(3)
a = col1.number_input("Valor de a", value=1.0)
b = col2.number_input("Valor de b", value=-5.0)
c = col3.number_input("Valor de c", value=6.0)

if st.button("Calcular Raízes"):
    if a == 0:
        st.warning("Para ser equação de 2º grau, o valor de 'a' precisa ser diferente de 0.")
    else:
        delta = b**2 - 4 * a * c
        st.info(f"Delta (Δ) = {delta:.2f}")
        if delta > 0:
            x1 = (-b + math.sqrt(delta)) / (2 * a)
            x2 = (-b - math.sqrt(delta)) / (2 * a)
            st.success(f"Duas raízes encontradas: x1 = {x1:.4f} e x2 = {x2:.4f}")
        elif delta == 0:
            x = -b / (2 * a)
            st.success(f"Uma raiz real: x = {x:.4f}")
        else:
            st.error("Delta negativo: não existem raízes reais.")
