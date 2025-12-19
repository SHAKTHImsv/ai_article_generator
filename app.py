import streamlit as st
from groq import Groq

# =====================================================
# 🔑 GROQ API KEY (HARDCODED AS REQUESTED)
# =====================================================
GROQ_API_KEY = ""

llm = Groq(api_key=GROQ_API_KEY)

MODEL_NAME = "llama-3.1-8b-instant"

# =====================================================
# 🎨 STREAMLIT PAGE CONFIG
# =====================================================
st.set_page_config(
    page_title="AI Article Generator",
    page_icon="🧠",
    layout="centered"
)

# =====================================================
# 🌈 CUSTOM CSS
# =====================================================
st.markdown("""
<style>
body {
    background-color: #0f172a;
}
.main {
    background-color: #0f172a;
}
h1, h2, h3 {
    color: #38bdf8;
    text-align: center;
}
p, label {
    color: #e5e7eb;
}
.stTextInput input, .stTextArea textarea {
    background-color: #020617;
    color: white;
    border-radius: 10px;
}
.stButton button {
    background: linear-gradient(90deg, #38bdf8, #818cf8);
    color: black;
    border-radius: 12px;
    font-size: 16px;
    padding: 10px 24px;
}
.stButton button:hover {
    transform: scale(1.05);
}
.output-box {
    background-color: #020617;
    padding: 25px;
    border-radius: 15px;
    color: #e5e7eb;
    margin-top: 20px;
    line-height: 1.7;
}
.output-box h2 {
    color: #38bdf8;
}
.output-box h3 {
    color: #7dd3fc;
}
.output-box ul {
    padding-left: 20px;
}
.output-box li {
    margin-bottom: 8px;
}
</style>
""", unsafe_allow_html=True)

# =====================================================
# 🧠 HEADER
# =====================================================
st.markdown("<h1>🧠 AI Article Generator</h1>", unsafe_allow_html=True)
st.markdown(
    "<p style='text-align:center;'>An automation for the creation.</p>",
    unsafe_allow_html=True
)

# =====================================================
# ✍️ INPUTS
# =====================================================
topic = st.text_input(
    "📌 Article Topic",
    placeholder="e.g. Artificial Intelligence in Healthcare"
)

col1, col2 = st.columns(2)

with col1:
    tone = st.selectbox(
        "🎭 Tone",
        ["Informative", "Professional", "Casual", "Persuasive", "Creative"]
    )

with col2:
    length = st.selectbox(
        "📏 Length",
        ["Short (300 words)", "Medium (600 words)", "Long (1000+ words)"]
    )

keywords = st.text_area(
    "🔑 Keywords (optional)",
    placeholder="AI, machine learning, healthcare innovation"
)

# =====================================================
# 🚀 GENERATE BUTTON
# =====================================================
generate = st.button("✨ Generate Article")

# =====================================================
# 🧾 GENERATION LOGIC (HTML OUTPUT)
# =====================================================
if generate:
    if not topic.strip():
        st.warning("⚠️ Please enter an article topic.")
    else:
        with st.spinner("🧠 LLaMA is writing your article..."):
            prompt = f"""
Write a {tone.lower()} article in **HTML format only**.

Topic: {topic}
Target Length: {length}
Keywords: {keywords}

HTML Requirements:
- Wrap everything inside <article>
- Use <h2> for main sections
- Use <h3> for sub-sections
- Use <p> for paragraphs
- Use <ul><li> for lists if helpful
- NO markdown
- NO code blocks
- NO explanations outside HTML
- Clean, blog-ready HTML

Structure:
1. Strong introduction
2. Well-organized body with headings
3. Clear conclusion
"""

            try:
                response = llm.chat.completions.create(
                    model=MODEL_NAME,
                    messages=[
                        {"role": "system", "content": "You are a professional article writer who outputs clean HTML."},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.7,
                    max_tokens=2048
                )

                article_html = response.choices[0].message.content

                st.markdown("## 📝 Generated Article")
                st.markdown(
                    f"<div class='output-box'>{article_html}</div>",
                    unsafe_allow_html=True
                )

            except Exception as e:
                st.error(f"❌ Error: {e}")

# =====================================================
# 👣 FOOTER
# =====================================================
st.markdown("""
<hr>
<p style="text-align:center; color:#94a3b8;">
Built with ❤️ by Shakthivishwa
</p>
""", unsafe_allow_html=True)
