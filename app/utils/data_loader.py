import pandas as pd
import json
import os

BASE = os.path.expanduser("~/yembalearn")

def charger_tout():
    df      = pd.read_csv(f"{BASE}/data/processed/arbres_resultats.csv")
    df_egra = pd.read_csv(f"{BASE}/data/processed/yembaegra_avec_audio.csv")
    df_kaggle = pd.read_csv(f"{BASE}/data/processed/kaggle_nettoye.csv")

    df_egra["French"] = df_egra["French"].str.strip()\
                                          .str.replace("\u2019","'",regex=False)\
                                          .str.replace("\u2018","'",regex=False)

    with open(f"{BASE}/data/processed/cache_images.json","r") as f:
        cache_img = json.load(f)

    return df, df_egra, df_kaggle, cache_img

def get_image(cache_img, mot_fr):
    mot = mot_fr.strip()\
               .replace("\u2019","'")\
               .replace("\u2018","'")
    return cache_img.get(mot, {}).get("url", None)

def get_audio(audio_path):
    if audio_path and pd.notna(audio_path) and os.path.exists(str(audio_path)):
        with open(str(audio_path), "rb") as f:
            return f.read()
    return None

THEMES   = None
COULEURS = ["#58CC02","#1CB0F6","#FF9600","#FF4B4B",
            "#9B59B6","#E74C3C","#2ECC71","#F39C12"]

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
