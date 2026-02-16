import streamlit as st

# 1️⃣ BASE DE DATOS (9 preguntas)
preguntas = [
    {
        "texto": "¿Qué marca fabrica el modelo Mustang?",
        "opciones": ["", "Chevrolet", "Ford", "Toyota", "BMW"],
        "correcta": "Ford"
    },
    {
        "texto": "¿Qué país es conocido por la marca Ferrari?",
        "opciones": ["", "Alemania", "Italia", "Francia", "España"],
        "correcta": "Italia"
    },
    {
        "texto": "¿Qué tipo de motor utiliza un coche eléctrico?",
        "opciones": ["", "Motor diésel", "Motor eléctrico", "Motor híbrido"],
        "correcta": "Motor eléctrico"
    },
    {
        "texto": "¿Qué significa SUV?",
        "opciones": ["", "Super Utility Vehicle", "Sport Utility Vehicle", "Speed Urban Vehicle"],
        "correcta": "Sport Utility Vehicle"
    },
    {
        "texto": "¿Cuál de estas marcas es alemana?",
        "opciones": ["", "Hyundai", "BMW", "Kia", "Peugeot"],
        "correcta": "BMW"
    },
    {
        "texto": "¿Qué combustible usa un coche diésel?",
        "opciones": ["", "Gasolina", "Diésel", "Electricidad"],
        "correcta": "Diésel"
    },
    {
        "texto": "¿Qué elemento permite frenar el coche?",
        "opciones": ["", "Volante", "Freno", "Radiador"],
        "correcta": "Freno"
    },
    {
        "texto": "¿Cuál es la función del cinturón de seguridad?",
        "opciones": ["", "Aumentar velocidad", "Proteger en accidente", "Reducir consumo"],
        "correcta": "Proteger en accidente"
    },
    {
        "texto": "¿Qué marca fabrica el modelo Corolla?",
        "opciones": ["", "Honda", "Toyota", "Nissan"],
        "correcta": "Toyota"
    }
]

st.title("🚗 Examen de Coches")
st.write("Responde a las preguntas. Las incorrectas restan 0.25 puntos.")

# 2️⃣ FORMULARIO
with st.form("quiz_form"):

    respuestas_usuario = []

    for pregunta in preguntas:
        st.subheader(pregunta["texto"])
        eleccion = st.radio(
            "Elige una opción:",
            pregunta["opciones"],
            key=pregunta["texto"]
        )
        respuestas_usuario.append(eleccion)
        st.write("---")

    boton_enviar = st.form_submit_button("Entregar examen")

# 3️⃣ CORRECCIÓN
if boton_enviar:

    aciertos = 0
    errores = 0
    total = len(preguntas)

    informe = ""

    for i in range(total):
        if respuestas_usuario[i] == "":
            informe += f"❓ **Pregunta {i+1}**: Sin responder\n\n"
        elif respuestas_usuario[i] == preguntas[i]["correcta"]:
            aciertos += 1
            informe += f"✅ **Pregunta {i+1}**: Correcta\n\n"
        else:
            errores += 1
            informe += f"❌ **Pregunta {i+1}**: Incorrecta (Correcta: {preguntas[i]['correcta']})\n\n"

    # Cálculo con penalización
    nota = (aciertos - (errores * 0.25)) / total * 10

    # Evitar nota negativa
    if nota < 0:
        nota = 0

    # Redondear nota
    nota = round(nota, 2)

    # 4️⃣ TABS
    tab1, tab2 = st.tabs(["📊 Resultado", "📝 Informe detallado"])

    with tab1:
        st.header(f"Nota final: {nota} / 10")

        # Feedback por tramos
        if nota < 2:
            st.error("Muy insuficiente 😢")
        elif 2 <= nota < 5:
            st.warning("Insuficiente 😕")
        elif 5 <= nota < 6:
            st.info("Suficiente 🙂")
            st.balloons()
        elif 6 <= nota < 7:
            st.success("Bien 👍")
            st.balloons()
        elif 7 <= nota < 9:
            st.success("Notable 👏")
            st.balloons()
        elif 9 <= nota < 10:
            st.success("Sobresaliente 🌟")
            st.balloons()
        elif nota == 10:
            st.success("¡Excelente! 🏆")
            st.balloons()

    with tab2:
        st.markdown("## Informe de respuestas")
        st.markdown(informe)
