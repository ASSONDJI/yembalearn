import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

def render(df):
    st.markdown('<div class="section-title">Statistiques du projet</div>',
                unsafe_allow_html=True)

    col1,col2 = st.columns(2)
    with col1:
        fig,ax = plt.subplots(figsize=(6,4))
        niveaux = df["niveau"].value_counts()
        bars = ax.bar(niveaux.index, niveaux.values,
                      color=["#58CC02","#FF9600","#FF4B4B"],
                      edgecolor="white", linewidth=2, width=0.5)
        for bar,val in zip(bars,niveaux.values):
            ax.text(bar.get_x()+bar.get_width()/2, val+1,
                    str(val), ha="center", fontweight="bold", fontsize=12)
        ax.set_title("Distribution des niveaux", fontweight="bold")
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
        ax.set_title("Distribution du Ton 1", fontweight="bold")
        ax.set_ylabel("")
        st.pyplot(fig)

    st.markdown("### Resultats Data Mining")
    res = pd.DataFrame({
        "Algorithme" :["K-Means","CAH Ward","ACP","ID3","C4.5","CART"],
        "Resultat"   :["8 clusters","ARI=0.801","74.5% variance",
                       "100%","98.5%","98.5%"],
        "Role"       :["Regroupement tonal","Hierarchie des lecons",
                       "Reduction dimensionnelle","Classification niveau",
                       "Classification niveau","Classification niveau"],
    })
    st.dataframe(res, use_container_width=True, hide_index=True)

    st.markdown("### Apercu du dataset")
    st.dataframe(
        df[["Yemba","French","ton1","ton2","niveau","cluster"]]\
          .head(20).reset_index(drop=True),
        use_container_width=True, height=360
    )
