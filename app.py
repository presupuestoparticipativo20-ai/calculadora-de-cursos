import streamlit as st

# ==========================
# CONFIGURACION
# ==========================

st.set_page_config(
    page_title="Calculadora de Cursos",
    page_icon="📚",
    layout="wide"
)

# ==========================
# ESTILOS
# ==========================

st.markdown("""
<style>

.main {
    background-color: #0f172a;
}

h1, h2, h3 {
    color: white;
}

p, label, div {
    color: white;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

.stNumberInput input {
    background-color: #1e293b;
    color: white;
    border-radius: 10px;
}

.stButton > button {
    background-color: #38bdf8;
    color: black;
    border-radius: 12px;
    border: none;
    font-weight: bold;
}

.bienvenida-box {
    background: linear-gradient(
        135deg,
        #0ea5e9,
        #1e293b
    );
    padding: 40px;
    border-radius: 25px;
    text-align: center;
    margin-top: 40px;
}

.bienvenida-titulo {
    font-size: 42px;
    font-weight: bold;
    color: white;
}

.bienvenida-texto {
    font-size: 22px;
    color: #dbeafe;
}

</style>
""", unsafe_allow_html=True)

# ==========================
# MEMORIA
# ==========================

if "notas" not in st.session_state:
    st.session_state.notas = {}

# ==========================
# FUNCIONES
# ==========================

def guardar_nota(curso, nombre, valor):

    if curso not in st.session_state.notas:
        st.session_state.notas[curso] = {}

    st.session_state.notas[curso][nombre] = valor


def obtener_nota(curso, nombre):

    if curso in st.session_state.notas:
        if nombre in st.session_state.notas[curso]:
            return st.session_state.notas[curso][nombre]

    return 0.0


# ==========================
# SIDEBAR
# ==========================

st.sidebar.title("📘 Cursos")

curso = st.sidebar.radio(
    "Selecciona un curso",
    [
        "Selecciona un curso...",
        "Calculo Vectorial",
        "Introduccion a la Mecanica",
        "Programacion II",
        "Geometria Descriptiva",
        "Laboratorio de Comunicacion II",
        "Peru: Temas de la Sociedad Contemporanea"
    ]
)

# ==========================
# RESET
# ==========================

if st.sidebar.button(
    "🗑 Reiniciar Notas"
):
    st.session_state.notas = {}
    st.sidebar.success(
        "Notas reiniciadas"
    )

# ==========================
# PANTALLA DE BIENVENIDA
# ==========================

if curso == "Selecciona un curso...":

    espacio1, centro, espacio2 = st.columns(
        [1, 3, 1]
    )

    with centro:

        st.markdown("")

        st.container(border=True)

        st.markdown(
            """
            <h1 style='
            text-align:center;
            color:#38bdf8;
            font-size:55px;
            '>
            📚 Calculadora de Cursos
            </h1>
            """,
            unsafe_allow_html=True
        )

        st.markdown(
            """
            <h3 style='
            text-align:center;
            color:white;
            '>
            Bienvenido 👋
            </h3>
            """,
            unsafe_allow_html=True
        )

        st.markdown("")

        st.info(
            "Selecciona un curso "
            "desde el panel izquierdo "
            "para comenzar."
        )

        st.markdown("### 🎯 ¿Qué hace esta app? ")

        st.write(
            "✅ Calcula automáticamente "
            "tu promedio."
        )

        st.write(
            "✅ Guarda notas mientras "
            "usas la app."
        )

        st.write(
            "✅ Muestra si apruebas "
            "o desapruebas."
        )

        st.write(
            "✅ Todo sobre 20."
        )

        st.markdown("")

        st.success(
            "👈 Elige un curso "
            "en la barra lateral"
        )

# ==========================
# CALCULO VECTORIAL
# ==========================

if curso == "Calculo Vectorial":

    st.title("📐 Calculo Vectorial")

    # ==========================
    # EXÁMENES
    # ==========================

    st.subheader("📝 Exámenes")

    ex1, ex2 = st.columns(2)

    with ex1:
        ep = st.number_input(
            "Examen Parcial",
            min_value=0.0,
            max_value=20.0,
            value=float(
                obtener_nota(
                    "Calculo Vectorial",
                    "ep"
                )
            ),
            step=0.1,
            key="cv_ep"
        )

    with ex2:
        ef = st.number_input(
            "Examen Final",
            min_value=0.0,
            max_value=20.0,
            value=float(
                obtener_nota(
                    "Calculo Vectorial",
                    "ef"
                )
            ),
            step=0.1,
            key="cv_ef"
        )

    guardar_nota("Calculo Vectorial", "ep", ep)
    guardar_nota("Calculo Vectorial", "ef", ef)

    # ==========================
    # RC
    # ==========================

    st.subheader("📌 RC")

    rc_col1, rc_col2 = st.columns(2)

    with rc_col1:
        rc1 = st.number_input(
            "RC1",
            0.0,
            20.0,
            float(
                obtener_nota(
                    "Calculo Vectorial",
                    "rc1"
                )
            ),
            0.1,
            key="cv_rc1"
        )

    with rc_col2:
        rc2 = st.number_input(
            "RC2",
            0.0,
            20.0,
            float(
                obtener_nota(
                    "Calculo Vectorial",
                    "rc2"
                )
            ),
            0.1,
            key="cv_rc2"
        )

    guardar_nota("Calculo Vectorial", "rc1", rc1)
    guardar_nota("Calculo Vectorial", "rc2", rc2)

    # ==========================
    # EC1
    # ==========================

    st.subheader("📘 Evaluación Continua 1")

    ec1_col1, ec1_col2 = st.columns(2)

    with ec1_col1:

        tarea1 = st.number_input(
            "Tarea 1",
            0.0, 20.0,
            float(obtener_nota("Calculo Vectorial", "t1")),
            0.1,
            key="cv_t1"
        )

        tarea2 = st.number_input(
            "Tarea 2",
            0.0, 20.0,
            float(obtener_nota("Calculo Vectorial", "t2")),
            0.1,
            key="cv_t2"
        )

        tarea3 = st.number_input(
            "Tarea 3",
            0.0, 20.0,
            float(obtener_nota("Calculo Vectorial", "t3")),
            0.1,
            key="cv_t3"
        )

        tarea4 = st.number_input(
            "Tarea 4",
            0.0, 20.0,
            float(obtener_nota("Calculo Vectorial", "t4")),
            0.1,
            key="cv_t4"
        )

    with ec1_col2:

        ea1 = st.number_input(
            "Evaluación Aula 1",
            0.0, 20.0,
            float(obtener_nota("Calculo Vectorial", "ea1")),
            0.1,
            key="cv_ea1"
        )

        ea2 = st.number_input(
            "Evaluación Aula 2",
            0.0, 20.0,
            float(obtener_nota("Calculo Vectorial", "ea2")),
            0.1,
            key="cv_ea2"
        )

        ea3 = st.number_input(
            "Evaluación Aula 3",
            0.0, 20.0,
            float(obtener_nota("Calculo Vectorial", "ea3")),
            0.1,
            key="cv_ea3"
        )

    # ==========================
    # EC2
    # ==========================

    st.subheader("📘 Evaluación Continua 2")

    ec2_col1, ec2_col2 = st.columns(2)

    with ec2_col1:

        tarea5 = st.number_input(
            "Tarea 5",
            0.0, 20.0,
            float(obtener_nota("Calculo Vectorial", "t5")),
            0.1,
            key="cv_t5"
        )

        tarea6 = st.number_input(
            "Tarea 6",
            0.0, 20.0,
            float(obtener_nota("Calculo Vectorial", "t6")),
            0.1,
            key="cv_t6"
        )

    with ec2_col2:

        ea4 = st.number_input(
            "Evaluación Aula 4",
            0.0, 20.0,
            float(obtener_nota("Calculo Vectorial", "ea4")),
            0.1,
            key="cv_ea4"
        )

        ea5 = st.number_input(
            "Evaluación Aula 5",
            0.0, 20.0,
            float(obtener_nota("Calculo Vectorial", "ea5")),
            0.1,
            key="cv_ea5"
        )

        ea6 = st.number_input(
            "Evaluación Aula 6",
            0.0, 20.0,
            float(obtener_nota("Calculo Vectorial", "ea6")),
            0.1,
            key="cv_ea6"
        )

    # ==========================
    # GUARDAR DATOS
    # ==========================

    notas_cv = {
        "t1": tarea1,
        "t2": tarea2,
        "t3": tarea3,
        "t4": tarea4,
        "t5": tarea5,
        "t6": tarea6,
        "ea1": ea1,
        "ea2": ea2,
        "ea3": ea3,
        "ea4": ea4,
        "ea5": ea5,
        "ea6": ea6
    }

    for clave, valor in notas_cv.items():
        guardar_nota(
            "Calculo Vectorial",
            clave,
            valor
        )

    # ==========================
    # CÁLCULOS
    # ==========================

    promedio_tareas1 = (
        tarea1 + tarea2 +
        tarea3 + tarea4
    ) / 4

    aulas_ec1 = [ea1, ea2, ea3]
    aulas_ec1.remove(min(aulas_ec1))

    promedio_aula1 = (
        sum(aulas_ec1) / 2
    )

    ec1 = (
        promedio_tareas1 * 0.25 +
        promedio_aula1 * 0.70 +
        rc1 * 0.05
    )

    promedio_tareas2 = (
        tarea5 + tarea6
    ) / 2

    promedio_aula2 = (
        ea4 + ea5 + ea6
    ) / 3

    ec2 = (
        promedio_tareas2 * 0.10 +
        promedio_aula2 * 0.70 +
        rc2 * 0.20
    )

    promedio_final = (
        ep * 0.20 +
        ef * 0.30 +
        ec1 * 0.25 +
        ec2 * 0.25
    )

    promedio_final = min(
        promedio_final,
        20
    )

    # ==========================
    # RESULTADOS
    # ==========================

    st.divider()
    st.subheader("📊 Resultado")

    r1, r2, r3 = st.columns(3)

    with r1:
        st.metric("EC1", f"{ec1:.2f}")

    with r2:
        st.metric("EC2", f"{ec2:.2f}")

    with r3:
        st.metric(
            "Promedio",
            f"{promedio_final:.2f}"
        )

    if promedio_final >= 10.5:
        st.success("✅ APROBADO")
    else:
        st.error("❌ DESAPROBADO")

    st.progress(
        promedio_final / 20
    )

# ==========================
# INTRODUCCION A LA MECANICA
# ==========================

if curso == "Introduccion a la Mecanica":

    st.title("⚙️ Introduccion a la Mecanica")

    # ==========================
    # EXAMENES
    # ==========================

    st.subheader("📝 Exámenes")

    ex1, ex2 = st.columns(2)

    with ex1:

        ep = st.number_input(
            "Examen Parcial",
            0.0, 20.0,
            float(obtener_nota(
                "Mecanica",
                "ep"
            )),
            0.1,
            key="mec_ep"
        )

    with ex2:

        ef = st.number_input(
            "Examen Final",
            0.0, 20.0,
            float(obtener_nota(
                "Mecanica",
                "ef"
            )),
            0.1,
            key="mec_ef"
        )

    guardar_nota(
        "Mecanica",
        "ep",
        ep
    )

    guardar_nota(
        "Mecanica",
        "ef",
        ef
    )

    # ==========================
    # EC1
    # ==========================

    st.subheader("📘 Evaluación Continua 1")

    ec1_col1, ec1_col2 = st.columns(2)

    with ec1_col1:

        ts1 = st.number_input(
            "TS1",
            0.0, 20.0,
            float(obtener_nota(
                "Mecanica",
                "ts1"
            )),
            0.1,
            key="mec_ts1"
        )

        ts2 = st.number_input(
            "TS2",
            0.0, 20.0,
            float(obtener_nota(
                "Mecanica",
                "ts2"
            )),
            0.1,
            key="mec_ts2"
        )

        ts3 = st.number_input(
            "TS3",
            0.0, 20.0,
            float(obtener_nota(
                "Mecanica",
                "ts3"
            )),
            0.1,
            key="mec_ts3"
        )

    with ec1_col2:

        ti1 = st.number_input(
            "TI1",
            0.0, 20.0,
            float(obtener_nota(
                "Mecanica",
                "ti1"
            )),
            0.1,
            key="mec_ti1"
        )

    # ==========================
    # EC2
    # ==========================

    st.subheader("📘 Evaluación Continua 2")

    ec2_col1, ec2_col2 = st.columns(2)

    with ec2_col1:

        ts4 = st.number_input(
            "TS4",
            0.0, 20.0,
            float(obtener_nota(
                "Mecanica",
                "ts4"
            )),
            0.1,
            key="mec_ts4"
        )

        ts5 = st.number_input(
            "TS5",
            0.0, 20.0,
            float(obtener_nota(
                "Mecanica",
                "ts5"
            )),
            0.1,
            key="mec_ts5"
        )

    with ec2_col2:

        ti2 = st.number_input(
            "TI2",
            0.0, 20.0,
            float(obtener_nota(
                "Mecanica",
                "ti2"
            )),
            0.1,
            key="mec_ti2"
        )

    # ==========================
    # LABORATORIO
    # ==========================

    st.subheader("🧪 Laboratorio")

    lab1, lab2 = st.columns(2)

    with lab1:

        l1 = st.number_input(
            "Laboratorio 1",
            0.0, 20.0,
            float(obtener_nota(
                "Mecanica",
                "l1"
            )),
            0.1,
            key="mec_l1"
        )

    with lab2:

        l2 = st.number_input(
            "Laboratorio 2",
            0.0, 20.0,
            float(obtener_nota(
                "Mecanica",
                "l2"
            )),
            0.1,
            key="mec_l2"
        )

    # ==========================
    # CALCULOS
    # ==========================

    ec1 = (
        0.72 *
        ((ts1 + ts2 + ts3) / 3)
        +
        0.28 * ti1
    )

    ec2 = (
        0.60 *
        ((ts4 + ts5) / 2)
        +
        0.40 * ti2
    )

    promedio_labs = (
        l1 + l2
    ) / 2

    promedio_ec = (
        ec1 + ec2
    ) / 2

    promedio = (
        ep * 0.20
        +
        ef * 0.30
        +
        promedio_labs * 0.20
        +
        promedio_ec * 0.30
    )

    promedio = min(
        promedio,
        20
    )

    # ==========================
    # RESULTADOS
    # ==========================

    st.divider()

    r1, r2, r3 = st.columns(3)

    with r1:
        st.metric(
            "EC1",
            f"{ec1:.2f}"
        )

    with r2:
        st.metric(
            "EC2",
            f"{ec2:.2f}"
        )

    with r3:
        st.metric(
            "Promedio",
            f"{promedio:.2f}"
        )

    if round(promedio, 2) >= 10.5:
        st.success(
            "✅ APROBADO"
        )
    else:
        st.error(
            "❌ DESAPROBADO"
        )

    st.progress(
        promedio / 20
    )

# ==========================
# PROGRAMACION II
# ==========================

if curso == "Programacion II":

    st.title("💻 Programacion II")

    # ==========================
    # TEORIA
    # ==========================

    st.subheader("📘 Teoría (40%)")

    teoria1, teoria2 = st.columns(2)

    with teoria1:

        st.markdown("### Examen Parcial")

        acumulado_ep = st.number_input(
            "QA + EA + PA + BONUS (máx 16)",
            min_value=0.0,
            max_value=16.0,
            value=float(
                obtener_nota(
                    "Programacion",
                    "ac_ep"
                )
            ),
            step=0.1,
            key="prog_ac_ep"
        )

        ep1 = st.number_input(
            "EP1 (máx 8)",
            min_value=0.0,
            max_value=8.0,
            value=float(
                obtener_nota(
                    "Programacion",
                    "ep1"
                )
            ),
            step=0.1,
            key="prog_ep1"
        )

    with teoria2:

        st.markdown("### Examen Final")

        acumulado_ef = st.number_input(
            "QB + EB + PB + BONUS (máx 16)",
            min_value=0.0,
            max_value=16.0,
            value=float(
                obtener_nota(
                    "Programacion",
                    "ac_ef"
                )
            ),
            step=0.1,
            key="prog_ac_ef"
        )

        ef1 = st.number_input(
            "EF1 (máx 8)",
            min_value=0.0,
            max_value=8.0,
            value=float(
                obtener_nota(
                    "Programacion",
                    "ef1"
                )
            ),
            step=0.1,
            key="prog_ef1"
        )

    # ==========================
    # LABORATORIO
    # ==========================

    st.subheader("🧪 Laboratorio (60%)")

    lab1, lab2 = st.columns(2)

    with lab1:

        ec1 = st.number_input(
            "EC1",
            0.0, 20.0,
            float(obtener_nota(
                "Programacion",
                "ec1"
            )),
            0.1,
            key="prog_ec1"
        )

        p1 = st.number_input(
            "Proyecto Parcial (P1)",
            0.0, 20.0,
            float(obtener_nota(
                "Programacion",
                "p1"
            )),
            0.1,
            key="prog_p1"
        )

    with lab2:

        ec2 = st.number_input(
            "EC2",
            0.0, 20.0,
            float(obtener_nota(
                "Programacion",
                "ec2"
            )),
            0.1,
            key="prog_ec2"
        )

        p2 = st.number_input(
            "Proyecto Final (P2)",
            0.0, 20.0,
            float(obtener_nota(
                "Programacion",
                "p2"
            )),
            0.1,
            key="prog_p2"
        )

    # ==========================
    # GUARDAR
    # ==========================

    notas_prog = {
        "ac_ep": acumulado_ep,
        "ep1": ep1,
        "ac_ef": acumulado_ef,
        "ef1": ef1,
        "ec1": ec1,
        "ec2": ec2,
        "p1": p1,
        "p2": p2
    }

    for clave, valor in notas_prog.items():

        guardar_nota(
            "Programacion",
            clave,
            valor
        )

    # ==========================
    # CALCULOS
    # ==========================

    nota_ep = acumulado_ep + ep1
    nota_ef = acumulado_ef + ef1

    nota_ep = min(nota_ep, 20)
    nota_ef = min(nota_ef, 20)

    teoria = (
        nota_ep * 0.10
        +
        nota_ef * 0.30
    )

    laboratorio = (
        ec1 * 0.15
        +
        ec2 * 0.15
        +
        p1 * 0.10
        +
        p2 * 0.20
    )

    promedio = (
        teoria +
        laboratorio
    )

    promedio = min(
        promedio,
        20
    )

    aprobado_real = (
        teoria >= 4.2
        and
        laboratorio >= 6.3
    )

    # ==========================
    # RESULTADOS
    # ==========================

    st.divider()

    r1, r2, r3 = st.columns(3)

    with r1:
        st.metric(
            "Teoría",
            f"{teoria:.2f}"
        )

    with r2:
        st.metric(
            "Laboratorio",
            f"{laboratorio:.2f}"
        )

    with r3:
        st.metric(
            "Promedio",
            f"{promedio:.2f}"
        )

    if aprobado_real:
        st.success(
            "✅ APROBADO"
        )
    else:
        st.error(
            "❌ DESAPROBADO"
        )

    st.progress(
        promedio / 20
    )

# ==========================
# GEOMETRIA DESCRIPTIVA
# ==========================

if curso == "Geometria Descriptiva":

    st.title("📏 Geometria Descriptiva")

    # ==========================
    # TEORIA
    # ==========================

    st.subheader("📘 Teoría (40%)")

    teoria_col1, teoria_col2 = st.columns(2)

    with teoria_col1:

        ec1 = st.number_input(
            "EC1",
            0.0, 20.0,
            float(obtener_nota(
                "Geometria",
                "ec1"
            )),
            0.1,
            key="geo_ec1"
        )

        ec2 = st.number_input(
            "EC2",
            0.0, 20.0,
            float(obtener_nota(
                "Geometria",
                "ec2"
            )),
            0.1,
            key="geo_ec2"
        )

        ec3 = st.number_input(
            "EC3",
            0.0, 20.0,
            float(obtener_nota(
                "Geometria",
                "ec3"
            )),
            0.1,
            key="geo_ec3"
        )

    with teoria_col2:

        ec4 = st.number_input(
            "EC4",
            0.0, 20.0,
            float(obtener_nota(
                "Geometria",
                "ec4"
            )),
            0.1,
            key="geo_ec4"
        )

        ec5 = st.number_input(
            "EC5",
            0.0, 20.0,
            float(obtener_nota(
                "Geometria",
                "ec5"
            )),
            0.1,
            key="geo_ec5"
        )

    # ==========================
    # LABORATORIO
    # ==========================

    st.subheader("🧪 Laboratorio (60%)")

    lab1, lab2 = st.columns(2)

    with lab1:

        l1 = st.number_input(
            "Reporte 1",
            0.0, 20.0,
            float(obtener_nota(
                "Geometria",
                "l1"
            )),
            0.1,
            key="geo_l1"
        )

        l2 = st.number_input(
            "Reporte 2",
            0.0, 20.0,
            float(obtener_nota(
                "Geometria",
                "l2"
            )),
            0.1,
            key="geo_l2"
        )

        p1 = st.number_input(
            "Proyecto 1",
            0.0, 20.0,
            float(obtener_nota(
                "Geometria",
                "p1"
            )),
            0.1,
            key="geo_p1"
        )

    with lab2:

        l3 = st.number_input(
            "Reporte 3",
            0.0, 20.0,
            float(obtener_nota(
                "Geometria",
                "l3"
            )),
            0.1,
            key="geo_l3"
        )

        l4 = st.number_input(
            "Reporte 4",
            0.0, 20.0,
            float(obtener_nota(
                "Geometria",
                "l4"
            )),
            0.1,
            key="geo_l4"
        )

        p2 = st.number_input(
            "Proyecto 2",
            0.0, 20.0,
            float(obtener_nota(
                "Geometria",
                "p2"
            )),
            0.1,
            key="geo_p2"
        )

        p3 = st.number_input(
            "Proyecto 3",
            0.0, 20.0,
            float(obtener_nota(
                "Geometria",
                "p3"
            )),
            0.1,
            key="geo_p3"
        )

    # ==========================
    # GUARDAR
    # ==========================

    datos_geo = {
        "ec1": ec1,
        "ec2": ec2,
        "ec3": ec3,
        "ec4": ec4,
        "ec5": ec5,
        "l1": l1,
        "l2": l2,
        "l3": l3,
        "l4": l4,
        "p1": p1,
        "p2": p2,
        "p3": p3
    }

    for clave, valor in datos_geo.items():

        guardar_nota(
            "Geometria",
            clave,
            valor
        )

    # ==========================
    # CALCULOS
    # ==========================

    promedio_teoria = (
        ec1 + ec2 +
        ec3 + ec4 +
        ec5
    ) / 5

    teoria = (
        promedio_teoria * 0.40
    )

    promedio_reportes = (
        l1 + l2 +
        l3 + l4
    ) / 4

    reportes = (
        promedio_reportes * 0.30
    )

    promedio_proyectos = (
        p1 + p2 + p3
    ) / 3

    proyectos = (
        promedio_proyectos * 0.30
    )

    promedio = (
        teoria +
        reportes +
        proyectos
    )

    promedio = min(
        promedio,
        20
    )

    # ==========================
    # RESULTADOS
    # ==========================

    st.divider()

    r1, r2, r3 = st.columns(3)

    with r1:
        st.metric(
            "Teoría",
            f"{teoria:.2f}"
        )

    with r2:
        st.metric(
            "Laboratorio",
            f"{(reportes + proyectos):.2f}"
        )

    with r3:
        st.metric(
            "Promedio",
            f"{promedio:.2f}"
        )

    if round(promedio, 2) >= 10.5:
        st.success(
            "✅ APROBADO"
        )
    else:
        st.error(
            "❌ DESAPROBADO"
        )

    st.progress(
        promedio / 20
    )

# ==========================
# LABORATORIO DE COMUNICACION II
# ==========================

if curso == "Laboratorio de Comunicacion II":

    st.title("🗣️ Laboratorio de Comunicacion II")

    # ==========================
    # TEORIA
    # ==========================

    st.subheader("📘 Teoría (40%)")

    teoria1, teoria2 = st.columns(2)

    with teoria1:

        ep = st.number_input(
            "Examen Parcial (EP)",
            0.0, 20.0,
            float(obtener_nota(
                "Comunicacion",
                "ep"
            )),
            0.1,
            key="com_ep"
        )

    with teoria2:

        ef = st.number_input(
            "Examen Final (EF)",
            0.0, 20.0,
            float(obtener_nota(
                "Comunicacion",
                "ef"
            )),
            0.1,
            key="com_ef"
        )

    # ==========================
    # LABORATORIO
    # ==========================

    st.subheader("🧪 Laboratorio (60%)")

    col1, col2 = st.columns(2)

    with col1:

        ec1 = st.number_input(
            "EC1",
            0.0, 20.0,
            float(obtener_nota(
                "Comunicacion",
                "ec1"
            )),
            0.1,
            key="com_ec1"
        )

        l1 = st.number_input(
            "Entregable L1",
            0.0, 20.0,
            float(obtener_nota(
                "Comunicacion",
                "l1"
            )),
            0.1,
            key="com_l1"
        )

        p1 = st.number_input(
            "Proyecto Redacción P1",
            0.0, 20.0,
            float(obtener_nota(
                "Comunicacion",
                "p1"
            )),
            0.1,
            key="com_p1"
        )

    with col2:

        ec2 = st.number_input(
            "EC2",
            0.0, 20.0,
            float(obtener_nota(
                "Comunicacion",
                "ec2"
            )),
            0.1,
            key="com_ec2"
        )

        l2 = st.number_input(
            "Entregable L2",
            0.0, 20.0,
            float(obtener_nota(
                "Comunicacion",
                "l2"
            )),
            0.1,
            key="com_l2"
        )

        p2 = st.number_input(
            "Proyecto Redacción P2",
            0.0, 20.0,
            float(obtener_nota(
                "Comunicacion",
                "p2"
            )),
            0.1,
            key="com_p2"
        )

    # ==========================
    # GUARDAR
    # ==========================

    datos_com = {
        "ep": ep,
        "ef": ef,
        "ec1": ec1,
        "ec2": ec2,
        "l1": l1,
        "l2": l2,
        "p1": p1,
        "p2": p2
    }

    for clave, valor in datos_com.items():

        guardar_nota(
            "Comunicacion",
            clave,
            valor
        )

    # ==========================
    # CALCULOS
    # ==========================

    teoria = (
        ep * 0.20
        +
        ef * 0.20
    )

    laboratorio = (
        ec1 * 0.10
        +
        ec2 * 0.10
        +
        l1 * 0.10
        +
        l2 * 0.10
        +
        p1 * 0.05
        +
        p2 * 0.15
    )

    promedio = (
        teoria +
        laboratorio
    )

    promedio = min(
        promedio,
        20
    )

    # ==========================
    # RESULTADOS
    # ==========================

    st.divider()

    r1, r2, r3 = st.columns(3)

    with r1:
        st.metric(
            "Teoría",
            f"{teoria:.2f}"
        )

    with r2:
        st.metric(
            "Laboratorio",
            f"{laboratorio:.2f}"
        )

    with r3:
        st.metric(
            "Promedio",
            f"{promedio:.2f}"
        )

    if round(promedio, 2) >= 10.5:
        st.success(
            "✅ APROBADO"
        )
    else:
        st.error(
            "❌ DESAPROBADO"
        )

    st.progress(
        promedio / 20
    )

# ==========================
# PERU: TEMAS DE LA SOCIEDAD
# CONTEMPORANEA
# ==========================

if curso == "Peru: Temas de la Sociedad Contemporanea":

    st.title(
        "🇵🇪 Perú: Temas de la Sociedad Contemporánea"
    )

    # ==========================
    # EXAMENES
    # ==========================

    st.subheader("📝 Exámenes")

    ex1, ex2 = st.columns(2)

    with ex1:

        ep = st.number_input(
            "Examen Parcial",
            0.0, 20.0,
            float(
                obtener_nota(
                    "Peru",
                    "ep"
                )
            ),
            0.1,
            key="peru_ep"
        )

    with ex2:

        ef = st.number_input(
            "Examen Final",
            0.0, 20.0,
            float(
                obtener_nota(
                    "Peru",
                    "ef"
                )
            ),
            0.1,
            key="peru_ef"
        )

    # ==========================
    # CONTINUA + PROYECTO
    # ==========================

    st.subheader(
        "📘 Evaluación Continua y Proyecto"
    )

    c1, c2 = st.columns(2)

    with c1:

        continua1 = st.number_input(
            "C1 Actividades",
            0.0, 20.0,
            float(
                obtener_nota(
                    "Peru",
                    "c1"
                )
            ),
            0.1,
            key="peru_c1"
        )

        proyecto1 = st.number_input(
            "P1",
            0.0, 20.0,
            float(
                obtener_nota(
                    "Peru",
                    "p1"
                )
            ),
            0.1,
            key="peru_p1"
        )

    with c2:

        continua2 = st.number_input(
            "C2 Actividades",
            0.0, 20.0,
            float(
                obtener_nota(
                    "Peru",
                    "c2"
                )
            ),
            0.1,
            key="peru_c2"
        )

        proyecto2 = st.number_input(
            "P2",
            0.0, 20.0,
            float(
                obtener_nota(
                    "Peru",
                    "p2"
                )
            ),
            0.1,
            key="peru_p2"
        )

    # ==========================
    # GUARDAR
    # ==========================

    datos_peru = {
        "ep": ep,
        "ef": ef,
        "c1": continua1,
        "c2": continua2,
        "p1": proyecto1,
        "p2": proyecto2
    }

    for clave, valor in datos_peru.items():

        guardar_nota(
            "Peru",
            clave,
            valor
        )

    # ==========================
    # CALCULOS
    # ==========================

    promedio = (
        ep * 0.25
        +
        ef * 0.25
        +
        continua1 * 0.10
        +
        continua2 * 0.10
        +
        proyecto1 * 0.10
        +
        proyecto2 * 0.20
    )

    promedio = min(
        promedio,
        20
    )

    # ==========================
    # RESULTADOS
    # ==========================

    st.divider()

    r1, r2 = st.columns(2)

    with r1:
        st.metric(
            "Promedio",
            f"{promedio:.2f}"
        )

    with r2:

        if round(promedio, 2) >= 10.5:
            st.success(
                "✅ APROBADO"
            )
        else:
            st.error(
                "❌ DESAPROBADO"
            )

    st.progress(
        promedio / 20
    )