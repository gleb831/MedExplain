import streamlit as st
from langchain_gigachat.chat_models import GigaChat

st.set_page_config(
page_title="MedExplain",
page_icon="💜",
layout="wide"
)
if 'ai_response' not in st.session_state:
    st.session_state['ai_response'] = None
if 'name' not in st.session_state:
    st.session_state['name'] = ""
    st.session_state['value'] = ""
    st.session_state['unit'] = ""
    st.session_state['reference'] = ""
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

    page = st.radio(
    "Навигация",
    ["🏠 Главная", "🧪 Результаты анализов", "💬 Объяснение",
    "⚖️ Сравнение моделей", "📚 Источники", "ℹ️ О проекте"]
    )


# Главная страница
if page == "🏠 Главная":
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
            st.session_state['name'] = name
            st.session_state['value'] = value
            st.session_state['unit'] = unit
            st.session_state['reference'] = reference
            st.write("Показатель:", name)
            st.write("Значение:", value, unit)
            st.write("Референс:", reference)
            st.write("Режим:", mode)

           
        # --- НАЧАЛО БЛОКА GIGACHAT ---
        giga = GigaChat(
        credentials=st.secrets["GIGA_KEY"], # <-- ВСТАВЬТЕ СЮДА ВАШ КЛЮЧ
        verify_ssl_certs=False,
        model="GigaChat-2",
        )

        prompt = f"Объясни простым языком результат анализа: {name} = {value} {unit}. Референсный интервал: {reference}. Что это значит для пациента?"

        with st.spinner("ИИ думает..."):
            try:
                response = giga.invoke(prompt)
                st.markdown("### 🤖 Объяснение ИИ:")
                st.session_state['ai_response'] = response.content
                st.success(response.content)
            except Exception as e:
                st.error(f"Ошибка ИИ: {e}")
        # --- КОНЕЦ БЛОКА GIGACHAT ---
   
elif page == "ℹ️ О проекте":
        st.title("ℹ️ О проекте MedExplain")
        st.write("""
        **MedExplain** — это интеллектуальный помощник, созданный для того, чтобы сделать
        медицинские данные понятными для каждого.

        Мы верим, что знание — это лучший инструмент для заботы о своем здоровье.
        Наше приложение не просто переводит сложные термины на простой язык, но и
        помогает понять, на что стоит обратить внимание.

        **Технологии проекта:**
        * Язык программирования: Python
        * Веб-фреймворк: Streamlit
        * Искусственный интеллект: GigaChat API (Сбер)
        * Библиотека для работы с ИИ: LangChain

        **Автор проекта:** Глеб Алексеевич, 2026 год.
        """)

elif page == "📚 Источники":
    st.title("📚 Источники данных")
    st.write("Достоверность — наш главный приоритет. При объяснении результатов мы опираемся на:")

    st.markdown("""
    * **Справочники лабораторных анализов:** Референсные значения сверяются с актуальными клиническими рекомендациями.
    * **База знаний GigaChat:** Модель обучена на большом объеме проверенной медицинской литературы.
    * **Всемирная организация здравоохранения (ВОЗ):** Общие принципы и нормы здоровья.
    """)

    st.info("⚠️ Обратите внимание: нормы могут незначительно отличаться в зависимости от лаборатории и оборудования. Всегда сверяйтесь с референсными значениями, указанными в вашем бланке.")
    
if page == "🧪 Результаты анализов":
        st.title("🧪 Результаты анализов")
        st.write("Здесь вы можете увидеть сводку по введенным вами данным.")



# Проверяем, есть ли сохраненные данные
        if st.session_state['name']:
                    st.success(f"**Показатель:** {st.session_state['name']}")
                    st.write(f"**Ваше значение:** {st.session_state['value']} {st.session_state['unit']}")
                    st.write(f"**Референсный интервал:** {st.session_state['reference']}")

                    st.divider()
                    st.write("📊 *В будущих версиях здесь появится удобный график.*")
        else:
            st.info("Вы еще не ввели показатели. Перейдите на вкладку '🏠 Главная'.")


if page == "⚖️ Сравнение моделей":
        st.title("⚖️ Сравнение моделей")
        st.write("MedExplain позволяет увидеть разницу между разными подходами к объяснению анализов.")

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("🤖 Обычная LLM")
            st.write("""
* **Плюсы:** Быстро, умеет поддерживать диалог.
* **Минусы:** Может «галлюцинировать» (выдумывать факты), не всегда учитывает медицинский контекст.
* **Как работает:** Отвечает на основе общих знаний, полученных при обучении.
""")

        with col2:
            st.subheader("🧠 LLM + Мед. база")
            st.write("""
* **Плюсы:** Высокая точность, опора на факты, учитывает нормы из вашего бланка.
* **Минусы:** Требует больше времени на обработку.
* **Как работает:** Сначала ищет информацию в проверенной базе знаний, а затем формулирует ответ.
""")

if page == "💬 Объяснение":
    st.title("💬 Объяснение")
    st.write("Здесь мы сохраняем историю ваших запросов.")

    if st.session_state['ai_response']:
        st.success("**Ваш последний запрос:**")
        st.write(st.session_state['ai_response'])
    else:
        st.info("📝 **История пуста.** Как только вы нажмете кнопку «Объяснить результат» на главной странице, диалог с ИИ появится здесь.")

st.divider()

st.caption(
"MedExplain не устанавливает диагнозы, "
"не назначает лечение и не заменяет врача."
)