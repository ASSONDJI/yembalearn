import streamlit as st
import pandas as pd
from utils.data_loader import get_image, get_audio, COULEURS

def render(df_egra, cache_img):

    THEMES = list(df_egra["Centre_FR"].unique())

    # Initialiser la vue
    if "vue_lecon" not in st.session_state:
        st.session_state.vue_lecon = "liste"

    # ── VUE LISTE — choix du theme ───────────────────────
    if st.session_state.vue_lecon == "liste":

        st.markdown("""
        <div style="font-size:1.4em;font-weight:800;color:#1A1A1A;
                    margin-bottom:8px;border-left:5px solid #58CC02;
                    padding-left:12px">
            Choisir une lecon
        </div>
        <p style="color:#888;margin-bottom:20px">
            Selectionne un theme pour commencer ta lecon
        </p>""", unsafe_allow_html=True)

        cols = st.columns(4)
        for i,(theme,coul) in enumerate(zip(THEMES,COULEURS)):
            nb   = len(df_egra[df_egra["Centre_FR"]==theme])
            with cols[i%4]:
                st.markdown(f"""
                <div style="background:white;border-radius:16px;padding:20px;
                            box-shadow:0 3px 12px rgba(0,0,0,0.07);
                            border-top:4px solid {coul};text-align:center;
                            margin-bottom:8px">
                    <div style="font-size:1em;font-weight:800;color:#1A1A1A">
                        {theme}
                    </div>
                    <div style="font-size:0.85em;font-weight:700;
                                color:{coul};margin-top:4px">
                        {nb} mots
                    </div>
                </div>""", unsafe_allow_html=True)
                if st.button("Commencer", key=f"liste_theme_{i}",
                              use_container_width=True):
                    st.session_state.theme_actif = theme
                    st.session_state.lecon_idx   = 0
                    st.session_state.vue_lecon   = "detail"
                    st.rerun()

    # ── VUE DETAIL — lecon mot par mot ──────────────────
    else:
        theme = st.session_state.get("theme_actif", THEMES[0])
        mots  = df_egra[df_egra["Centre_FR"]==theme].reset_index(drop=True)
        idx   = st.session_state.get("lecon_idx", 0)
        mot   = mots.iloc[idx]
        total = len(mots)
        prog  = int((idx+1)/total*100)

        # Header avec bouton retour
        col_back, col_title = st.columns([1,5])
        with col_back:
            if st.button("Retour aux lecons"):
                st.session_state.vue_lecon = "liste"
                st.rerun()
        with col_title:
            st.markdown(f"""
            <div style="font-size:1.3em;font-weight:800;color:#1A1A1A">
                {theme}
            </div>""", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # Progression
        st.markdown(f"""
        <div class="prog-wrap">
            <div class="prog-info">
                <span>Mot {idx+1} / {total}</span>
                <span>{prog}%</span>
            </div>
            <div class="prog-bg">
                <div class="prog-fg" style="width:{prog}%"></div>
            </div>
        </div>""", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # Carte principale
        img_url = get_image(cache_img, mot["French"])
        audio   = get_audio(mot.get("audio_path"))

        col_img, col_info, col_audio = st.columns([2,3,2])

        with col_img:
            if img_url:
                st.image(img_url, use_container_width=True)
            else:
                st.markdown("""
                <div style="height:200px;background:#f0f4f8;
                            border-radius:12px;display:flex;
                            align-items:center;justify-content:center;
                            color:#ccc;font-size:2em">?</div>
                """, unsafe_allow_html=True)

        with col_info:
            st.markdown(f"""
            <div class="word-card" style="height:200px;
                                          justify-content:center">
                <div class="word-yemba">{mot['Yemba']}</div>
                <div class="word-phon">{mot.get('Phonetique','')}</div>
                <div class="word-fr">
                    Francais : <strong>{mot['French']}</strong>
                </div>
                <div class="word-en">Anglais : {mot['English']}</div>
                <span class="word-theme">{mot['Centre_FR']}</span>
            </div>""", unsafe_allow_html=True)

        with col_audio:
            st.markdown("""
            <div style="height:200px;background:white;border-radius:16px;
                        box-shadow:0 2px 10px rgba(0,0,0,0.06);
                        display:flex;flex-direction:column;
                        align-items:center;justify-content:center;
                        padding:16px;text-align:center">
                <div style="font-size:0.8em;font-weight:700;color:#aaa;
                            text-transform:uppercase;letter-spacing:1px;
                            margin-bottom:12px">Prononciation</div>
            """, unsafe_allow_html=True)
            if audio:
                st.audio(audio, format="audio/wav")
            else:
                st.caption("Non disponible")
            st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # Navigation
        nav1,nav2,nav3 = st.columns([1,1,1])
        with nav1:
            if idx > 0:
                if st.button("Precedent",
                              use_container_width=True):
                    st.session_state.lecon_idx -= 1
                    st.rerun()
        with nav2:
            if idx < total-1:
                if st.button("Mot suivant", type="primary",
                              use_container_width=True):
                    st.session_state.lecon_idx += 1
                    st.rerun()
            else:
                st.success(f"Lecon terminee — {total} mots appris !")
        with nav3:
            if st.button("Aller au Quiz", type="primary",
                          use_container_width=True):
                st.session_state.quiz_theme      = theme
                st.session_state.quiz_idx        = 0
                st.session_state.repondu         = False
                st.session_state.choix_ordre     = None
                st.session_state.quiz_theme_prec = ""
                st.session_state.nav_page        = "Quiz"
                st.rerun()
