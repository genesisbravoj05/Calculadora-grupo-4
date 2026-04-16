import streamlit as st

st.title("Calculadora de Tabla de Verdad")

st.write("Usa valores binarios (1 = Verdadero, 0 = Falso)")

p = st.selectbox("Valor de p", [1, 0])
q = st.selectbox("Valor de q", [1, 0])

operacion = st.selectbox("Operacion", [
    "AND (p ∧ q)",
    "OR (p ∨ q)",
    "NOT p (¬p)",
    "Implicacion (p → q)",
    "Bicondicional (p ↔ q)"
])

if st.button("Calcular"):

    if operacion == "AND (p ∧ q)":
        resultado = p * q

    elif operacion == "OR (p ∨ q)":
        resultado = max(p, q)

    elif operacion == "NOT p (¬p)":
        resultado = 1 - p

    elif operacion == "Implicacion (p → q)":
        resultado = max(1 - p, q)

    elif operacion == "Bicondicional (p ↔ q)":
        resultado = (p*q) + ((1-p)*(1-q))

    st.success(f"Resultado: {resultado}")
