import streamlit as st
import pandas as pd
import random
from utils.data_loader import get_audio, ENCOURAGEMENTS_OK, ENCOURAGEMENTS_KO

def render(df_kaggle, df_egra):
    st.markdown('<div class="section-title">Exercice de completion</div>',
                unsafe_allow_html=True)
    st.markdown("Ecoute la prononciation du mot, puis complete la phrase.")

    df_fr = df_kaggle[df_kaggle["langue"]=="français"].reset_index(drop=True)

    if len(df_fr) < 4:
        st.warning("Pas assez de phrases.")
        return

    for key, val in [("compl_idx",0),("compl_rep",False),
                     ("compl_ok",False),("compl_choix",None)]:
        if key not in st.session_state:
            st.session_state[key] = val

    idx        = st.session_state.compl_idx % len(df_fr)
    row        = df_fr.iloc[idx]
    mots_yemba = row["yemba"].strip().split()
    mot_cible  = mots_yemba[0] if mots_yemba else "..."
    suite      = " ".join(mots_yemba[1:])
    prog       = int((idx+1)/len(df_fr)*100)

    # Progression
    st.markdown(f"""
    <div class="prog-wrap">
        <div class="prog-info">
            <span>Phrase {idx+1} / {len(df_fr)}</span>
            <span>{prog}%</span>
        </div>
        <div class="prog-bg">
            <div class="prog-fg" style="width:{prog}%"></div>
        </div>
    </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col_phrase, col_audio = st.columns([3, 2])

    with col_phrase:
        st.markdown(f"""
        <div class="fill-box" style="min-height:160px;display:flex;
                                     flex-direction:column;justify-content:center">
            <div class="quiz-label">Complete la phrase en Yemba</div>
            <div class="fill-sentence">
                <span class="blank"> ? </span> {suite}
            </div>
            <div style="color:#999;font-size:0.95em;margin-top:14px;
                        font-weight:600;border-top:1px solid #f0f4f8;padding-top:10px">
                Traduction : {row['traduction']}
            </div>
        </div>""", unsafe_allow_html=True)

    with col_audio:
        st.markdown("""
        <div style="background:white;border-radius:16px;
                    box-shadow:0 2px 10px rgba(0,0,0,0.06);
                    min-height:160px;padding:20px;display:flex;
                    flex-direction:column;align-items:center;
                    justify-content:center">
            <div style="font-size:0.8em;font-weight:700;color:#aaa;
                        text-transform:uppercase;letter-spacing:1px;
                        margin-bottom:10px">Ecouter le mot a trouver</div>
        """, unsafe_allow_html=True)

        # Chercher l audio du mot cible dans df_egra
        audio_trouve = False
        for _, r in df_egra.iterrows():
            if str(r["Yemba"]).strip() == mot_cible:
                audio = get_audio(r.get("audio_path"))
                if audio:
                    st.audio(audio, format="audio/wav")
                    audio_trouve = True
                    break

        if not audio_trouve:
            # Cherche par sous-chaine
            for _, r in df_egra.iterrows():
                if mot_cible in str(r["Yemba"]).strip():
                    audio = get_audio(r.get("audio_path"))
                    if audio:
                        st.audio(audio, format="audio/wav")
                        audio_trouve = True
                        break

        if not audio_trouve:
            st.caption("Audio non disponible")

        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Choix — tous en Yemba
    if st.session_state.compl_choix is None:
        tous = list(set([
            r["yemba"].strip().split()[0]
            for _, r in df_fr.iterrows()
            if r["yemba"].strip().split()[0] != mot_cible
        ]))
        mauvais = random.sample(tous, min(3, len(tous)))
        choix   = mauvais + [mot_cible]
        random.shuffle(choix)
        st.session_state.compl_choix = choix

    choix = st.session_state.compl_choix

    if not st.session_state.compl_rep:
        c1, c2 = st.columns(2)
        for i, c in enumerate(choix):
            col = c1 if i % 2 == 0 else c2
            if col.button(c, key=f"compl_{idx}_{i}",
                           use_container_width=True):
                st.session_state.compl_rep = True
                st.session_state.compl_ok  = (c == mot_cible)
                st.rerun()
    else:
        if st.session_state.compl_ok:
            st.markdown(f"""
            <div class="feedback-ok">
                <h3>Correct !</h3>
                <p>Le mot etait : <strong>{mot_cible}</strong></p>
                <p style="font-size:0.85em">{random.choice(ENCOURAGEMENTS_OK)}</p>
            </div>""", unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="feedback-ko">
                <h3>Pas encore !</h3>
                <p>Le mot etait : <strong>{mot_cible}</strong></p>
                <p style="font-size:0.85em">{random.choice(ENCOURAGEMENTS_KO)}</p>
            </div>""", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Phrase suivante", type="primary",
                      use_container_width=True):
            st.session_state.compl_idx  += 1
            st.session_state.compl_rep   = False
            st.session_state.compl_ok    = False
            st.session_state.compl_choix = None
            st.rerun()
