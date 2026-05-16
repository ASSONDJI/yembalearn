import streamlit as st
import pandas as pd
from utils.data_loader import get_image, get_audio

def render(df_egra, cache_img):
    st.markdown('<div class="section-title">Vocabulaire Yemba complet</div>',
                unsafe_allow_html=True)

    THEMES = list(df_egra["Centre_FR"].unique())
    theme  = st.selectbox("Filtrer par theme :", ["Tous les themes"] + THEMES)
    mots   = df_egra if theme == "Tous les themes" \
             else df_egra[df_egra["Centre_FR"] == theme]

    st.markdown(f"{len(mots)} mots")
    st.markdown("<br>", unsafe_allow_html=True)

    for _, row in mots.iterrows():
        col_img, col_info, col_audio = st.columns([2, 3, 2])
        img_url = get_image(cache_img, row["French"])
        audio   = get_audio(row.get("audio_path"))

        with col_img:
            if img_url:
                st.image(img_url, use_container_width=True)

        with col_info:
            st.markdown(f"""
            <div class="word-card" style="height:160px;justify-content:center">
                <div class="word-yemba">{row['Yemba']}</div>
                <div class="word-phon">{row.get('Phonetique','')}</div>
                <div class="word-fr">Francais : <strong>{row['French']}</strong></div>
                <div class="word-en">Anglais : {row['English']}</div>
                <span class="word-theme">{row['Centre_FR']}</span>
            </div>""", unsafe_allow_html=True)

        with col_audio:
            st.markdown("""
            <div style="height:160px;background:white;border-radius:16px;
                        box-shadow:0 2px 10px rgba(0,0,0,0.06);
                        display:flex;flex-direction:column;
                        align-items:center;justify-content:center;padding:16px">
                <div style="font-size:0.8em;font-weight:700;color:#aaa;
                            text-transform:uppercase;letter-spacing:1px;
                            margin-bottom:10px">Prononciation</div>
            """, unsafe_allow_html=True)
            if audio:
                st.audio(audio, format="audio/wav")
            else:
                st.caption("Non disponible")
            st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
