import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

# ----------------------------------------
# CONFIG
# ----------------------------------------
st.set_page_config(page_title="Simulación M/M/1", layout="wide")

st.title("📊 Simulación de Colas - Ejercicio 2")
st.markdown("### Comparación de Alternativas con Análisis Gráfico")

# ----------------------------------------
# ENTRADAS
# ----------------------------------------
st.sidebar.header("⚙️ Parámetros")

lam = st.sidebar.number_input("λ (llegadas)", value=20.0)
mu_A = st.sidebar.number_input("μ A", value=26.0)
mu_B = st.sidebar.number_input("μ B", value=32.0)

# ----------------------------------------
# FUNCIÓN
# ----------------------------------------
def mm1(lam, mu):
    if lam >= mu:
        return None
    rho = lam / mu
    Lq = (lam**2) / (mu * (mu - lam))
    L = lam / (mu - lam)
    Wq = lam / (mu * (mu - lam))
    W = 1 / (mu - lam)
    return rho, Lq, L, Wq, W

A = mm1(lam, mu_A)
B = mm1(lam, mu_B)

# ----------------------------------------
# RESULTADOS
# ----------------------------------------
st.subheader("📈 Resultados")

col1, col2 = st.columns(2)

with col1:
    st.markdown("## 🔵 Alternativa A")
    if A:
        rho, Lq, L, Wq, W = A
        st.write(f"ρ: {rho:.4f}")
        st.write(f"Lq: {Lq:.4f}")
        st.write(f"L: {L:.4f}")
        st.write(f"Wq: {Wq*60:.2f} min")
        st.write(f"W: {W*60:.2f} min")
    else:
        st.error("Sistema inestable (λ ≥ μ)")

with col2:
    st.markdown("## 🟢 Alternativa B")
    if B:
        rho, Lq, L, Wq, W = B
        st.write(f"ρ: {rho:.4f}")
        st.write(f"Lq: {Lq:.4f}")
        st.write(f"L: {L:.4f}")
        st.write(f"Wq: {Wq*60:.2f} min")
        st.write(f"W: {W*60:.2f} min")
    else:
        st.error("Sistema inestable (λ ≥ μ)")

# ----------------------------------------
# MEJORA
# ----------------------------------------
if A and B:
    mejora = ((A[3] - B[3]) / A[3]) * 100
    st.success(f"🚀 Mejora en Wq: {mejora:.2f}%")

# ----------------------------------------
# GRÁFICO 1: COMPARACIÓN
# ----------------------------------------
st.subheader("📊 Comparación de Tiempos")

if A and B:
    etiquetas = ["Wq", "W"]
    valores_A = [A[3]*60, A[4]*60]
    valores_B = [B[3]*60, B[4]*60]

    x = np.arange(len(etiquetas))
    width = 0.35

    fig, ax = plt.subplots()
    ax.bar(x - width/2, valores_A, width, label="A")
    ax.bar(x + width/2, valores_B, width, label="B")

    ax.set_xticks(x)
    ax.set_xticklabels(etiquetas)
    ax.set_title("Comparación de tiempos (min)")
    ax.legend()

    st.pyplot(fig)

# ----------------------------------------
# GRÁFICO 2: UTILIZACIÓN
# ----------------------------------------
st.subheader("📊 Utilización del sistema")

if A and B:
    fig2, ax2 = plt.subplots()
    ax2.bar(["A", "B"], [A[0], B[0]])
    ax2.set_title("Nivel de utilización (ρ)")
    st.pyplot(fig2)

# ----------------------------------------
# GRÁFICO 3: SENSIBILIDAD
# ----------------------------------------
st.subheader("📊 Análisis de sensibilidad (Wq vs μ)")

mu_vals = np.linspace(lam + 1, lam + 30, 50)
Wq_vals = [lam / (m * (m - lam)) for m in mu_vals]

fig3, ax3 = plt.subplots()
ax3.plot(mu_vals, np.array(Wq_vals)*60)
ax3.axvline(mu_A)
ax3.axvline(mu_B)

ax3.set_title("Sensibilidad del tiempo de espera en cola")
ax3.set_xlabel("μ")
ax3.set_ylabel("Wq (min)")

st.pyplot(fig3)

# ----------------------------------------
# INTERPRETACIÓN
# ----------------------------------------
st.subheader("🧠 Conclusión")

st.markdown("""
- La Alternativa B reduce drásticamente los tiempos de espera.
- El sistema es altamente sensible a μ.
- Pequeños incrementos en servicio generan grandes mejoras.

✅ **Recomendación:** Implementar Alternativa B.
""")
