import streamlit as st
import pandas as pd
import os
import json
from datetime import datetime

st.set_page_config(
    page_title="Otaku Cameroun — Étude de données",
    page_icon="⛩️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── CSS GLOBAL ──────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@400;500;600&display=swap');

html, body, [class*="css"] {
    font-family: 'Rajdhani', sans-serif;
    background-color: #0a0a12;
    color: #e0d8ff;
}

.stApp { background-color: #0a0a12; }

section[data-testid="stSidebar"] {
    background: #0d0820 !important;
    border-right: 1px solid rgba(160,80,255,0.2);
}
section[data-testid="stSidebar"] * { color: #c8b0ff !important; }

.hero-banner {
    background: linear-gradient(135deg, #13001f 0%, #0d0a2a 50%, #001a12 100%);
    border: 1px solid rgba(160,80,255,0.25);
    border-radius: 12px;
    padding: 2.5rem 2rem;
    text-align: center;
    margin-bottom: 1.5rem;
    position: relative;
    overflow: hidden;
}
.hero-banner::before {
    content: 'アニメ  漫画  オタク';
    position: absolute;
    top: 10px; left: 20px;
    font-size: 3rem;
    opacity: 0.05;
    font-family: serif;
    letter-spacing: 10px;
}
.hero-title {
    font-family: 'Orbitron', monospace;
    font-size: 2.2rem;
    font-weight: 900;
    color: #fff;
    text-shadow: 0 0 30px rgba(160,80,255,0.6);
    margin-bottom: 0.5rem;
}
.hero-title span { color: #b060ff; }
.hero-title .green { color: #3dffa0; }
.hero-sub {
    font-size: 1.1rem;
    color: rgba(200,180,255,0.7);
    letter-spacing: 2px;
}
.badge {
    display: inline-block;
    font-family: 'Orbitron', monospace;
    font-size: 10px;
    letter-spacing: 3px;
    color: #7fffb0;
    border: 1px solid rgba(127,255,176,0.4);
    padding: 4px 14px;
    border-radius: 2px;
    margin-bottom: 1rem;
}

.section-card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(160,80,255,0.18);
    border-radius: 10px;
    padding: 1.5rem;
    margin-bottom: 1.2rem;
}
.section-head {
    font-family: 'Orbitron', monospace;
    font-size: 12px;
    color: #3dffa0;
    letter-spacing: 2px;
    margin-bottom: 1rem;
    padding-bottom: 0.5rem;
    border-bottom: 1px solid rgba(160,80,255,0.15);
}

.metric-box {
    background: linear-gradient(135deg, rgba(160,80,255,0.1), rgba(61,255,160,0.05));
    border: 1px solid rgba(160,80,255,0.25);
    border-radius: 8px;
    padding: 1.2rem;
    text-align: center;
}
.metric-num {
    font-family: 'Orbitron', monospace;
    font-size: 2rem;
    font-weight: 900;
    color: #b060ff;
}
.metric-label {
    font-size: 12px;
    color: rgba(200,180,255,0.6);
    letter-spacing: 1px;
    margin-top: 4px;
}

.stButton > button {
    background: linear-gradient(135deg, #6a00cc, #3d00a0) !important;
    color: #fff !important;
    border: 1px solid rgba(180,100,255,0.4) !important;
    font-family: 'Orbitron', monospace !important;
    font-size: 11px !important;
    letter-spacing: 2px !important;
    border-radius: 4px !important;
    padding: 0.6rem 1.5rem !important;
    box-shadow: 0 0 18px rgba(160,80,255,0.25) !important;
    transition: all 0.2s !important;
}
.stButton > button:hover {
    box-shadow: 0 0 28px rgba(160,80,255,0.5) !important;
    transform: translateY(-1px) !important;
}

.stTextInput > div > div > input,
.stTextAreaInput > div > div > textarea,
.stSelectbox > div > div {
    background: rgba(255,255,255,0.04) !important;
    border: 1px solid rgba(160,80,255,0.25) !important;
    color: #e0d8ff !important;
    border-radius: 6px !important;
}

label, .stRadio label, .stCheckbox label {
    color: #c8b0ff !important;
    font-family: 'Rajdhani', sans-serif !important;
    font-size: 15px !important;
}

.stRadio > div { gap: 6px; }
.stSlider > div > div { background: rgba(160,80,255,0.3) !important; }

.success-box {
    background: rgba(61,255,160,0.07);
    border: 1px solid rgba(61,255,160,0.3);
    border-radius: 10px;
    padding: 1.5rem;
    text-align: center;
    margin-top: 1rem;
}
.success-box h3 {
    font-family: 'Orbitron', monospace;
    color: #3dffa0;
    font-size: 1.2rem;
}

hr { border-color: rgba(160,80,255,0.15) !important; }

div[data-testid="stExpander"] {
    border: 1px solid rgba(160,80,255,0.2) !important;
    border-radius: 8px !important;
    background: rgba(255,255,255,0.02) !important;
}
</style>
""", unsafe_allow_html=True)

DATA_FILE = "data/reponses.csv"
os.makedirs("data", exist_ok=True)

COLUMNS = [
    "timestamp","genre","age","ville","niveau",
    "est_otaku","annees_otaku","decouverte","profil_otaku",
    "genres_preferes","heures_semaine","plateformes",
    "famille_accepte","stigmatise","influences","evenement_cmr",
    "note_communaute","avenir_culture","depense_mensuelle",
    "conception_libre","email_contact"
]

def load_data():
    if os.path.exists(DATA_FILE):
        return pd.read_csv(DATA_FILE)
    return pd.DataFrame(columns=COLUMNS)

def save_response(row: dict):
    df = load_data()
    new_row = pd.DataFrame([row])
    df = pd.concat([df, new_row], ignore_index=True)
    df.to_csv(DATA_FILE, index=False)

# ── SIDEBAR ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding: 1rem 0;'>
        <div style='font-family:Orbitron,monospace; font-size:1.1rem; color:#b060ff; font-weight:900;'>⛩️ OTAKU CMR</div>
        <div style='font-size:11px; color:rgba(200,180,255,0.5); letter-spacing:2px; margin-top:4px;'>INF 232 — EC2</div>
    </div>
    """, unsafe_allow_html=True)
    st.divider()
    df_side = load_data()
    st.markdown(f"""
    <div style='text-align:center;'>
        <div style='font-family:Orbitron,monospace; font-size:1.8rem; color:#3dffa0;'>{len(df_side)}</div>
        <div style='font-size:11px; color:rgba(180,255,180,0.5); letter-spacing:1px;'>RÉPONSES COLLECTÉES</div>
    </div>
    """, unsafe_allow_html=True)
    st.divider()
    st.markdown("<div style='font-size:12px; color:rgba(200,180,255,0.5); letter-spacing:1px;'>NAVIGATION</div>", unsafe_allow_html=True)
    st.markdown("""
<div style="display:flex;flex-direction:column;gap:6px;">
<a href="/" target="_self" style="display:block;padding:8px 12px;border-radius:6px;background:rgba(160,80,255,0.08);border:1px solid rgba(160,80,255,0.2);color:#c8b0ff;text-decoration:none;font-size:14px;">🏠 Accueil &amp; Formulaire</a>
<a href="/Dashboard" target="_self" style="display:block;padding:8px 12px;border-radius:6px;background:rgba(160,80,255,0.08);border:1px solid rgba(160,80,255,0.2);color:#c8b0ff;text-decoration:none;font-size:14px;">📊 Tableau de bord</a>
<a href="/Analyses" target="_self" style="display:block;padding:8px 12px;border-radius:6px;background:rgba(160,80,255,0.08);border:1px solid rgba(160,80,255,0.2);color:#c8b0ff;text-decoration:none;font-size:14px;">🔬 Analyses descriptives</a>
<a href="/Donnees" target="_self" style="display:block;padding:8px 12px;border-radius:6px;background:rgba(160,80,255,0.08);border:1px solid rgba(160,80,255,0.2);color:#c8b0ff;text-decoration:none;font-size:14px;">🗄️ Données brutes</a>
</div>
""", unsafe_allow_html=True)
    st.divider()
    st.markdown("<div style='font-size:11px; color:rgba(180,160,255,0.4); text-align:center;'>TP INF232 EC2 · Étude Otaku Cameroun</div>", unsafe_allow_html=True)

# ── HERO ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-banner">
    <div class="badge">INF 232 — EC2 — COLLECTE DE DONNÉES</div>
    <div class="hero-title">Culture <span>Otaku</span> au <span class="green">Cameroun</span></div>
    <div class="hero-sub">Formulaire de collecte · Analyse descriptive · Étude communautaire</div>
</div>
""", unsafe_allow_html=True)

# ── FORMULAIRE ───────────────────────────────────────────────────────────────
st.markdown("""
<div style='font-family:Orbitron,monospace; font-size:14px; color:#c8b0ff; letter-spacing:2px; margin-bottom:1rem;'>
    📝 FORMULAIRE DE COLLECTE
</div>
""", unsafe_allow_html=True)

with st.form("otaku_form", clear_on_submit=True):

    # ── SECTION 1 ──
    st.markdown('<div class="section-card"><div class="section-head">01 — PROFIL DU RÉPONDANT</div>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        genre = st.selectbox("Genre *", ["", "Homme", "Femme", "Autre / Préfère ne pas préciser"])
        age = st.selectbox("Tranche d'âge *", ["", "Moins de 15 ans", "15–18 ans", "19–24 ans", "25–30 ans", "31–40 ans", "Plus de 40 ans"])
    with c2:
        ville = st.selectbox("Ville *", ["", "Yaoundé", "Douala", "Bafoussam", "Garoua", "Maroua", "Bamenda", "Ngaoundéré", "Bertoua", "Kribi", "Autre"])
        niveau = st.selectbox("Niveau d'études", ["", "Collège / Lycée", "Licence / BTS (en cours)", "Licence / BTS (obtenu)", "Master (en cours ou obtenu)", "Doctorat", "Autre"])
    st.markdown('</div>', unsafe_allow_html=True)

    # ── SECTION 2 ──
    st.markdown('<div class="section-card"><div class="section-head">02 — IDENTITÉ OTAKU</div>', unsafe_allow_html=True)
    c3, c4 = st.columns(2)
    with c3:
        est_otaku = st.selectbox("Te considères-tu comme otaku ? *", [
            "", "Oui, totalement", "Plutôt oui",
            "Je consomme mais sans me revendiquer", "Non, pas du tout"
        ])
        annees_otaku = st.selectbox("Depuis combien d'années ?", [
            "", "Moins d'1 an", "1–3 ans", "4–6 ans", "7–10 ans", "Plus de 10 ans"
        ])
    with c4:
        decouverte = st.selectbox("Comment as-tu découvert l'anime ? *", [
            "", "À la télé (Cartoon Network, Club Dorothée…)", "Par des amis / famille",
            "Sur Internet (YouTube, TikTok…)", "Via les réseaux sociaux", "Autre"
        ])
        profil_otaku = st.selectbox("Comment tu te définis ?", [
            "", "Casual (de temps en temps)", "Hardcore (très actif)",
            "Cosplayeur/Cosplayeuse", "Créateur de contenu", "Collectionneur"
        ])
    st.markdown('</div>', unsafe_allow_html=True)

    # ── SECTION 3 ──
    st.markdown('<div class="section-card"><div class="section-head">03 — CONSOMMATION DE CONTENU</div>', unsafe_allow_html=True)
    genres_options = ["Shonen (Naruto, DBZ, AOT…)", "Seinen (Tokyo Ghoul, Vinland Saga…)",
                      "Isekai (Re:Zero, SAO…)", "Shojo / Romance", "Slice of Life",
                      "Mecha / SF", "Horreur / Thriller", "Sport (Haikyuu, Kuroko…)"]
    genres_preferes = st.multiselect("Genres préférés (plusieurs choix possibles)", genres_options)

    c5, c6 = st.columns(2)
    with c5:
        heures = st.selectbox("Heures/semaine consacrées à l'anime/manga *", [
            "", "Moins de 2h", "2–5h", "6–10h", "11–20h", "Plus de 20h"
        ])
    with c6:
        depense = st.selectbox("Dépenses mensuelles liées à l'otaku culture", [
            "", "0 FCFA (rien)", "1–2 000 FCFA", "2–5 000 FCFA",
            "5–15 000 FCFA", "Plus de 15 000 FCFA"
        ])

    plat_options = ["Crunchyroll", "Netflix", "YouTube", "Telegram (groupes)", "Téléchargement direct", "Manga papier", "App manga (Manga Plus…)"]
    plateformes = st.multiselect("Plateformes utilisées (plusieurs choix)", plat_options)
    st.markdown('</div>', unsafe_allow_html=True)

    # ── SECTION 4 ──
    st.markdown('<div class="section-card"><div class="section-head">04 — IMPACT SOCIAL & PERSONNEL</div>', unsafe_allow_html=True)
    c7, c8 = st.columns(2)
    with c7:
        famille = st.selectbox("Ta famille accepte ta passion ? *", [
            "", "Oui, totalement", "Partiellement (ils tolèrent)",
            "Non, ils désapprouvent", "Ils ne savent pas"
        ])
        stigma = st.selectbox("As-tu déjà été stigmatisé(e) ? *", [
            "", "Oui, souvent", "Oui, parfois", "Rarement", "Non, jamais"
        ])
    with c8:
        evenement = st.selectbox("As-tu participé à un événement otaku au Cameroun ?", [
            "", "Oui, plusieurs fois", "Oui, une fois", "Non mais j'aimerais",
            "Non, pas intéressé(e)", "Je ne savais pas que ça existait"
        ])

    influ_options = ["Orientation professionnelle / études", "Cercle social (amis via l'anime)",
                     "Apprentissage du japonais", "Créativité (dessin, musique…)",
                     "Valeurs et vision de la vie", "Aucune influence particulière"]
    influences = st.multiselect("La culture otaku a-t-elle influencé ta vie ? (plusieurs choix)", influ_options)
    st.markdown('</div>', unsafe_allow_html=True)

    # ── SECTION 5 ──
    st.markdown('<div class="section-card"><div class="section-head">05 — PERCEPTION & AVENIR</div>', unsafe_allow_html=True)
    note_comm = st.slider(
        "Organisation de la communauté otaku camerounaise (1 = très désorganisée, 5 = très bien organisée) *",
        1, 5, 3
    )
    avenir = st.selectbox("Quel avenir pour la culture otaku au Cameroun ? *", [
        "", "Elle va croître fortement", "Elle va rester stable",
        "Elle va décliner", "Je ne sais pas"
    ])
    conception = st.text_area(
        "En quelques mots, comment tu conçois le fait d'être otaku au Cameroun ?",
        placeholder="Exprime-toi librement… (ex: C'est une passion mal comprise mais qui crée des liens forts)",
        height=100
    )
    email_contact = st.text_input("Ton email (facultatif — pour recevoir les résultats)", placeholder="toi@mail.com")
    st.markdown('</div>', unsafe_allow_html=True)

    submitted = st.form_submit_button("⛩️ SOUMETTRE MA RÉPONSE", use_container_width=True)

# ── TRAITEMENT SOUMISSION ────────────────────────────────────────────────────
if submitted:
    errors = []
    if not genre: errors.append("Genre manquant")
    if not age: errors.append("Âge manquant")
    if not ville: errors.append("Ville manquante")
    if not est_otaku: errors.append("Identité otaku manquante")
    if not decouverte: errors.append("Mode de découverte manquant")
    if not heures: errors.append("Heures/semaine manquantes")
    if not famille: errors.append("Acceptation familiale manquante")
    if not stigma: errors.append("Question stigmatisation manquante")
    if not avenir: errors.append("Vision de l'avenir manquante")

    if errors:
        st.error("⚠️ Merci de compléter les champs obligatoires : " + " · ".join(errors))
    else:
        row = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "genre": genre, "age": age, "ville": ville, "niveau": niveau,
            "est_otaku": est_otaku, "annees_otaku": annees_otaku,
            "decouverte": decouverte, "profil_otaku": profil_otaku,
            "genres_preferes": ", ".join(genres_preferes),
            "heures_semaine": heures, "plateformes": ", ".join(plateformes),
            "famille_accepte": famille, "stigmatise": stigma,
            "influences": ", ".join(influences), "evenement_cmr": evenement,
            "note_communaute": note_comm, "avenir_culture": avenir,
            "depense_mensuelle": depense,
            "conception_libre": conception, "email_contact": email_contact
        }
        save_response(row)
        st.markdown("""
        <div class="success-box">
            <div style='font-size:3rem;'>⛩️</div>
            <h3>Arigatou gozaimasu ! Réponse enregistrée.</h3>
            <p style='color:rgba(180,255,220,0.7); font-size:14px;'>
                Ta participation contribue à l'étude de la culture otaku au Cameroun.<br>
                Consulte le <strong>tableau de bord</strong> pour voir l'évolution des données en temps réel.
            </p>
        </div>
        """, unsafe_allow_html=True)
        st.balloons()
