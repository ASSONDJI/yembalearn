import streamlit as st
import pandas as pd
import random
from utils.data_loader import get_image, get_audio, ENCOURAGEMENTS_OK, ENCOURAGEMENTS_KO

def render(df_egra, cache_img):
    st.markdown('<div class="section-title">Quiz interactif</div>',
                unsafe_allow_html=True)

    THEMES = list(df_egra["Centre_FR"].unique())

    col_s1,col_s2 = st.columns(2)
    with col_s1:
        theme_defaut = st.session_state.get("quiz_theme", THEMES[0])
        idx_defaut   = THEMES.index(theme_defaut) if theme_defaut in THEMES else 0
        quiz_theme   = st.selectbox("Theme :", THEMES,
                                     index=idx_defaut, key="sel_quiz")
    with col_s2:
        mode = st.selectbox("Mode :", [
            "Yemba -> Francais",
            "Francais -> Yemba",
            "Image -> Yemba",
        ])

    if quiz_theme != st.session_state.get("quiz_theme_prec",""):
        st.session_state.quiz_theme_prec = quiz_theme
        st.session_state.quiz_idx        = 0
        st.session_state.repondu         = False
        st.session_state.tentatives      = 0
        st.session_state.choix_ordre     = None

    mots_quiz = df_egra[df_egra["Centre_FR"]==quiz_theme].reset_index(drop=True)

    if len(mots_quiz) < 4:
        st.warning("Pas assez de mots dans ce theme.")
        return

    idx = st.session_state.get("quiz_idx",0) % len(mots_quiz)
    mot = mots_quiz.iloc[idx]

    # Selon le mode :
    # question_val = ce qu'on montre
    # bonne_reponse = ce qu'on attend
    # pool_col = colonne dans laquelle on pioche les mauvaises reponses
    if mode == "Yemba -> Francais":
        question_val  = mot["Yemba"].strip()
        bonne_reponse = mot["French"].strip()
        pool_col      = "French"
    elif mode == "Francais -> Yemba":
        question_val  = mot["French"].strip()
        bonne_reponse = mot["Yemba"].strip()
        pool_col      = "Yemba"
    else:  # Image -> Yemba
        question_val  = mot["French"].strip()
        bonne_reponse = mot["Yemba"].strip()
        pool_col      = "Yemba"

    prog = int((idx+1)/len(mots_quiz)*100)
    st.markdown(f"""
    <div class="prog-wrap">
        <div class="prog-info">
            <span>Question {idx+1} / {len(mots_quiz)}</span>
            <span>{prog}%</span>
        </div>
        <div class="prog-bg">
            <div class="prog-fg" style="width:{prog}%"></div>
        </div>
    </div>""", unsafe_allow_html=True)

    # Generer les choix une seule fois
    if st.session_state.get("choix_ordre") is None:
        autres    = [str(m).strip() for m in mots_quiz[pool_col].tolist()
                     if str(m).strip() != bonne_reponse]
        mauvaises = random.sample(autres, min(3,len(autres)))
        choix     = mauvaises + [bonne_reponse]
        random.shuffle(choix)
        st.session_state.choix_ordre = choix

    choix   = st.session_state.choix_ordre
    img_url = get_image(cache_img, mot["French"])
    audio   = get_audio(mot.get("audio_path"))

    st.markdown("<br>", unsafe_allow_html=True)

    # Carte question — image et texte alignes
    col_q, col_i = st.columns([3, 2])

    with col_q:
        if mode == "Image -> Yemba":
            label = "Quel est le mot Yemba pour cette image ?"
            texte = mot["French"].strip()
        elif mode == "Francais -> Yemba":
            label = "Quel est le mot Yemba ?"
            texte = question_val
        else:
            label = "Que signifie ce mot en francais ?"
            texte = question_val

        st.markdown(f"""
        <div class="quiz-box" style="text-align:left;min-height:160px;
                                     display:flex;flex-direction:column;
                                     justify-content:center">
            <div class="quiz-label">{label}</div>
            <div class="quiz-word">{texte}</div>
        </div>""", unsafe_allow_html=True)

    with col_i:
        if img_url:
            st.image(img_url, use_container_width=True)

    # Audio centre
    if audio:
        st.markdown("<br>", unsafe_allow_html=True)
        col_a,col_b,col_c = st.columns([1,2,1])
        with col_b:
            st.audio(audio, format="audio/wav")

    st.markdown("<br>", unsafe_allow_html=True)

    # Boutons de reponse
    if not st.session_state.get("repondu", False):
        if st.session_state.get("tentatives",0) == 1:
            st.warning("Derniere tentative — reflechis bien !")
        c1,c2 = st.columns(2)
        for i,c in enumerate(choix):
            col = c1 if i%2==0 else c2
            if col.button(c, key=f"q_{idx}_{i}_{mode}",
                           use_container_width=True):
                st.session_state.tentatives = \
                    st.session_state.get("tentatives",0)+1
                if c == bonne_reponse:
                    st.session_state.repondu    = True
                    st.session_state.bonne_rep  = True
                    st.session_state.total_quiz = \
                        st.session_state.get("total_quiz",0)+1
                    st.session_state.score = \
                        st.session_state.get("score",0)+1
                    st.session_state.streak = \
                        st.session_state.get("streak",0)+1
                else:
                    if st.session_state.get("tentatives",0) >= 2:
                        st.session_state.repondu    = True
                        st.session_state.bonne_rep  = False
                        st.session_state.total_quiz = \
                            st.session_state.get("total_quiz",0)+1
                        st.session_state.streak = 0
                    else:
                        st.warning("Pas tout a fait ! Encore une tentative.")
                st.rerun()
    else:
        if st.session_state.get("bonne_rep", False):
            msg = random.choice(ENCOURAGEMENTS_OK)
            st.markdown(f"""
            <div class="feedback-ok">
                <h3>Correct !</h3>
                <p>{bonne_reponse}</p>
                <p style="font-size:0.85em;margin-top:4px">{msg}</p>
            </div>""", unsafe_allow_html=True)
            streak = st.session_state.get("streak",0)
            if streak > 0 and streak % 3 == 0:
                st.markdown(f"""
                <div class="streak">
                    Serie de {streak} correctes de suite !
                </div>""", unsafe_allow_html=True)
        else:
            msg = random.choice(ENCOURAGEMENTS_KO)
            st.markdown(f"""
            <div class="feedback-ko">
                <h3>Pas encore !</h3>
                <p>La bonne reponse : <strong>{bonne_reponse}</strong></p>
                <p style="font-size:0.85em;margin-top:4px">{msg}</p>
            </div>""", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        n1,n2 = st.columns(2)
        with n1:
            if st.button("Mot suivant", type="primary",
                          use_container_width=True):
                if idx == len(mots_quiz)-1:
                    st.balloons()
                st.session_state.quiz_idx = \
                    st.session_state.get("quiz_idx",0)+1
                st.session_state.repondu     = False
                st.session_state.tentatives  = 0
                st.session_state.choix_ordre = None
                st.rerun()
        with n2:
            if st.button("Recommencer", use_container_width=True):
                st.session_state.quiz_idx    = 0
                st.session_state.repondu     = False
                st.session_state.tentatives  = 0
                st.session_state.choix_ordre = None
                st.rerun()
