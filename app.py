
import streamlit as st
import google.generativeai as genai
from PIL import Image

genai.configure(api_key="AIzaSyDeXDp73O312PRHmYj_KBYuPU8ca_8QAaY")
model = genai.GenerativeModel("gemini-2.5-flash")

st.set_page_config(page_title="Kalori Hesaplayıcı", page_icon="🍽️", layout="centered")

st.markdown("""
    <style>
    .main { background-color: #f9f6f1; }
    .stButton>button {
        background-color: #e07b39;
        color: white;
        border-radius: 10px;
        width: 100%;
        font-size: 18px;
        padding: 10px;
        border: none;
    }
    .stButton>button:hover { background-color: #c4622a; }
    .result-box {
        background-color: #fff8f0;
        border-left: 5px solid #e07b39;
        padding: 15px;
        border-radius: 8px;
        margin-top: 10px;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🍽️ Yemek Kalori Hesaplayıcı")
st.caption("Fotoğraf yükle, kalori ve besin değerlerini anında öğren.")
st.divider()

foto = st.file_uploader("📷 Yemek fotoğrafı seç", type=["jpg", "jpeg", "png"])

if foto:
    img = Image.open(foto)
    st.image(img, use_container_width=True)
    st.divider()

    if st.button("🔍 Analiz Et"):
        with st.spinner("Yemeğin analiz ediliyor..."):
            result = model.generate_content([
                """
                Bu yemek fotoğrafını analiz et.
                Eğer Türk yemeği ise Türk mutfağı porsiyonlarına göre hesapla.
                Yabancı yemekse genel porsiyona göre hesapla.

                Türkçe olarak şunları ver:
                - Yemeğin adı
                - Tahmini porsiyon (gram)
                - Kalori (kcal)
                - Protein (g)
                - Karbonhidrat (g)
                - Yağ (g)
                - Kısa sağlık notu (1 cümle)
                """,
                img
            ])

        st.markdown(f'''<div class="result-box">{result.text}</div>''', unsafe_allow_html=True)

        col1, col2, col3 = st.columns(3)
        col1.metric("Durum", "✅ Tamamlandı")
        col2.metric("Model", "Gemini 2.5")
        col3.metric("Dil", "Türkçe")
