import streamlit as st
import os, sys

sys.path.insert(0, os.path.dirname(__file__))
os.chdir(os.path.expanduser("~/yembalearn"))

from utils.styles       import CSS
from utils.data_loader  import charger_tout, COULEURS
from utils.model_loader import charger_modele
from vues import accueil, lecons, vocabulaire, quiz, completion, statistiques

st.set_page_config(page_title="YembaLearn", layout="wide",
                   initial_sidebar_state="expanded")
st.markdown(CSS, unsafe_allow_html=True)

@st.cache_data
def load_data():
    return charger_tout()

@st.cache_resource
def load_model(_df):
    return charger_modele(_df)

df, df_egra, df_kaggle, cache_img = load_data()
clf, le, features = load_model(df)
THEMES = list(df_egra["Centre_FR"].unique())

defaults = {
    "score":0, "total_quiz":0, "streak":0,
    "quiz_idx":0, "repondu":False, "bonne_rep":False,
    "tentatives":0, "choix_ordre":None,
    "theme_actif": THEMES[0],
    "quiz_theme" : THEMES[0],
    "quiz_theme_prec": "",
    "lecon_idx": 0,
    "nav_page": "Accueil",
}
for k,v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

PAGES = ["Accueil","Lecons","Vocabulaire","Quiz","Completion","Statistiques"]

with st.sidebar:
    st.markdown("## YembaLearn")
    st.markdown("Langue Yemba — Dschang")
    st.markdown("---")

    # Sync navigation depuis accueil
    if st.session_state.nav_page != "Accueil":
        idx_nav = PAGES.index(st.session_state.nav_page) \
                  if st.session_state.nav_page in PAGES else 0
    else:
        idx_nav = 0

    page = st.radio("Navigation", PAGES, index=idx_nav)
    # Reset nav_page apres utilisation
    if page != st.session_state.nav_page:
        st.session_state.nav_page = page

    st.markdown("---")
    pct = int(st.session_state.score/st.session_state.total_quiz*100) \
          if st.session_state.total_quiz>0 else 0
    st.markdown(f"**Score : {st.session_state.score}/{st.session_state.total_quiz}**")
    st.markdown(f"""
    <div class="prog-bg">
        <div class="prog-fg" style="width:{pct}%"></div>
    </div>
    <p style="color:#aaa;font-size:0.85em;margin-top:5px">
        Serie : {st.session_state.streak}
    </p>""", unsafe_allow_html=True)

if page == "Accueil":
    accueil.render(df_egra, THEMES, COULEURS)
elif page == "Lecons":
    lecons.render(df_egra, cache_img)
elif page == "Vocabulaire":
    vocabulaire.render(df_egra, cache_img)
elif page == "Quiz":
    quiz.render(df_egra, cache_img)
elif page == "Completion":
    completion.render(df_kaggle, df_egra)
elif page == "Statistiques":
    statistiques.render(df)
