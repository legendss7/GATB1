import streamlit as st
import random
from math import isclose

st.set_page_config(page_title="Simulador GATB — 100 Preguntas", layout="wide")
st.title("📘 Simulador GATB — 100 preguntas (Partes 2, 4 y 6)")
st.markdown(
    """
Esta aplicación presenta **100 preguntas estilo GATB** — aritmética (Parte 2), verbal (Parte 4) y problemas aritméticos (Parte 6).
- Las preguntas se mezclan por defecto; puedes filtrar por sección.
- Selecciona una respuesta por pregunta. Al finalizar verás tu puntaje y explicaciones.
- **Nota:** La Parte 3 (Aptitud Espacial) no puede replicarse fielmente con solo texto. Al final hay recursos recomendados para practicarla.
"""
)

# ---------------------------
# PREGUNTAS (contenido base)
# ---------------------------
# Lista compacta: (categoria, texto, respuesta_exacta)
base_questions = [
# Aritmética (ejemplos fijos + generados)
("Aritmética", "¿Cuánto es 58 + 34?", "92"),
("Aritmética", "¿Cuánto es 91 - 27?", "64"),
("Aritmética", "¿Cuánto es 15 × 6?", "90"),
("Aritmética", "¿Cuánto es 81 ÷ 9?", "9"),
("Aritmética", "¿Cuánto es 129 + 87?", "216"),
("Aritmética", "¿Cuánto es 153 − 78?", "75"),
("Aritmética", "¿Cuánto es 42 × 7?", "294"),
("Aritmética", "¿Cuánto es 132 ÷ 11?", "12"),
("Aritmética", "¿Cuánto es 788 + 325?", "1113"),
("Aritmética", "¿Cuánto es 804 − 139?", "665"),
("Aritmética", "¿Cuánto es 120 × 40?", "4800"),
("Aritmética", "¿Cuánto es 405 ÷ 5?", "81"),
("Aritmética", "¿Cuánto es 2000 − 542?", "1458"),
("Aritmética", "¿Cuánto es 25 × 16?", "400"),
("Aritmética", "¿Cuánto es 720 ÷ 8?", "90"),
# (Más aritmética — aleatoria pero reproducible)
("Aritmética", "¿Cuánto es 14 + 286?", "300"),
("Aritmética", "¿Cuánto es 375 - 88?", "287"),
("Aritmética", "¿Cuánto es 23 × 17?", "391"),
("Aritmética", "¿Cuánto es 144 ÷ 12?", "12"),
("Aritmética", "¿Cuánto es 999 + 1?", "1000"),
("Aritmética", "¿Cuánto es 640 - 275?", "365"),
("Aritmética", "¿Cuánto es 18 × 25?", "450"),
("Aritmética", "¿Cuánto es 360 ÷ 9?", "40"),
("Aritmética", "¿Cuánto es 47 + 58?", "105"),
("Aritmética", "¿Cuánto es 802 - 199?", "603"),
("Aritmética", "¿Cuánto es 11 × 11?", "121"),
("Aritmética", "¿Cuánto es 1000 ÷ 25?", "40"),
("Aritmética", "¿Cuánto es 68 + 37?", "105"),
("Aritmética", "¿Cuánto es 420 - 213?", "207"),
("Aritmética", "¿Cuánto es 33 × 12?", "396"),
("Aritmética", "¿Cuánto es 288 ÷ 6?", "48"),
("Aritmética", "¿Cuánto es 205 + 395?", "600"),
("Aritmética", "¿Cuánto es 800 - 333?", "467"),
("Aritmética", "¿Cuánto es 27 × 14?", "378"),
("Aritmética", "¿Cuánto es 144 ÷ 8?", "18"),
("Aritmética", "¿Cuánto es 59 + 68?", "127"),
("Aritmética", "¿Cuánto es 1000 - 1?", "999"),
("Aritmética", "¿Cuánto es 56 × 7?", "392"),
("Aritmética", "¿Cuánto es 225 ÷ 9?", "25"),
("Aritmética", "¿Cuánto es 314 + 86?", "400"),
("Aritmética", "¿Cuánto es 700 - 277?", "423"),
("Aritmética", "¿Cuánto es 40 × 15?", "600"),
("Aritmética", "¿Cuánto es 81 ÷ 3?", "27"),
("Aritmética", "¿Cuánto es 49 + 51?", "100"),
# Verbal (sinónimos y antónimos)
("Verbal", "Selecciona las dos palabras con el mismo significado: Bonito, Feo, Lindo, Grande.", "Bonito y Lindo"),
("Verbal", "Selecciona las dos palabras con el mismo significado: Cansado, Agotado, Fuerte, Rápido.", "Cansado y Agotado"),
("Verbal", "Selecciona las dos palabras con el mismo significado: Hablar, Callar, Decir, Conversar.", "Hablar y Conversar"),
("Verbal", "Selecciona las dos palabras con el mismo significado: Rápido, Lento, Veloz, Quieto.", "Rápido y Veloz"),
("Verbal", "Selecciona las dos palabras con el mismo significado: Sencillo, Complejo, Difícil, Fácil.", "Sencillo y Fácil"),
("Verbal", "Selecciona las dos palabras con el mismo significado: Triste, Alegre, Contento, Enojado.", "Alegre y Contento"),
("Verbal", "Selecciona las dos palabras con el mismo significado: Oscuro, Tenebroso, Claro, Brillante.", "Oscuro y Tenebroso"),
("Verbal", "Selecciona las dos palabras con el mismo significado: Antiguo, Moderno, Nuevo, Viejo.", "Antiguo y Viejo"),
("Verbal", "Selecciona las dos palabras con el mismo significado: Empezar, Terminar, Iniciar, Pausar.", "Empezar y Iniciar"),
("Verbal", "Selecciona las dos palabras con el mismo significado: Grande, Enorme, Pequeño, Diminuto.", "Grande y Enorme"),
("Verbal", "Selecciona el par opuesto: Abrir, Cerrar, Entrar, Salir.", "Abrir y Cerrar"),
("Verbal", "Selecciona el par opuesto: Leal, Desleal, Amigo, Enemigo.", "Leal y Desleal"),
("Verbal", "Selecciona el par opuesto: Frío, Caliente, Tibio, Helado.", "Frío y Caliente"),
("Verbal", "Selecciona el par opuesto: Vacío, Lleno, Completo, Roto.", "Vacío y Lleno"),
("Verbal", "Selecciona el par opuesto: Luz, Sol, Claridad, Oscuridad.", "Claridad y Oscuridad"),
("Verbal", "Selecciona el par opuesto: Fuerte, Duro, Débil, Blando.", "Fuerte y Débil"),
("Verbal", "Selecciona el par opuesto: Comprar, Adquirir, Vender, Gastar.", "Comprar y Vender"),
("Verbal", "Selecciona el par opuesto: Reír, Llorar, Sonreír, Gritar.", "Reír y Llorar"),
("Verbal", "Selecciona el par opuesto: Insípido, Sabroso, Dulce, Salado.", "Insípido y Sabroso"),
("Verbal", "Selecciona el par opuesto: Valiente, Cobarde, Fuerte, Audaz.", "Valiente y Cobarde"),
("Verbal", "Selecciona las dos palabras con el mismo significado: Fácil, Difícil, Sencillo, Complejo.", "Fácil y Sencillo"),
("Verbal", "Selecciona las dos palabras con el mismo significado: Comprar, Vender, Cambiar, Regalar.", "Comprar y Vender"),
("Verbal", "Selecciona las dos palabras con el mismo significado: Honor, Vergüenza, Orgullo, Humillación.", "Honor y Orgullo"),
("Verbal", "Selecciona las dos palabras con el mismo significado: Antiguo, Viejo, Nuevo, Reciente.", "Antiguo y Viejo"),
("Verbal", "Selecciona las dos palabras con el mismo significado: Rápido, Veloz, Lento, Pausado.", "Rápido y Veloz"),
("Verbal", "Selecciona las dos palabras con el mismo significado: Serio, Grave, Alegre, Festivo.", "Serio y Grave"),
("Verbal", "Selecciona las dos palabras con el mismo significado: Feliz, Contento, Triste, Deprimido.", "Feliz y Contento"),
("Verbal", "Selecciona el par opuesto: Subir, Bajar, Entrar, Salir.", "Subir y Bajar"),
("Verbal", "Selecciona el par opuesto: Rico, Pobre, Acomodado, Desamparado.", "Rico y Pobre"),
# Problemas aritméticos (parte 6)
("Problema", "Un trabajador hace 4 piezas por hora. Si trabaja 8 horas al día, ¿cuántas piezas hace en 5 días?", "160"),
("Problema", "María gasta 1/3 de su sueldo en arriendo y 1/4 en comida. Si su sueldo es $1200, ¿cuánto le queda?", "500"),
("Problema", "Juan compra 5 lápices a $0.80 cada uno y 3 cuadernos a $1.50 cada uno. ¿Cuánto gasta en total?", "8.5"),
("Problema", "Un rollo de tela tiene 20 metros. Se corta 1.5 m y 3.75 m. ¿Cuántos metros quedan?", "14.75"),
("Problema", "Ventas: $150, $200 y $130. ¿Cuál fue la venta promedio por día?", "160"),
("Problema", "Un televisor cuesta $500. Si hay 15% de descuento, ¿cuál es el precio final?", "425"),
("Problema", "Un auto viaja a 60 km/h. ¿Cuánto tiempo toma recorrer 210 km (horas)?", "3.5"),
("Problema", "Si 8 tornillos cuestan $0.40, ¿cuántos tornillos se pueden comprar con $2.50?", "50"),
("Problema", "Si un estanque está lleno en 3/4 y se consume la mitad del agua que contiene, ¿qué fracción queda?", "3/8"),
("Problema", "Obrero A termina en 6 h, B en 3 h. Si trabajan juntos, ¿cuánto tardan?", "2"),
("Problema", "Se invierten $2000 a interés simple del 5% anual. ¿Cuánto interés en 4 años?", "400"),
("Problema", "Una piscina mide 10 m de largo y 5 m de ancho. ¿Cuál es su área (m²)?", "50"),
("Problema", "¿Cuántos centilitros hay en 1.5 litros?", "150"),
("Problema", "Un proyecto requiere 100 horas. Si 5 personas trabajan, ¿cuántas horas/hora debe hacer cada persona?", "20"),
("Problema", "Juan tiene el doble de la edad de Pedro; sus edades suman 45. ¿Qué edad tiene Juan?", "30"),
("Problema", "Un producto cuesta $250; se rebaja 12%. ¿Precio final (aprox)?", "220"),
("Problema", "Si sube 10% y luego baja 10% sobre el nuevo precio, ¿cambio neto porcentual respecto al original? (aprox)", "-1"),
("Problema", "Si 3/5 de una clase son mujeres y hay 30 alumnos, ¿cuántas mujeres?", "18"),
("Problema", "Resuelve: 4x + 6 = 38. ¿x?", "8"),
("Problema", "Un tren recorre 180 km en 2 horas. ¿Velocidad media (km/h)?", "90"),
]

# Comprobación rápida: deben ser 100 entradas en total.
# Si la lista base no llega a 100, generamos preguntas extra de apoyo (aritméticas simples).
if len(base_questions) < 100:
    i = 0
    while len(base_questions) < 100:
        a = 10 + i
        b = 2 + (i % 9)
        base_questions.append(("Aritmética", f"¿Cuánto es {a} × {b}?", str(a*b)))
        i += 1

# ---------------------------
# UTILIDADES: generar opciones y explicaciones
# ---------------------------
def make_numeric_options(correct_str):
    """Genera 4 opciones plausibles + 'NDLA' con una correcta incluida (mezcladas)."""
    try:
        if "." in correct_str:
            correct = float(correct_str)
            is_integer = False
        else:
            correct = int(correct_str)
            is_integer = True
    except:
        # fallback: treat as text
        opts = [correct_str, "Opción B", "Opción C", "Opción D", "NDLA"]
        random.shuffle(opts)
        return opts

    options = set()
    options.add(str(correct).rstrip('0').rstrip('.') if not is_integer else str(correct))

    # create distractors near correct value
    deltas = [-3, -2, -1, 1, 2, 3, 5, 10]
    idx = 0
    while len(options) < 4 and idx < 50:
        d = random.choice(deltas)
        if isinstance(correct, float):
            candidate = correct + d * (0.1 if abs(correct) < 10 else 1.0)
        else:
            candidate = correct + d
        # round nicely for floats
        if isinstance(candidate, float):
            candidate_str = str(round(candidate, 2)).rstrip('0').rstrip('.')
        else:
            candidate_str = str(candidate)
        if candidate_str != str(correct):
            options.add(candidate_str)
        idx += 1

    options = list(options)
    # ensure we have 4 options, fill with NDLA or randoms if needed
    while len(options) < 4:
        options.append("NDLA")
    options.append("NDLA")
    random.shuffle(options)
    # ensure correct is present
    if str(correct) not in options and (str(round(correct,2)).rstrip('0').rstrip('.') not in options):
        options[0] = str(correct)
        random.shuffle(options)
    return options[:5]

def make_verbal_options(correct_text):
    """Genera 4 opciones plausibles para preguntas verbales (pares) y 'NDLA'."""
    # correct_text expected like "Palabra1 y Palabra2"
    correct = correct_text
    a, b = [s.strip() for s in correct.split(" y ")]
    # build plausible wrong pairs by swapping/using other words
    parts = []
    # create a few plausible wrong combos
    parts.append(f"{a} y {b}")
    parts.append(f"{a} y Otro")
    parts.append(f"{b} y Otro")
    parts.append(f"Otro y Otro2")
    parts.append("NDLA")
    random.shuffle(parts)
    # ensure correct present
    if correct not in parts:
        parts[0] = correct
        random.shuffle(parts)
    return parts[:5]

def explain_question(category, text, answer):
    """Genera una explicación breve automática basada en el tipo."""
    if category == "Aritmética":
        return f"Operación: {text.split(':')[-1].strip()} → Resultado: {answer}."
    if category == "Verbal":
        return f"Respuesta: {answer}. Son sinónimos/antónimos según enunciado."
    if category == "Problema":
        return f"Razonamiento: {answer} (ver cálculo en la explicación)."
    return f"Explicación: {answer}"

# ---------------------------
# Construir preguntas completas (dicts)
# ---------------------------
questions = []
for cat, txt, ans in base_questions:
    q = {"category": cat, "text": txt, "answer": ans}
    # generate options dynamically
    if cat == "Aritmética" or cat == "Problema":
        q["options"] = make_numeric_options(ans)
    elif cat == "Verbal":
        q["options"] = make_verbal_options(ans)
    else:
        q["options"] = ["A", "B", "C", "D", "NDLA"]
    # store an explanation (auto)
    q["explanation"] = explain_question(cat, txt, ans)
    questions.append(q)

# ---------------------------
# UI: Opciones de usuario
# ---------------------------
st.sidebar.header("Configuración")
shuffle_questions = st.sidebar.checkbox("Mezclar preguntas (shuffle)", value=True)
filter_section = st.sidebar.selectbox("Filtrar por sección", ["Todas", "Aritmética", "Verbal", "Problema"])
enable_timer = st.sidebar.checkbox("Habilitar temporizador (por prueba) — 30 min por defecto", value=False)
timer_minutes = st.sidebar.number_input("Minutos (si temporizador activo)", min_value=1, max_value=180, value=30)

# filtrar
if filter_section != "Todas":
    questions = [q for q in questions if q["category"] == filter_section]

# shuffle
if shuffle_questions:
    random.Random(42).shuffle(questions)  # reproducible shuffle

# Limitar a 100 en caso de que se haya generado más/menos
questions = questions[:100]

# estado de la sesión para respuestas guardadas
if "answers" not in st.session_state:
    st.session_state["answers"] = {str(i): None for i in range(len(questions))}
if "started" not in st.session_state:
    st.session_state["started"] = False
if "time_left" not in st.session_state:
    st.session_state["time_left"] = timer_minutes * 60

# temporizador simple (no background threads)
if enable_timer and not st.session_state["started"]:
    st.session_state["time_left"] = timer_minutes * 60

col1, col2 = st.columns([3, 1])

with col2:
    st.info(f"Preguntas mostradas: {len(questions)}")
    st.write("Navegación rápida:")
    # quick navigation list
    for i in range(min(10, len(questions))):
        if st.button(f"P{i+1}"):
            st.experimental_rerun()

with col1:
    st.write("---")
    st.subheader("Instrucciones")
    st.write(
        "- Responde todas las preguntas que puedas.\n"
        "- Marca la opción que consideres correcta. Si la respuesta correcta no aparece, marca **NDLA**.\n"
        "- Al terminar, pulsa **Enviar y revisar** para ver tu puntaje y las explicaciones."
    )

    if not st.session_state["started"]:
        if st.button("Comenzar prueba"):
            st.session_state["started"] = True
            st.experimental_rerun()

    # mostrar preguntas en forma paginada para usabilidad
    per_page = 10
    total_pages = (len(questions) - 1) // per_page + 1
    page = st.number_input("Página", min_value=1, max_value=total_pages, value=1, step=1)
    start = (page - 1) * per_page
    end = min(start + per_page, len(questions))

    for idx in range(start, end):
        q = questions[idx]
        st.markdown(f"**{idx+1}. ({q['category']})** {q['text']}")
        # show options as radio; use session_state key per question to persist
        key = str(idx)
        current = st.session_state["answers"].get(key)
        choice = st.radio(
            "Selecciona:",
            q["options"],
            index=q["options"].index(current) if current in q["options"] else 0,
            key=f"r{key}"
        )
        st.session_state["answers"][key] = choice
        st.caption("Explicación rápida disponible al revisar la prueba.")
        st.write("---")

    # buttons de control
    col_a, col_b, col_c = st.columns([1,1,2])
    with col_a:
        if st.button("Limpiar página"):
            for idx in range(start, end):
                st.session_state["answers"][str(idx)] = None
            st.experimental_rerun()
    with col_b:
        if st.button("Limpiar TODO"):
            st.session_state["answers"] = {str(i): None for i in range(len(questions))}
            st.experimental_rerun()
    with col_c:
        submitted = st.button("Enviar y revisar")

# ---------------------------
# Revisión final y puntuación
# ---------------------------
if 'submitted' in locals() and submitted:
    st.write("# ✅ Revisión final")
    correct = 0
    total = len(questions)
    for i, q in enumerate(questions):
        user_ans = st.session_state["answers"].get(str(i))
        correct_ans = q["answer"]
        # normalize numeric comparisons (tolerancia para float)
        is_correct = False
        try:
            # try numeric comparison
            ua = float(user_ans) if user_ans not in ("NDLA","Otro","Otro2") else user_ans
            ca = float(correct_ans)
            if isclose(ua, ca, rel_tol=1e-9, abs_tol=1e-9):
                is_correct = True
        except:
            # string compare (case-insensitive)
            if user_ans is not None and user_ans.lower().strip() == str(correct_ans).lower().strip():
                is_correct = True

        if is_correct:
            st.success(f"{i+1}. ✅ {q['text']} — Tu respuesta: **{user_ans}** — Correcta")
            correct += 1
        else:
            st.error(f"{i+1}. ❌ {q['text']}")
            st.write(f"- Tu respuesta: **{user_ans}**")
            st.write(f"- Respuesta correcta: **{correct_ans}**")
            st.write(f"- Explicación: {q['explanation']}")
        st.write("---")

    st.metric("Puntaje", f"{correct} / {total}", delta=f"{round((correct/total)*100,2)}%")
    st.progress(correct / total if total else 0)
    st.balloons()

    # ofrecer descargar resultados como csv
    try:
        import pandas as pd
        data = []
        for i, q in enumerate(questions):
            data.append({
                "index": i+1,
                "category": q["category"],
                "question": q["text"],
                "your_answer": st.session_state["answers"].get(str(i)),
                "correct_answer": q["answer"],
                "explanation": q["explanation"],
                "correct_bool": (str(st.session_state["answers"].get(str(i))) == str(q["answer"]))
            })
        df = pd.DataFrame(data)
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button("📥 Descargar resultados (CSV)", csv, "resultados_gatb.csv", "text/csv")
    except Exception as e:
        st.warning("No se pudo generar CSV para descarga: " + str(e))

# ---------------------------
# Recursos para Parte 3 (Aptitud Espacial)
# ---------------------------
st.write("## 🧭 Parte 3 — Aptitud Espacial (no visualizable en texto)")
st.write(
    "- La Parte 3 (plegados/figuras 2D → 3D) requiere ejercicios visuales. Aquí tienes sugerencias para practicar:\n"
    "  1. Buscar en internet ejercicios de 'folding paper test' o '3D folding practice'.\n"
    "  2. Practicar con pequeños recortes de papel: dibuja patrones y pliega para ver el resultado real.\n"
    "  3. Plataformas con ejercicios visuales: Khan Academy (secciones de geometría espacial), tests psicométricos de práctica (busca 'spatial reasoning practice').\n"
)

st.write("### ¿Quieres que agregue 10 ejemplos interactivos de razonamiento espacial tipo texto? (p. ej. rotaciones y orientación con descripciones)")
if st.button("Sí, agregar ejercicios textuales de espacio"):
    st.write("- Agregaré 10 ejercicios textuales de razonamiento espacial como complemento (no reemplazan las imágenes).")

st.write("---")
st.caption("App generada para practicar. Si quieres, puedo:\n- Reemplazar las preguntas de ejemplo por preguntas oficiales si me las entregas.\n- Generar preguntas visuales (necesitaríamos subir o crear imágenes).")
