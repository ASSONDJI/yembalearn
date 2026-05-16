import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder
import os, random, json

st.set_page_config(page_title="YembaLearn", layout="wide")
os.chdir(os.path.expanduser("~/yembalearn"))

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&display=swap');
* { font-family: 'Nunito', sans-serif !important; }
.main, .block-container { background: #f0f4f8; padding-top: 0 !important; }

.hero {
    background: linear-gradient(135deg, #58CC02, #1CB0F6);
    border-radius: 24px; padding: 56px 40px;
    text-align: center; color: white; margin-bottom: 36px;
    box-shadow: 0 8px 32px rgba(88,204,2,0.25);
}
.hero h1 { font-size: 3.5em; font-weight: 900; margin: 0; letter-spacing: -2px; }
.hero p  { font-size: 1.25em; opacity: 0.92; margin-top: 12px; font-weight: 600; }

.stat-card {
    background: white; border-radius: 20px; padding: 32px 20px;
    text-align: center; box-shadow: 0 4px 20px rgba(0,0,0,0.08);
    border-bottom: 6px solid #58CC02;
}
.stat-number { font-size: 3em; font-weight: 900; color: #58CC02; line-height: 1; }
.stat-label  { font-size: 0.85em; color: #999; font-weight: 700;
               text-transform: uppercase; letter-spacing: 1.5px; margin-top: 8px; }

.section-title {
    font-size: 1.6em; font-weight: 800; color: #1A1A1A;
    margin: 32px 0 16px; border-left: 5px solid #58CC02;
    padding-left: 14px;
}

.word-card {
    background: white; border-radius: 18px; padding: 24px 28px;
    margin: 12px 0; box-shadow: 0 3px 12px rgba(0,0,0,0.07);
    border-left: 6px solid #58CC02;
}
.word-yemba { font-size: 2em; font-weight: 900; color: #1A1A1A; }
.word-phon  { font-size: 1em; color: #1CB0F6; font-weight: 600; margin-top: 2px; }
.word-fr    { font-size: 1.05em; color: #444; margin-top: 6px; font-weight: 600; }
.word-en    { font-size: 0.95em; color: #999; margin-top: 2px; }

.lesson-card {
    background: white; border-radius: 20px; padding: 20px;
    box-shadow: 0 4px 16px rgba(0,0,0,0.08);
    border-top: 5px solid #58CC02; text-align: center; margin-bottom: 12px;
}
.lesson-title { font-size: 1.05em; font-weight: 800; color: #1A1A1A; }
.lesson-count { font-size: 0.85em; color: #58CC02; font-weight: 700; margin-top: 4px; }

.quiz-container {
    background: white; border-radius: 24px; padding: 40px;
    box-shadow: 0 6px 28px rgba(0,0,0,0.10); text-align: center;
    max-width: 760px; margin: 0 auto;
}
.quiz-instruction { font-size: 0.9em; color: #999; font-weight: 700;
                    text-transform: uppercase; letter-spacing: 2px; margin-bottom: 12px; }
.quiz-word  { font-size: 3.2em; font-weight: 900; color: #1A1A1A; line-height: 1.1; }
.quiz-fr    { font-size: 1.1em; color: #555; font-weight: 600; margin-top: 8px; }

.feedback-correct {
    background: linear-gradient(135deg, #D7FFB8, #b3f07a);
    border-radius: 18px; padding: 24px 32px; text-align: center;
    border: 3px solid #58CC02; margin-top: 20px;
}
.feedback-correct h3 { color: #3a8c00; font-size: 1.6em; font-weight: 900; margin: 0; }
.feedback-correct p  { color: #58CC02; font-weight: 700; margin: 6px 0 0; }

.feedback-wrong {
    background: linear-gradient(135deg, #FFD6D6, #ffb3b3);
    border-radius: 18px; padding: 24px 32px; text-align: center;
    border: 3px solid #FF4B4B; margin-top: 20px;
}
.feedback-wrong h3 { color: #c00; font-size: 1.6em; font-weight: 900; margin: 0; }
.feedback-wrong p  { color: #FF4B4B; font-weight: 700; margin: 6px 0 0; }

.progress-bg { background: #e8e8e8; border-radius: 20px; height: 14px; overflow: hidden; }
.progress-fg { background: linear-gradient(90deg, #58CC02, #1CB0F6);
               border-radius: 20px; height: 14px; }

.completion-card {
    background: linear-gradient(135deg, #58CC02, #1CB0F6);
    border-radius: 24px; padding: 48px; text-align: center; color: white;
    box-shadow: 0 8px 32px rgba(88,204,2,0.3);
}
.completion-card h2 { font-size: 2.5em; font-weight: 900; margin: 0; }
.completion-card p  { font-size: 1.2em; opacity: 0.9; margin-top: 12px; }

.encouragement {
    background: linear-gradient(135deg, #FF9600, #FFD600);
    border-radius: 16px; padding: 16px 24px; text-align: center;
    color: white; font-weight: 800; font-size: 1.1em; margin: 12px 0;
}

.fill-blank {
    background: white; border-radius: 20px; padding: 32px;
    box-shadow: 0 4px 20px rgba(0,0,0,0.08); text-align: center;
}
.fill-sentence { font-size: 1.6em; font-weight: 700; color: #1A1A1A; line-height: 1.8; }
.blank { display: inline-block; min-width: 120px; border-bottom: 3px solid #58CC02;
         color: #58CC02; font-weight: 900; }

.niveau-DEBUTANT { background:#D7FFB8; color:#3a8c00; padding:5px 16px;
                   border-radius:20px; font-weight:800; font-size:0.9em; }
.niveau-MOYEN    { background:#FFF0B3; color:#b36b00; padding:5px 16px;
                   border-radius:20px; font-weight:800; font-size:0.9em; }
.niveau-AVANCE   { background:#FFD6D6; color:#c00; padding:5px 16px;
                   border-radius:20px; font-weight:800; font-size:0.9em; }

section[data-testid="stSidebar"] { background: #111827; }
section[data-testid="stSidebar"] .stRadio label { color: white !important; font-weight: 700; }
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] span { color: white !important; }
</style>
""", unsafe_allow_html=True)

# ── Donnees ──────────────────────────────────────────────
@st.cache_data
def charger_donnees():
    df      = pd.read_csv("data/processed/arbres_resultats.csv")
    df_egra = pd.read_csv("data/processed/yembaegra_avec_audio.csv")
    df_egra["French"] = df_egra["French"].str.strip()\
                                          .str.replace("\u2019","'",regex=False)\
                                          .str.replace("\u2018","'",regex=False)
    with open("data/processed/cache_images.json","r") as f:
        cache_img = json.load(f)
    return df, df_egra, cache_img

df, df_egra, cache_img = charger_donnees()

@st.cache_resource
def charger_modele(df):
    features = ["nb_syllabes","longueur_mot","ton1_num","ton2_num"]
    mapping  = {"bas":0,"moyen":1,"haut":2}
    d = df.copy()
    d["ton1_num"] = d["ton1"].map(mapping).fillna(0)
    d["ton2_num"] = d["ton2"].map(mapping).fillna(0)
    le  = LabelEncoder()
    y   = le.fit_transform(d["niveau"])
    clf = DecisionTreeClassifier(criterion="entropy",max_depth=4,
                                  min_samples_leaf=5,random_state=42)
    clf.fit(d[features].values, y)
    return clf, le

clf, le = charger_modele(df)

def get_image(mot_fr):
    mot = mot_fr.strip().replace("\u2019","'").replace("\u2018","'")
    return cache_img.get(mot, {}).get("url", None)

ENCOURAGEMENTS_OK = [
    "Excellent ! Tu maitrises le Yemba !",
    "Parfait ! Continue comme ca !",
    "Bravo ! Tu progresses tres vite !",
    "Super ! La langue Yemba n a plus de secrets pour toi !",
    "Magnifique ! Tu es sur la bonne voie !",
]
ENCOURAGEMENTS_KO = [
    "Presque ! Reessaie, tu vas y arriver !",
    "Pas encore, mais ne laisse pas tomber !",
    "Continue d essayer, la pratique rend parfait !",
]

THEMES      = list(df_egra["Centre_FR"].unique())
COULEURS    = ["#58CC02","#1CB0F6","#FF9600","#FF4B4B",
               "#9B59B6","#E74C3C","#2ECC71","#F39C12"]

# ── Session state ────────────────────────────────────────
defaults = {
    "score":0, "total_quiz":0, "streak":0,
    "quiz_idx":0, "repondu":False, "bonne_rep":False,
    "tentatives":0, "choix_ordre":None,
    "theme_actif": THEMES[0],
    "quiz_theme": THEMES[0],
    "quiz_theme_prec": "",
    "mode_quiz": "traduction",
    "lecon_idx": 0,
}
for k,v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ── Sidebar ──────────────────────────────────────────────
with st.sidebar:
    st.markdown("## YembaLearn")
    st.markdown("Langue Yemba — Dschang, Cameroun")
    st.markdown("---")
    page = st.radio("Navigation", [
        "Accueil","Lecons","Vocabulaire","Quiz","Completion","Placement","Statistiques"
    ])
    st.markdown("---")
    pct = int(st.session_state.score/st.session_state.total_quiz*100) \
          if st.session_state.total_quiz>0 else 0
    st.markdown(f"**Score : {st.session_state.score}/{st.session_state.total_quiz}**")
    st.markdown(f"""
    <div class="progress-bg">
        <div class="progress-fg" style="width:{pct}%"></div>
    </div>
    <p style="color:#aaa;font-size:0.85em;margin-top:6px">
        Serie en cours : {st.session_state.streak}
    </p>""", unsafe_allow_html=True)

# ════════════════════════════════════════════════════════
if page == "Accueil":
    st.markdown("""
    <div class="hero">
        <h1>YembaLearn</h1>
        <p>Apprends le Yemba — Langue de Dschang, Region de l Ouest Cameroun</p>
    </div>""", unsafe_allow_html=True)

    c1,c2,c3 = st.columns(3)
    for col,num,label in zip([c1,c2,c3],
        ["393","80","11 665"],
        ["Mots Yemba","Locuteurs natifs","Fichiers audio"]):
        col.markdown(f"""
        <div class="stat-card">
            <div class="stat-number">{num}</div>
            <div class="stat-label">{label}</div>
        </div>""", unsafe_allow_html=True)

    st.markdown('<div class="section-title">Pourquoi YembaLearn ?</div>',
                unsafe_allow_html=True)
    col1,col2 = st.columns(2)
    with col1:
        st.error("**Probleme** : La langue Yemba est en voie de disparition. Les jeunes de Dschang la parlent de moins en moins.")
    with col2:
        st.success("**Solution** : YembaLearn utilise le Data Mining pour creer un outil d apprentissage interactif avec audio, images et quiz adaptatifs.")

    st.markdown('<div class="section-title">Techniques de Data Mining</div>',
                unsafe_allow_html=True)
    m1,m2,m3,m4 = st.columns(4)
    m1.metric("K-Means","8 clusters","Regroupement tonal")
    m2.metric("CAH Ward","ARI = 0.80","Hierarchie des lecons")
    m3.metric("ACP","74.5 %","Variance expliquee")
    m4.metric("C4.5","98.5 %","Precision classification")

    st.markdown('<div class="section-title">Comment utiliser YembaLearn ?</div>',
                unsafe_allow_html=True)
    s1,s2,s3,s4 = st.columns(4)
    s1.info("**Etape 1 — Lecons**\nChoisis un theme et decouvre le vocabulaire organise par niveau")
    s2.info("**Etape 2 — Vocabulaire**\nEcoute la prononciation par des locuteurs natifs de Dschang")
    s3.info("**Etape 3 — Quiz**\nTeste tes connaissances avec des exercices interactifs et des images")
    s4.info("**Etape 4 — Completion**\nComplete les phrases en Yemba pour progresser")

# ════════════════════════════════════════════════════════
elif page == "Lecons":
    st.markdown('<div class="section-title">Lecons par theme</div>',
                unsafe_allow_html=True)
    st.markdown("Choisis une lecon, apprends le vocabulaire avec audio et images, puis passe au quiz.")

    cols = st.columns(4)
    for i,(theme,coul) in enumerate(zip(THEMES,COULEURS)):
        nb = len(df_egra[df_egra["Centre_FR"]==theme])
        with cols[i%4]:
            st.markdown(f"""
            <div class="lesson-card" style="border-top-color:{coul}">
                <div class="lesson-title">{theme}</div>
                <div class="lesson-count" style="color:{coul}">{nb} mots</div>
            </div>""", unsafe_allow_html=True)
            if st.button("Commencer", key=f"btn_lecon_{i}",
                          use_container_width=True):
                st.session_state.theme_actif = theme
                st.session_state.lecon_idx   = 0

    if st.session_state.theme_actif:
        st.markdown("---")
        mots = df_egra[df_egra["Centre_FR"]==st.session_state.theme_actif]\
                       .reset_index(drop=True)
        idx  = st.session_state.lecon_idx
        mot  = mots.iloc[idx]

        st.markdown(f'<div class="section-title">Lecon : {st.session_state.theme_actif} — Mot {idx+1}/{len(mots)}</div>',
                    unsafe_allow_html=True)

        prog = int((idx+1)/len(mots)*100)
        st.markdown(f"""
        <div class="progress-bg" style="margin-bottom:20px">
            <div class="progress-fg" style="width:{prog}%"></div>
        </div>""", unsafe_allow_html=True)

        col1,col2 = st.columns([2,3])
        with col1:
            img_url = get_image(mot["French"])
            if img_url:
                st.image(img_url, use_container_width=True)
        with col2:
            st.markdown(f"""
            <div class="word-card">
                <div class="word-yemba">{mot['Yemba']}</div>
                <div class="word-phon">{mot.get('Phonetique','')}</div>
                <div class="word-fr">Francais : {mot['French']}</div>
                <div class="word-en">Anglais : {mot['English']}</div>
                <div style="margin-top:12px">
                    <span style="background:#f0f4f8;padding:4px 12px;
                    border-radius:10px;font-size:0.85em;color:#666;
                    font-weight:700">{mot['Centre_FR']}</span>
                </div>
            </div>""", unsafe_allow_html=True)
            if pd.notna(mot.get("audio_path")) and os.path.exists(str(mot["audio_path"])):
                with open(mot["audio_path"],"rb") as f:
                    st.audio(f.read(), format="audio/wav")

        st.markdown("<br>", unsafe_allow_html=True)
        nav1,nav2,nav3 = st.columns([1,1,1])
        with nav1:
            if idx > 0:
                if st.button("Mot precedent", use_container_width=True):
                    st.session_state.lecon_idx -= 1
                    st.rerun()
        with nav2:
            if idx < len(mots)-1:
                if st.button("Mot suivant", type="primary", use_container_width=True):
                    st.session_state.lecon_idx += 1
                    st.rerun()
            else:
                st.markdown(f"""
                <div class="completion-card">
                    <h2>Lecon terminee !</h2>
                    <p>Tu as appris les {len(mots)} mots de {st.session_state.theme_actif}</p>
                </div>""", unsafe_allow_html=True)
        with nav3:
            if st.button("Passer au Quiz", type="primary", use_container_width=True):
                st.session_state.quiz_theme     = st.session_state.theme_actif
                st.session_state.quiz_idx       = 0
                st.session_state.repondu        = False
                st.session_state.choix_ordre    = None
                st.session_state.quiz_theme_prec = ""

# ════════════════════════════════════════════════════════
elif page == "Vocabulaire":
    st.markdown('<div class="section-title">Vocabulaire Yemba complet</div>',
                unsafe_allow_html=True)

    theme = st.selectbox("Filtrer par theme :",
                          ["Tous les themes"]+THEMES)
    mots  = df_egra if theme=="Tous les themes" \
            else df_egra[df_egra["Centre_FR"]==theme]

    st.markdown(f"{len(mots)} mots")

    for _,row in mots.iterrows():
        col1,col2,col3 = st.columns([2,3,2])
        with col1:
            img_url = get_image(row["French"])
            if img_url:
                st.image(img_url, use_container_width=True)
        with col2:
            st.markdown(f"""
            <div class="word-card">
                <div class="word-yemba">{row['Yemba']}</div>
                <div class="word-phon">{row.get('Phonetique','')}</div>
                <div class="word-fr">Francais : {row['French']}</div>
                <div class="word-en">Anglais : {row['English']}</div>
            </div>""", unsafe_allow_html=True)
        with col3:
            st.markdown("<br>", unsafe_allow_html=True)
            if pd.notna(row.get("audio_path")) and os.path.exists(str(row["audio_path"])):
                with open(row["audio_path"],"rb") as f:
                    st.audio(f.read(), format="audio/wav")

# ════════════════════════════════════════════════════════
elif page == "Quiz":
    st.markdown('<div class="section-title">Quiz interactif</div>',
                unsafe_allow_html=True)

    col_s1, col_s2 = st.columns(2)
    with col_s1:
        quiz_theme = st.selectbox("Theme :", THEMES, key="sel_quiz")
    with col_s2:
        mode = st.selectbox("Mode :", [
            "Yemba -> Francais",
            "Francais -> Yemba",
            "Image -> Yemba",
        ])

    if quiz_theme != st.session_state.quiz_theme_prec:
        st.session_state.quiz_theme_prec = quiz_theme
        st.session_state.quiz_idx        = 0
        st.session_state.repondu         = False
        st.session_state.tentatives      = 0
        st.session_state.choix_ordre     = None

    mots_quiz = df_egra[df_egra["Centre_FR"]==quiz_theme].reset_index(drop=True)

    if len(mots_quiz) < 4:
        st.warning("Pas assez de mots dans ce theme.")
    else:
        idx           = st.session_state.quiz_idx % len(mots_quiz)
        mot           = mots_quiz.iloc[idx]
        bonne_reponse = mot["French"].strip() if "Francais" in mode \
                        else mot["Yemba"].strip()
        question_val  = mot["Yemba"].strip() if mode != "Francais -> Yemba" \
                        else mot["French"].strip()
        pool_col      = "French" if "Francais" in mode else "Yemba"

        prog = int((idx+1)/len(mots_quiz)*100)
        st.markdown(f"""
        <div style="margin-bottom:16px">
            <div style="display:flex;justify-content:space-between;
                        font-size:0.9em;font-weight:700;color:#999;margin-bottom:6px">
                <span>Question {idx+1} / {len(mots_quiz)}</span>
                <span>{prog}%</span>
            </div>
            <div class="progress-bg">
                <div class="progress-fg" style="width:{prog}%"></div>
            </div>
        </div>""", unsafe_allow_html=True)

        if st.session_state.choix_ordre is None:
            autres    = [m.strip() for m in mots_quiz[pool_col].tolist()
                         if m.strip() != bonne_reponse]
            mauvaises = random.sample(autres, min(3,len(autres)))
            choix     = mauvaises + [bonne_reponse]
            random.shuffle(choix)
            st.session_state.choix_ordre = choix

        choix = st.session_state.choix_ordre

        # Image + mot
        img_url = get_image(mot["French"])
        if mode == "Image -> Yemba" and img_url:
            col_img, col_txt = st.columns([1,2])
            with col_img:
                st.image(img_url, use_container_width=True)
            with col_txt:
                st.markdown(f"""
                <div class="quiz-container">
                    <div class="quiz-instruction">Quel est le mot Yemba ?</div>
                    <div class="quiz-fr">{mot['French']}</div>
                </div>""", unsafe_allow_html=True)
        else:
            col_c, col_img2 = st.columns([2,1])
            with col_c:
                st.markdown(f"""
                <div class="quiz-container">
                    <div class="quiz-instruction">Que signifie ce mot ?</div>
                    <div class="quiz-word">{question_val}</div>
                </div>""", unsafe_allow_html=True)
            with col_img2:
                if img_url:
                    st.image(img_url, use_container_width=True)

        # Audio
        col_a,col_b,col_c2 = st.columns([1,2,1])
        with col_b:
            if pd.notna(mot.get("audio_path")) and os.path.exists(str(mot["audio_path"])):
                with open(mot["audio_path"],"rb") as f:
                    st.audio(f.read(), format="audio/wav")

        st.markdown("<br>", unsafe_allow_html=True)

        if not st.session_state.repondu:
            if st.session_state.tentatives == 1:
                st.warning("Derniere tentative !")
            c1,c2 = st.columns(2)
            for i,c in enumerate(choix):
                col = c1 if i%2==0 else c2
                if col.button(c, key=f"q_{idx}_{i}_{mode}",
                               use_container_width=True):
                    st.session_state.tentatives += 1
                    if c == bonne_reponse:
                        st.session_state.repondu    = True
                        st.session_state.bonne_rep  = True
                        st.session_state.total_quiz += 1
                        st.session_state.score      += 1
                        st.session_state.streak     += 1
                    else:
                        if st.session_state.tentatives >= 2:
                            st.session_state.repondu    = True
                            st.session_state.bonne_rep  = False
                            st.session_state.total_quiz += 1
                            st.session_state.streak     = 0
                        else:
                            st.warning("Pas tout a fait ! Encore une tentative.")
                    st.rerun()
        else:
            if st.session_state.bonne_rep:
                msg = random.choice(ENCOURAGEMENTS_OK)
                st.markdown(f"""
                <div class="feedback-correct">
                    <h3>Correct !</h3>
                    <p>{bonne_reponse}</p>
                    <p style="font-size:0.9em;margin-top:6px">{msg}</p>
                </div>""", unsafe_allow_html=True)
                if st.session_state.streak > 0 and st.session_state.streak % 3 == 0:
                    st.markdown(f"""
                    <div class="encouragement">
                        Serie de {st.session_state.streak} correctes de suite !
                        Tu es en feu !
                    </div>""", unsafe_allow_html=True)
            else:
                msg = random.choice(ENCOURAGEMENTS_KO)
                st.markdown(f"""
                <div class="feedback-wrong">
                    <h3>Pas encore !</h3>
                    <p>La bonne reponse : <strong>{bonne_reponse}</strong></p>
                    <p style="font-size:0.9em;margin-top:6px">{msg}</p>
                </div>""", unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)
            n1,n2 = st.columns(2)
            with n1:
                if st.button("Mot suivant", type="primary", use_container_width=True):
                    if st.session_state.quiz_idx % len(mots_quiz) == len(mots_quiz)-1:
                        st.balloons()
                    st.session_state.quiz_idx    += 1
                    st.session_state.repondu      = False
                    st.session_state.tentatives   = 0
                    st.session_state.choix_ordre  = None
                    st.rerun()
            with n2:
                if st.button("Recommencer", use_container_width=True):
                    st.session_state.quiz_idx    = 0
                    st.session_state.repondu     = False
                    st.session_state.tentatives  = 0
                    st.session_state.choix_ordre = None
                    st.rerun()

# ════════════════════════════════════════════════════════
elif page == "Completion":
    st.markdown('<div class="section-title">Exercice de completion</div>',
                unsafe_allow_html=True)
    st.markdown("Complete la phrase en choisissant le bon mot Yemba.")

    df_kaggle = pd.read_csv("data/processed/kaggle_nettoye.csv")
    df_fr     = df_kaggle[df_kaggle["langue"]=="français"].reset_index(drop=True)

    if len(df_fr) < 4:
        st.warning("Pas assez de phrases disponibles.")
    else:
        if "compl_idx" not in st.session_state:
            st.session_state.compl_idx     = 0
            st.session_state.compl_rep     = False
            st.session_state.compl_correct = False
            st.session_state.compl_choix   = None

        idx  = st.session_state.compl_idx % len(df_fr)
        row  = df_fr.iloc[idx]

        # Extraire le premier mot Yemba comme mot a trouver
        mots_yemba  = row["yemba"].split()
        mot_cible   = mots_yemba[0] if mots_yemba else "..."
        phrase_trad = row["traduction"]

        # Afficher la phrase avec le blanc
        phrase_troncquee = " ___ " + " ".join(mots_yemba[1:]) if len(mots_yemba)>1 \
                           else " ___ "

        st.markdown(f"""
        <div class="fill-blank">
            <div class="quiz-instruction">Complete la phrase en Yemba</div>
            <div class="fill-sentence">
                <span class="blank">___</span> {" ".join(mots_yemba[1:])}
            </div>
            <div style="color:#999;font-size:1em;margin-top:12px;font-weight:600">
                Traduction : {phrase_trad}
            </div>
        </div>""", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        if st.session_state.compl_choix is None:
            autres  = [r["yemba"].split()[0] for _,r in df_fr.iterrows()
                       if r["yemba"].split()[0] != mot_cible]
            autres  = list(set(autres))
            mauvais = random.sample(autres, min(3,len(autres)))
            choix   = mauvais + [mot_cible]
            random.shuffle(choix)
            st.session_state.compl_choix = choix

        choix = st.session_state.compl_choix

        if not st.session_state.compl_rep:
            c1,c2 = st.columns(2)
            for i,c in enumerate(choix):
                col = c1 if i%2==0 else c2
                if col.button(c, key=f"compl_{idx}_{i}",
                               use_container_width=True):
                    st.session_state.compl_rep     = True
                    st.session_state.compl_correct = (c == mot_cible)
                    st.rerun()
        else:
            if st.session_state.compl_correct:
                st.markdown(f"""
                <div class="feedback-correct">
                    <h3>Correct !</h3>
                    <p>Le mot etait : <strong>{mot_cible}</strong></p>
                    <p style="font-size:0.9em">{random.choice(ENCOURAGEMENTS_OK)}</p>
                </div>""", unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="feedback-wrong">
                    <h3>Pas encore !</h3>
                    <p>Le mot etait : <strong>{mot_cible}</strong></p>
                    <p style="font-size:0.9em">{random.choice(ENCOURAGEMENTS_KO)}</p>
                </div>""", unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("Phrase suivante", type="primary", use_container_width=True):
                st.session_state.compl_idx   += 1
                st.session_state.compl_rep    = False
                st.session_state.compl_choix  = None
                st.rerun()

        prog = int((idx+1)/len(df_fr)*100)
        st.markdown(f"""
        <p style="color:#999;font-size:0.9em;margin-top:20px">
            Phrase {idx+1} sur {len(df_fr)}</p>
        <div class="progress-bg">
            <div class="progress-fg" style="width:{prog}%"></div>
        </div>""", unsafe_allow_html=True)

# ════════════════════════════════════════════════════════
elif page == "Placement":
    st.markdown('<div class="section-title">Test de placement automatique</div>',
                unsafe_allow_html=True)
    st.markdown("L algorithme **C4.5** (precision 98.5%) determine le niveau selon les caracteristiques tonales.")

    col1,col2 = st.columns(2)
    with col1:
        st.markdown("**Caracteristiques tonales**")
        ton1 = st.select_slider("Ton de la 1ere syllabe",
                                 options=["bas","moyen","haut"],value="bas")
        ton2 = st.select_slider("Ton de la 2eme syllabe",
                                 options=["bas","moyen","haut"],value="bas")
    with col2:
        st.markdown("**Caracteristiques morphologiques**")
        longueur = st.slider("Longueur du mot", 2, 12, 5)
        syllabes = st.slider("Nombre de syllabes", 1, 3, 2)

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("Classifier", type="primary", use_container_width=True):
        mapping = {"bas":0,"moyen":1,"haut":2}
        X_new   = np.array([[syllabes,longueur,mapping[ton1],mapping[ton2]]])
        niveau  = le.inverse_transform(clf.predict(X_new))[0]
        descr   = {"DEBUTANT":"Tons bas — ideal pour commencer",
                   "MOYEN"   :"Tons mixtes — niveau intermediaire",
                   "AVANCE"  :"Tons hauts — niveau avance"}[niveau]

        st.markdown(f"""
        <div class="quiz-container">
            <div class="quiz-instruction">Niveau detecte par C4.5</div>
            <div style="margin:20px 0">
                <span class="niveau-{niveau}">{niveau}</span>
            </div>
            <div style="color:#777;font-size:1em">{descr}</div>
        </div>""", unsafe_allow_html=True)

        st.markdown("<br>**Exemples de mots de ce niveau :**")
        exemples = df[df["niveau"]==niveau].sample(min(6,len(df[df["niveau"]==niveau])))
        cols     = st.columns(3)
        for i,(_,row) in enumerate(exemples.iterrows()):
            cols[i%3].markdown(f"""
            <div class="word-card" style="padding:16px 20px">
                <div class="word-yemba" style="font-size:1.4em">{row['Yemba']}</div>
                <div class="word-fr">{row['French']}</div>
            </div>""", unsafe_allow_html=True)

# ════════════════════════════════════════════════════════
elif page == "Statistiques":
    st.markdown('<div class="section-title">Statistiques du projet</div>',
                unsafe_allow_html=True)

    col1,col2 = st.columns(2)
    with col1:
        fig,ax = plt.subplots(figsize=(6,4))
        niveaux = df["niveau"].value_counts()
        bars = ax.bar(niveaux.index, niveaux.values,
                      color=["#58CC02","#FF9600","#FF4B4B"],
                      edgecolor="white", linewidth=2.5, width=0.5)
        for bar,val in zip(bars,niveaux.values):
            ax.text(bar.get_x()+bar.get_width()/2, val+1,
                    str(val), ha="center", fontweight="bold", fontsize=12)
        ax.set_title("Distribution des niveaux", fontweight="bold", fontsize=13)
        ax.set_ylabel("Nombre de mots")
        ax.spines[["top","right"]].set_visible(False)
        st.pyplot(fig)

    with col2:
        fig,ax = plt.subplots(figsize=(6,4))
        tons   = df["ton1"].value_counts()
        wedges,texts,autotexts = ax.pie(
            tons.values, labels=tons.index, autopct="%1.1f%%",
            colors=["#1CB0F6","#58CC02","#FF4B4B"],
            startangle=90, pctdistance=0.75,
            wedgeprops=dict(width=0.6))
        for t in autotexts: t.set_fontweight("bold")
        ax.set_title("Distribution du Ton 1", fontweight="bold", fontsize=13)
        ax.set_ylabel("")
        st.pyplot(fig)

    st.markdown("### Resultats Data Mining")
    res = pd.DataFrame({
        "Algorithme" :["K-Means","CAH Ward","ACP","ID3","C4.5","CART"],
        "Resultat"   :["8 clusters","8 groupes (ARI=0.801)","74.5%","100%","98.5%","98.5%"],
        "Role"       :["Regroupement tonal","Hierarchie des lecons",
                       "Reduction dimensionnelle","Classification",
                       "Classification","Classification"],
    })
    st.dataframe(res, use_container_width=True, hide_index=True)

    st.markdown("### Apercu du dataset")
    st.dataframe(
        df[["Yemba","French","ton1","ton2","niveau","cluster"]]\
          .head(20).reset_index(drop=True),
        use_container_width=True, height=380
    )
