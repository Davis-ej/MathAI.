
import streamlit as st
import random

st.set_page_config(
    page_title="MathAI",
    page_icon="📚",
    layout="centered"
)

st.title("📚 MathAI")
st.subheader("Tu espacio inteligente de aprendizaje matemático")

st.write(
    "Practica matemáticas, comprueba tus respuestas "
    "y aprende paso a paso."
)

if "puntos" not in st.session_state:
    st.session_state.puntos = 0

if "ejercicio" not in st.session_state:
    st.session_state.ejercicio = None

tema = st.selectbox(
    "¿Qué quieres practicar?",
    [
        "Suma y resta",
        "Multiplicación",
        "Ecuaciones de primer grado",
        "Porcentajes"
    ]
)

def generar_ejercicio(tema):

    if tema == "Suma y resta":
        a = random.randint(1, 50)
        b = random.randint(1, 50)
        return f"{a} + {b}", a + b

    elif tema == "Multiplicación":
        a = random.randint(2, 12)
        b = random.randint(2, 12)
        return f"{a} × {b}", a * b

    elif tema == "Ecuaciones de primer grado":
        x = random.randint(1, 10)
        a = random.randint(2, 5)
        b = random.randint(1, 10)
        resultado = a * x + b
        return f"{a}x + {b} = {resultado}. ¿Cuánto vale x?", x

    else:
        porcentaje = random.choice([10, 20, 25, 50])
        cantidad = random.choice([100, 200, 300, 400])
        respuesta = cantidad * porcentaje / 100
        return f"¿Cuánto es el {porcentaje}% de {cantidad}?", respuesta

if st.button("Generar ejercicio"):
    st.session_state.ejercicio = generar_ejercicio(tema)

if st.session_state.ejercicio is not None:

    pregunta, solucion = st.session_state.ejercicio

    st.subheader("Resuelve el ejercicio")
    st.write(pregunta)

    respuesta = st.number_input(
        "Escribe tu respuesta:",
        step=1
    )

    if st.button("Comprobar respuesta"):

        if abs(respuesta - solucion) < 0.001:
            st.success("¡Excelente! Tu respuesta es correcta.")
            st.session_state.puntos += 1
        else:
            st.error("Todavía no es correcto. ¡Inténtalo de nuevo!")
            st.info("Revisa las operaciones y vuelve a intentarlo.")

st.divider()

st.metric("Respuestas correctas", st.session_state.puntos)

st.caption("MathAI | Proyecto educativo en desarrollo")
