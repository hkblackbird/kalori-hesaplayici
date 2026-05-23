import streamlit as st
import google.generativeai as genai
from PIL import Image

genai.configure(api_key=st.secrets["AIzaSyDeXDp73O312PRHmYj_KBYuPU8ca_8QAaY"])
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

    porsiyon = st.number_input("Porsiyon (gram) — boş bırakırsan AI tahmin eder", min_value=0, max_value=2000, value=0, step=10)

    if st.button("🔍 Analiz Et"):
        if porsiyon > 0:
            porsiyon_text = f"Kullanıcı {porsiyon} gram yediğini belirtiyor. Buna göre kesin kalori hesapla."
        else:
            porsiyon_text = "Porsiyonu fotoğraftan tahmin et."

        with st.spinner("Yemeğin analiz ediliyor..."):
            result = model.generate_content([
                f"""
                Bu yemek fotoğrafını analiz et.
                Eğer Türk yemeği ise Türk mutfağı porsiyonlarına göre hesapla.
                Yabancı yemekse genel porsiyona göre hesapla.
                {porsiyon_text}

                Türkçe olarak şunları ver:
                - Yemeğin adı
                - Porsiyon (gram)
                - Kalori (kcal)
                - Protein (g)
                - Karbonhidrat (g)
                - Yağ (g)
                - Kısa sağlık notu (1 cümle)
                """,
                img
            ])

        st.markdown(f'<div class="result-box">{result.text}</div>', unsafe_allow_html=True)
