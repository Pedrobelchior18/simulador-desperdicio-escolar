
import streamlit as st

st.set_page_config(
    page_title="Simulador de Desperdício Escolar",
    page_icon="🍽️",
    layout="centered"
)

st.title("🍽️ Simulador de Desperdício Escolar")

st.write("Modelagem matemática do desperdício alimentar")

st.divider()

# Entrada dos dados

massa = st.slider(
    "Massa descartada (kg)", 0, 200, 30
)

porcao = st.slider(
    "Massa média por refeição (g)", 150, 500, 250, 25
)

calorias = st.slider(
    "Energia por refeição (kcal)", 250, 600, 350, 10
)

custo = st.slider(
    "Custo unitário da refeição (R$)",
    2.0, 10.0, 4.65, 0.05
)

# Modelo matemático

N = 1000 * massa / porcao
E = N * calorias
C = N * custo

computadores = C / 2500
projetores = C / 1000

# Apresentação dos resultados

st.divider()

st.subheader("Resultados")

col1, col2 = st.columns(2)

col1.metric("Refeições equivalentes", f"{N:.2f}")
col2.metric("Energia estimada (kcal)", f"{E:.2f}")

st.metric("Custo estimado", f"R$ {C:.2f}")

st.divider()

st.subheader("Equivalência financeira")

col3, col4 = st.columns(2)

col3.metric("🖥️ Computadores", f"{computadores:.2f}")
col4.metric("📽️ Projetores", f"{projetores:.2f}")

st.caption(
    "Simulação teórica. Os valores não representam "
    "economia orçamentária efetivamente realizada."
)
