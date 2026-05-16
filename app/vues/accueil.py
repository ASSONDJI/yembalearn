import streamlit as st

def render(df_egra, THEMES, COULEURS):

    # Hero sans boutons redondants
    st.markdown("""
    <div style="background:linear-gradient(135deg,#58CC02 0%,#1CB0F6 100%);
                border-radius:24px;padding:64px 48px;text-align:center;
                color:white;margin-bottom:40px;
                box-shadow:0 12px 40px rgba(88,204,2,0.25)">
        <div style="font-size:3.5em;font-weight:900;letter-spacing:-2px;
                    margin-bottom:12px">YembaLearn</div>
        <div style="font-size:1.3em;font-weight:600;opacity:0.92;
                    margin-bottom:8px">
            Apprends le Yemba — Langue de Dschang
        </div>
        <div style="font-size:1em;opacity:0.75">
            Region de l Ouest Cameroun — Une langue en voie de disparition
        </div>
    </div>
    """, unsafe_allow_html=True)

    col_start, col_voc = st.columns(2)
    with col_start:
        if st.button("Commencer les lecons", type="primary",
                      use_container_width=True):
            st.session_state.nav_page = "Lecons"
            st.rerun()
    with col_voc:
        if st.button("Voir le vocabulaire",
                      use_container_width=True):
            st.session_state.nav_page = "Vocabulaire"
            st.rerun()

    st.markdown("<br><br>", unsafe_allow_html=True)

    # Stats
    c1,c2,c3,c4 = st.columns(4)
    for col,num,label,coul in zip(
        [c1,c2,c3,c4],
        ["393","80","11 665","98.5%"],
        ["Mots Yemba","Locuteurs natifs","Fichiers audio","Precision C4.5"],
        ["#58CC02","#1CB0F6","#FF9600","#FF4B4B"]
    ):
        col.markdown(f"""
        <div style="background:white;border-radius:16px;padding:24px 16px;
                    text-align:center;box-shadow:0 4px 16px rgba(0,0,0,0.07);
                    border-bottom:5px solid {coul}">
            <div style="font-size:2.2em;font-weight:900;color:{coul}">{num}</div>
            <div style="font-size:0.8em;color:#999;font-weight:700;
                        text-transform:uppercase;letter-spacing:1px;
                        margin-top:6px">{label}</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<br><br>", unsafe_allow_html=True)

    # Contexte
    st.markdown("""
    <div style="font-size:1.4em;font-weight:800;color:#1A1A1A;
                margin-bottom:16px;border-left:5px solid #58CC02;
                padding-left:12px">
        Pourquoi apprendre le Yemba ?
    </div>""", unsafe_allow_html=True)

    col1,col2,col3 = st.columns(3)
    for col,titre,texte,coul in zip(
        [col1,col2,col3],
        ["Une langue menacee","Un heritage culturel","Une innovation locale"],
        [
            "Le Yemba est parle par les peuples Bamileke de Dschang. Avec la modernisation, les jeunes generations la perdent progressivement.",
            "Apprendre le Yemba c est preserver 8 themes culturels : la nature, le village, l ecole, les metiers, les voyages, la sante, le sport et l espace.",
            "YembaLearn utilise le Data Mining pour creer un outil d apprentissage interactif et adaptatif base sur K-Means, CAH, ACP et C4.5."
        ],
        ["#FF4B4B","#58CC02","#1CB0F6"]
    ):
        col.markdown(f"""
        <div style="background:white;border-radius:16px;padding:24px;
                    box-shadow:0 3px 12px rgba(0,0,0,0.07);
                    border-top:4px solid {coul};height:100%">
            <div style="font-size:1em;font-weight:800;color:#1A1A1A;
                        margin-bottom:10px">{titre}</div>
            <div style="font-size:0.9em;color:#666;line-height:1.6">
                {texte}
            </div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<br><br>", unsafe_allow_html=True)

    # Themes avec boutons fonctionnels
    st.markdown("""
    <div style="font-size:1.4em;font-weight:800;color:#1A1A1A;
                margin-bottom:16px;border-left:5px solid #58CC02;
                padding-left:12px">
        Lecons disponibles
    </div>""", unsafe_allow_html=True)

    cols = st.columns(4)
    for i,(theme,coul) in enumerate(zip(THEMES,COULEURS)):
        nb = len(df_egra[df_egra["Centre_FR"]==theme])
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
            if st.button("Commencer", key=f"home_theme_{i}",
                          use_container_width=True):
                st.session_state.theme_actif  = theme
                st.session_state.lecon_idx    = 0
                st.session_state.vue_lecon    = "detail"
                st.session_state.nav_page     = "Lecons"
                st.rerun()

    st.markdown("<br><br>", unsafe_allow_html=True)

    # Techniques
    st.markdown("""
    <div style="font-size:1.4em;font-weight:800;color:#1A1A1A;
                margin-bottom:16px;border-left:5px solid #1CB0F6;
                padding-left:12px">
        Techniques de Data Mining
    </div>""", unsafe_allow_html=True)

    techs = [
        ("K-Means","8 clusters tonals","#58CC02","47"),
        ("CAH Ward","ARI=0.801","#1CB0F6","80"),
        ("ACP","74.5% variance","#FF9600","74"),
        ("C4.5","98.5% precision","#FF4B4B","98"),
    ]
    cols = st.columns(4)
    for col,(nom,desc,coul,pct) in zip(cols,techs):
        col.markdown(f"""
        <div style="background:white;border-radius:16px;padding:24px;
                    box-shadow:0 3px 12px rgba(0,0,0,0.07);
                    border-bottom:4px solid {coul};text-align:center">
            <div style="font-size:1.2em;font-weight:900;color:{coul}">{nom}</div>
            <div style="font-size:0.85em;color:#666;margin:8px 0">{desc}</div>
            <div style="background:#f0f4f8;border-radius:20px;
                        height:8px;overflow:hidden">
                <div style="background:{coul};width:{pct}%;
                            height:8px;border-radius:20px"></div>
            </div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<br><br>", unsafe_allow_html=True)

    # Comment ca marche
    st.markdown("""
    <div style="font-size:1.4em;font-weight:800;color:#1A1A1A;
                margin-bottom:16px;border-left:5px solid #FF9600;
                padding-left:12px">
        Comment ca marche ?
    </div>""", unsafe_allow_html=True)

    etapes = [
        ("1","Choisis une lecon","Selectionne un theme parmi 8","#58CC02"),
        ("2","Apprends avec audio","Prononciation par locuteurs natifs","#1CB0F6"),
        ("3","Teste tes connaissances","Quiz avec images et audio","#FF9600"),
        ("4","Complete des phrases","Exercices avec audio guide","#FF4B4B"),
    ]
    cols = st.columns(4)
    for col,(num,titre,desc,coul) in zip(cols,etapes):
        col.markdown(f"""
        <div style="background:white;border-radius:16px;padding:24px;
                    box-shadow:0 3px 12px rgba(0,0,0,0.07);text-align:center">
            <div style="width:44px;height:44px;background:{coul};
                        border-radius:50%;display:flex;align-items:center;
                        justify-content:center;color:white;font-weight:900;
                        font-size:1.2em;margin:0 auto 12px">{num}</div>
            <div style="font-size:1em;font-weight:800;color:#1A1A1A;
                        margin-bottom:6px">{titre}</div>
            <div style="font-size:0.85em;color:#666">{desc}</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<br><br>", unsafe_allow_html=True)

    # CTA final
    st.markdown("""
    <div style="background:linear-gradient(135deg,#1A1A1A,#2d2d2d);
                border-radius:20px;padding:48px;text-align:center;
                color:white;margin-bottom:20px">
        <div style="font-size:1.8em;font-weight:900;margin-bottom:10px">
            Pret a apprendre le Yemba ?
        </div>
        <div style="font-size:1em;opacity:0.7;margin-bottom:24px">
            Rejoins la mission de preservation de la langue Yemba de Dschang
        </div>
    </div>""", unsafe_allow_html=True)

    col_a,col_b,col_c = st.columns([1,2,1])
    with col_b:
        if st.button("Commencer maintenant", type="primary",
                      use_container_width=True):
            st.session_state.nav_page = "Lecons"
            st.session_state.vue_lecon = "liste"
            st.rerun()
