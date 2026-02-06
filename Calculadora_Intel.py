import streamlit as st
import pandas as pd

st.set_page_config(page_title="Calculadora Universitaria", layout="centered")

st.title("📊 Calculadora Inteligente de Gastos Universitarios")

st.write("Ingresa tus datos mensuales para analizar tu situación financiera.")

with st.form("form_gastos"):
    ingreso = st.number_input("Ingreso mensual (L)", min_value=0.0, step=10.0)
    transporte = st.number_input("Gasto en transporte (L)", min_value=0.0, step=10.0)
    alimentacion = st.number_input("Gasto en alimentación (L)", min_value=0.0, step=10.0)
    materiales = st.number_input("Gasto en materiales (L)", min_value=0.0, step=10.0)
    otros = st.number_input("Otros gastos (L)", min_value=0.0, step=10.0)

    enviar = st.form_submit_button("Calcular")

if enviar:
    if ingreso == 0:
        st.error("⚠ El ingreso no puede ser 0.")
    else:
        datos = {
            "Categoría": ["Transporte", "Alimentación", "Materiales", "Otros"],
            "Gasto (L)": [transporte, alimentacion, materiales, otros]
        }

        df = pd.DataFrame(datos)

        gasto_total = df["Gasto (L)"].sum()
        restante = ingreso - gasto_total

        st.subheader("📋 Resumen de gastos")
        st.dataframe(df)

        st.write(f"**Gasto total:** L {gasto_total:.2f}")
        st.write(f"**Dinero restante:** L {restante:.2f}")
        
        if restante > 0:
            st.success("✅ Estás administrando bien tu dinero. Te queda saldo disponible.")
        elif restante == 0:
            st.warning("⚠ Gastas exactamente todo tu ingreso. No tienes margen de ahorro.")
        else:
            st.error("❌ Estás gastando más de lo que ingresas. Necesitas reducir gastos.")
