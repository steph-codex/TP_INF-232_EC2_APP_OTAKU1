import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from collections import Counter
import os

st.set_page_config(page_title="Analyses · Otaku CMR", page_icon="🔬", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@400;500;600&display=swap');
html, body, [class*="css"] { font-family: 'Rajdhani', sans-serif; background-color: #0a0a12; color: #e0d8ff; }
.stApp { background-color: #0a0a12; }
section[data-testid="stSidebar"] { background: #0d0820 !important; border-right: 1px solid rgba(160,80,255,0.2); }
section[data-testid="stSidebar"] * { color: #c8b0ff !important; }
.page-title { font-family: 'Orbitron', monospace; font-size: 1.6rem; font-weight: 900; color: #fff; margin-bottom: 0.3rem; }
.page-title span { color: #3dffa0; }
.chart-card { background: rgba(255,255,255,0.02); border: 1px solid rgba(160,80,255,0.15); border-radius: 10px; padding: 1.2rem; margin-bottom: 1rem; }
.chart-title { font-family: 'Orbitron', monospace; font-size: 11px; color: #3dffa0; letter-spacing: 2px; margin-bottom: 0.8rem; }
.insight-box { background: rgba(61,255,160,0.06); border-left: 3px solid #3dffa0; border-radius: 0 8px 8px 0; padding: 0.8rem 1rem; margin-top: 0.8rem; font-size: 14px; color: rgba(200,255,220,0.85); }
.stat-row { display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 1rem; }
.stat-pill { background: rgba(160,80,255,0.12); border: 1px solid rgba(160,80,255,0.3); border-radius: 20px; padding: 4px 14px; font-size: 13px; color: #c8b0ff; }
hr { border-color: rgba(160,80,255,0.15) !important; }
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("<div style='text-align:center;padding:1rem 0;'><div style='font-family:Orbitron,monospace;font-size:1.1rem;color:#b060ff;font-weight:900;'>⛩️ OTAKU CMR</div></div>", unsafe_allow_html=True)
    st.divider()
    st.markdown("""
<div style="display:flex;flex-direction:column;gap:6px;">
<a href="/" target="_self" style="display:block;padding:8px 12px;border-radius:6px;background:rgba(160,80,255,0.08);border:1px solid rgba(160,80,255,0.2);color:#c8b0ff;text-decoration:none;font-size:14px;">🏠 Accueil &amp; Formulaire</a>
<a href="/Dashboard" target="_self" style="display:block;padding:8px 12px;border-radius:6px;background:rgba(160,80,255,0.08);border:1px solid rgba(160,80,255,0.2);color:#c8b0ff;text-decoration:none;font-size:14px;">📊 Tableau de bord</a>
<a href="/Analyses" target="_self" style="display:block;padding:8px 12px;border-radius:6px;background:rgba(160,80,255,0.08);border:1px solid rgba(160,80,255,0.2);color:#c8b0ff;text-decoration:none;font-size:14px;">🔬 Analyses descriptives</a>
<a href="/Donnees" target="_self" style="display:block;padding:8px 12px;border-radius:6px;background:rgba(160,80,255,0.08);border:1px solid rgba(160,80,255,0.2);color:#c8b0ff;text-decoration:none;font-size:14px;">🗄️ Données brutes</a>
</div>
""", unsafe_allow_html=True)

DATA_FILE = "data/reponses.csv"
PLOTLY_THEME = dict(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font=dict(family="Rajdhani", color="#c8b0ff"), margin=dict(t=30, b=20, l=10, r=10))
COLORS = ["#b060ff","#3dffa0","#ff6bb0","#ffcc44","#60c8ff","#ff8c44","#c8ff44","#ff4444","#aa44ff","#44ffcc"]

st.markdown('<div class="page-title">🔬 <span>Analyses</span> Descriptives</div>', unsafe_allow_html=True)
st.markdown('<div style="font-size:13px;color:rgba(200,180,255,0.5);letter-spacing:1px;margin-bottom:1.5rem;">Exploration approfondie des données · Corrélations · Tendances</div>', unsafe_allow_html=True)

if not os.path.exists(DATA_FILE):
    st.warning("⏳ Aucune donnée disponible. Collectez d'abord des réponses.")
    st.stop()

df = pd.read_csv(DATA_FILE)
if df.empty or len(df) < 2:
    st.warning("⏳ Pas encore assez de données pour des analyses (minimum 2 réponses).")
    st.stop()

# ── FILTRES ───────────────────────────────────────────────────────────────────
with st.expander("🎛️ FILTRES — Affiner l'analyse", expanded=False):
    fc1, fc2, fc3 = st.columns(3)
    with fc1:
        villes_dispo = ["Toutes"] + sorted(df["ville"].dropna().unique().tolist())
        filtre_ville = st.selectbox("Ville", villes_dispo)
    with fc2:
        ages_dispo = ["Tous"] + sorted(df["age"].dropna().unique().tolist())
        filtre_age = st.selectbox("Tranche d'âge", ages_dispo)
    with fc3:
        genres_dispo = ["Tous"] + sorted(df["genre"].dropna().unique().tolist())
        filtre_genre = st.selectbox("Genre", genres_dispo)

dff = df.copy()
if filtre_ville != "Toutes": dff = dff[dff["ville"] == filtre_ville]
if filtre_age != "Tous": dff = dff[dff["age"] == filtre_age]
if filtre_genre != "Tous": dff = dff[dff["genre"] == filtre_genre]

st.markdown(f'<div style="font-size:12px;color:rgba(61,255,160,0.7);margin-bottom:1rem;">✅ {len(dff)} réponse(s) analysée(s) après filtrage</div>', unsafe_allow_html=True)

# ── DÉCOUVERTE & PROFILS ──────────────────────────────────────────────────────
col1, col2 = st.columns(2)

with col1:
    st.markdown('<div class="chart-card"><div class="chart-title">MODE DE DÉCOUVERTE DE L\'ANIME</div>', unsafe_allow_html=True)
    dec = dff["decouverte"].value_counts().reset_index()
    dec.columns = ["Mode", "Nombre"]
    fig = px.bar(dec, x="Nombre", y="Mode", orientation="h", color="Nombre",
                 color_continuous_scale=["#3d00a0","#b060ff","#3dffa0"])
    fig.update_layout(**PLOTLY_THEME, coloraxis_showscale=False)
    st.plotly_chart(fig, use_container_width=True)
    if len(dec) > 0:
        top = dec.iloc[0]["Mode"]
        st.markdown(f'<div class="insight-box">💡 La découverte via <strong>{top}</strong> est la plus fréquente dans cet échantillon.</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="chart-card"><div class="chart-title">PROFIL DANS LA COMMUNAUTÉ</div>', unsafe_allow_html=True)
    profil = dff["profil_otaku"].dropna().value_counts().reset_index()
    profil.columns = ["Profil", "Nombre"]
    fig2 = px.pie(profil, names="Profil", values="Nombre", color_discrete_sequence=COLORS, hole=0.45)
    fig2.update_layout(**PLOTLY_THEME)
    fig2.update_traces(textfont_color="#fff", textfont_size=12)
    st.plotly_chart(fig2, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ── GENRES ANIME ─────────────────────────────────────────────────────────────
st.markdown('<div class="chart-card"><div class="chart-title">GENRES D\'ANIME LES PLUS POPULAIRES</div>', unsafe_allow_html=True)
all_genres = []
for val in dff["genres_preferes"].dropna():
    all_genres.extend([g.strip() for g in str(val).split(",") if g.strip()])
if all_genres:
    genre_counter = Counter(all_genres)
    gdf = pd.DataFrame(genre_counter.most_common(), columns=["Genre", "Votes"])
    fig3 = px.bar(gdf, x="Genre", y="Votes", color="Votes",
                  color_continuous_scale=["#3d00a0","#b060ff","#3dffa0"])
    fig3.update_layout(**PLOTLY_THEME, coloraxis_showscale=False)
    st.plotly_chart(fig3, use_container_width=True)
    top_genre = gdf.iloc[0]["Genre"] if len(gdf) > 0 else "N/A"
    st.markdown(f'<div class="insight-box">🎌 Le genre <strong>{top_genre}</strong> domine les préférences de la communauté otaku camerounaise.</div>', unsafe_allow_html=True)
else:
    st.info("Pas encore de données sur les genres.")
st.markdown('</div>', unsafe_allow_html=True)

# ── PLATEFORMES ───────────────────────────────────────────────────────────────
st.markdown('<div class="chart-card"><div class="chart-title">PLATEFORMES DE CONSOMMATION</div>', unsafe_allow_html=True)
all_plat = []
for val in dff["plateformes"].dropna():
    all_plat.extend([p.strip() for p in str(val).split(",") if p.strip()])
if all_plat:
    plat_counter = Counter(all_plat)
    pdf2 = pd.DataFrame(plat_counter.most_common(), columns=["Plateforme", "Utilisateurs"])
    col_p1, col_p2 = st.columns([2, 1])
    with col_p1:
        fig4 = px.bar(pdf2, x="Utilisateurs", y="Plateforme", orientation="h", color="Utilisateurs",
                      color_continuous_scale=["#3d00a0","#b060ff","#3dffa0"])
        fig4.update_layout(**PLOTLY_THEME, coloraxis_showscale=False)
        st.plotly_chart(fig4, use_container_width=True)
    with col_p2:
        fig5 = px.pie(pdf2.head(5), names="Plateforme", values="Utilisateurs",
                      color_discrete_sequence=COLORS, hole=0.4)
        fig5.update_layout(**PLOTLY_THEME)
        fig5.update_traces(textfont_color="#fff", textfont_size=11)
        st.plotly_chart(fig5, use_container_width=True)
else:
    st.info("Pas encore de données sur les plateformes.")
st.markdown('</div>', unsafe_allow_html=True)

# ── IMPACT SOCIAL ─────────────────────────────────────────────────────────────
col3, col4 = st.columns(2)

with col3:
    st.markdown('<div class="chart-card"><div class="chart-title">ACCEPTATION FAMILIALE</div>', unsafe_allow_html=True)
    fam = dff["famille_accepte"].value_counts().reset_index()
    fam.columns = ["Réponse", "Nombre"]
    color_map = {
        "Oui, totalement": "#3dffa0",
        "Partiellement (ils tolèrent)": "#ffcc44",
        "Non, ils désapprouvent": "#ff4444",
        "Ils ne savent pas": "#888"
    }
    fam["color"] = fam["Réponse"].map(color_map).fillna("#b060ff")
    fig6 = px.pie(fam, names="Réponse", values="Nombre",
                  color="Réponse", color_discrete_map=color_map, hole=0.45)
    fig6.update_layout(**PLOTLY_THEME)
    fig6.update_traces(textfont_color="#fff", textfont_size=11)
    st.plotly_chart(fig6, use_container_width=True)
    pct_accept = round(dff["famille_accepte"].eq("Oui, totalement").sum() / len(dff) * 100) if len(dff) > 0 else 0
    st.markdown(f'<div class="insight-box">👨‍👩‍👧 Seulement <strong>{pct_accept}%</strong> des répondants ont une famille qui accepte totalement leur passion.</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col4:
    st.markdown('<div class="chart-card"><div class="chart-title">STIGMATISATION SOCIALE</div>', unsafe_allow_html=True)
    stig = dff["stigmatise"].value_counts().reset_index()
    stig.columns = ["Réponse", "Nombre"]
    stig_color = {
        "Oui, souvent": "#ff4444", "Oui, parfois": "#ff8c44",
        "Rarement": "#ffcc44", "Non, jamais": "#3dffa0"
    }
    fig7 = px.bar(stig, x="Réponse", y="Nombre", color="Réponse",
                  color_discrete_map=stig_color)
    fig7.update_layout(**PLOTLY_THEME, showlegend=False)
    st.plotly_chart(fig7, use_container_width=True)
    pct_stig = round(dff["stigmatise"].isin(["Oui, souvent","Oui, parfois"]).sum() / len(dff) * 100) if len(dff) > 0 else 0
    st.markdown(f'<div class="insight-box">⚠️ <strong>{pct_stig}%</strong> des répondants ont déjà subi de la stigmatisation liée à leur passion otaku.</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ── INFLUENCES ────────────────────────────────────────────────────────────────
st.markdown('<div class="chart-card"><div class="chart-title">INFLUENCES DE LA CULTURE OTAKU SUR LA VIE DES RÉPONDANTS</div>', unsafe_allow_html=True)
all_inf = []
for val in dff["influences"].dropna():
    all_inf.extend([i.strip() for i in str(val).split(",") if i.strip()])
if all_inf:
    inf_counter = Counter(all_inf)
    idf = pd.DataFrame(inf_counter.most_common(), columns=["Domaine", "Mentions"])
    fig8 = px.bar(idf, x="Mentions", y="Domaine", orientation="h", color="Mentions",
                  color_continuous_scale=["#3d00a0","#b060ff","#3dffa0"])
    fig8.update_layout(**PLOTLY_THEME, coloraxis_showscale=False)
    st.plotly_chart(fig8, use_container_width=True)
else:
    st.info("Pas encore de données sur les influences.")
st.markdown('</div>', unsafe_allow_html=True)

# ── STATISTIQUES NUMÉRIQUES ───────────────────────────────────────────────────
st.markdown('<div class="chart-card"><div class="chart-title">STATISTIQUES DESCRIPTIVES — NOTE COMMUNAUTÉ</div>', unsafe_allow_html=True)
if "note_communaute" in dff.columns and dff["note_communaute"].notna().sum() > 0:
    notes = dff["note_communaute"].dropna()
    c_s1, c_s2, c_s3, c_s4, c_s5 = st.columns(5)
    stats = [("MOYENNE", round(notes.mean(),2)), ("MÉDIANE", round(notes.median(),2)),
             ("ÉCART-TYPE", round(notes.std(),2)), ("MIN", int(notes.min())), ("MAX", int(notes.max()))]
    colors_s = ["#b060ff","#3dffa0","#ffcc44","#ff6bb0","#60c8ff"]
    for col, (label, val), clr in zip([c_s1,c_s2,c_s3,c_s4,c_s5], stats, colors_s):
        with col:
            st.markdown(f'<div style="background:rgba(255,255,255,0.03);border:1px solid rgba(160,80,255,0.2);border-radius:8px;padding:1rem;text-align:center;"><div style="font-family:Orbitron,monospace;font-size:1.5rem;font-weight:900;color:{clr};">{val}</div><div style="font-size:11px;color:rgba(200,180,255,0.5);letter-spacing:1px;margin-top:4px;">{label}</div></div>', unsafe_allow_html=True)

    fig9 = px.histogram(notes, nbins=5, color_discrete_sequence=["#b060ff"],
                        labels={"value": "Note /5", "count": "Nombre"})
    fig9.update_layout(**PLOTLY_THEME)
    st.plotly_chart(fig9, use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)

# ── TÉMOIGNAGES ───────────────────────────────────────────────────────────────
conceptions = dff["conception_libre"].dropna().str.strip()
conceptions = conceptions[conceptions != ""]
if not conceptions.empty:
    st.markdown('<div class="chart-card"><div class="chart-title">TÉMOIGNAGES — ÊTRE OTAKU AU CAMEROUN</div>', unsafe_allow_html=True)
    for i, txt in enumerate(conceptions.head(8)):
        st.markdown(f"""
        <div style="background:rgba(160,80,255,0.06);border-left:3px solid #b060ff;border-radius:0 8px 8px 0;
                    padding:0.8rem 1rem;margin-bottom:0.6rem;font-size:14px;color:rgba(220,210,255,0.85);
                    font-style:italic;">
            « {txt} »
        </div>
        """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
