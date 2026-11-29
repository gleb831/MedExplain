import streamlit as st
from langchain_gigachat.chat_models import GigaChat

st.set_page_config(
page_title="MedExplain",
page_icon="💜",
layout="wide"
)

# Оформление

st.markdown("""
<style>

.stApp {
background: linear-gradient(
135deg,
#F5F3FF,
#EFF6FF
);
}

[data-testid="stSidebar"] {
background: white;
}

h1 {
color: #8069CF;
}

div.stButton > button {
background: #8975D5;
color: white;
border-radius: 12px;
border: none;
height: 45px;
}

div.stButton > button:hover {
background: #7560C0;
color: white;
}

</style>
""", unsafe_allow_html=True)


# Боковое меню

with st.sidebar:

    st.title("💜 MedExplain")

st.caption(
"Медицинские данные. "
"Понятные объяснения."
)

st.divider()

st.write("🏠 Главная")
st.write("🧪 Результаты анализов")
st.write("💬 Объяснение")
st.write("⚖️ Сравнение моделей")
st.write("📚 Источники")
st.write("ℹ️ О проекте")


# Главная страница

st.title("Добро пожаловать в MedExplain! 💜")

st.write(
"Ваш интеллектуальный помощник "
"для понимания лабораторных исследований."
)

st.write("")

# Карточки

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Разделы", "6")

with col2:
    st.metric("Режимы ИИ", "2")

with col3:
    st.metric("Формат", "Онлайн")

    st.divider()

# Загрузка анализов

st.subheader("📄 Загрузка результатов")

st.write(
"Загрузите лабораторный отчёт "
"для дальнейшего объяснения."
)

uploaded_file = st.file_uploader(
"Выберите PDF-файл",
type=["pdf"]
)

st.divider()

# Ручной ввод

st.subheader("🧪 Или введите показатель вручную")

name = st.text_input(
"Название показателя",
placeholder="Например, гемоглобин"
)

value = st.text_input(
"Полученный результат",
placeholder="Например, 112"
)

unit = st.text_input(
"Единица измерения",
placeholder="Например, г/л"
)

reference = st.text_input(
"Референсный диапазон",
placeholder="Например, 120–150 г/л"
)

mode = st.radio(
"Выберите режим ИИ",
[
"Обычная LLM",
"LLM + медицинская база знаний"
]
)
# ... (ваши поля ввода name, value, unit, reference, mode) ...

if st.button("💜 Объяснить результат"):
    if name and value and unit and reference:
        st.success("Данные готовы к обработке!")
        st.write("Показатель:", name)
        st.write("Значение:", value, unit)
        st.write("Референс:", reference)
        st.write("Режим:", mode)

    # --- НАЧАЛО БЛОКА GIGACHAT ---
    giga = GigaChat(
    credentials="MDFhMjI2NmItMzcxMi03ZjE2LTg3MWQtNzE2MWNhNzI3NzE3OmQ4NWQ1ZTA3LTBlZjMtNGZmMC1iNzk5LTMxOTljZDA4NGIyOQ==", # <-- ВСТАВЬТЕ СЮДА ВАШ КЛЮЧ
    verify_ssl_certs=False,
    model="GigaChat-2",
    )

    prompt = f"Объясни простым языком результат анализа: {name} = {value} {unit}. Референсный интервал: {reference}. Что это значит для пациента?"

    with st.spinner("ИИ думает..."):
        try:
            response = giga.invoke(prompt)
            st.markdown("### 🤖 Объяснение ИИ:")
            st.success(response.content)
        except Exception as e:
            st.error(f"Ошибка ИИ: {e}")
    # --- КОНЕЦ БЛОКА GIGACHAT ---

else:
    st.warning("Заполните все поля.")

st.divider()

st.caption(
"MedExplain не устанавливает диагнозы, "
"не назначает лечение и не заменяет врача."
)