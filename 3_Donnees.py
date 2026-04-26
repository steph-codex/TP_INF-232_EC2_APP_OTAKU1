import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Données · Otaku CMR", page_icon="🗄️", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@400;500;600&display=swap');
html, body, [class*="css"] { font-family: 'Rajdhani', sans-serif; background-color: #0a0a12; color: #e0d8ff; }
.stApp { background-color: #0a0a12; }
section[data-testid="stSidebar"] { background: #0d0820 !important; border-right: 1px solid rgba(160,80,255,0.2); }
section[data-testid="stSidebar"] * { color: #c8b0ff !important; }
.page-title { font-family: 'Orbitron', monospace; font-size: 1.6rem; font-weight: 900; color: #fff; margin-bottom: 0.3rem; }
.page-title span { color: #ffcc44; }
.stButton > button { background: linear-gradient(135deg, #6a00cc, #3d00a0) !important; color: #fff !important; border: 1px solid rgba(180,100,255,0.4) !important; font-family: 'Orbitron', monospace !important; font-size: 11px !important; letter-spacing: 2px !important; border-radius: 4px !important; }
hr { border-color: rgba(160,80,255,0.15) !important; }
.stDataFrame { border: 1px solid rgba(160,80,255,0.2) !important; border-radius: 8px !important; }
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

st.markdown('<div class="page-title">🗄️ Données <span>Brutes</span></div>', unsafe_allow_html=True)
st.markdown('<div style="font-size:13px;color:rgba(200,180,255,0.5);letter-spacing:1px;margin-bottom:1.5rem;">Toutes les réponses collectées · Filtrage · Export CSV</div>', unsafe_allow_html=True)

if not os.path.exists(DATA_FILE):
    st.warning("⏳ Aucune donnée collectée pour l'instant.")
    st.stop()

df = pd.read_csv(DATA_FILE)
if df.empty:
    st.warning("⏳ Aucune réponse enregistrée.")
    st.stop()

# ── INFOS ─────────────────────────────────────────────────────────────────────
c1, c2, c3 = st.columns(3)
with c1:
    st.markdown(f'<div style="background:rgba(160,80,255,0.08);border:1px solid rgba(160,80,255,0.25);border-radius:10px;padding:1rem;text-align:center;"><div style="font-family:Orbitron,monospace;font-size:2rem;color:#b060ff;">{len(df)}</div><div style="font-size:11px;color:rgba(200,180,255,0.5);letter-spacing:1px;">RÉPONSES</div></div>', unsafe_allow_html=True)
with c2:
    st.markdown(f'<div style="background:rgba(61,255,160,0.06);border:1px solid rgba(61,255,160,0.25);border-radius:10px;padding:1rem;text-align:center;"><div style="font-family:Orbitron,monospace;font-size:2rem;color:#3dffa0;">{len(df.columns)}</div><div style="font-size:11px;color:rgba(180,255,180,0.5);letter-spacing:1px;">VARIABLES</div></div>', unsafe_allow_html=True)
with c3:
    last = df["timestamp"].iloc[-1] if "timestamp" in df.columns else "–"
    st.markdown(f'<div style="background:rgba(255,200,68,0.06);border:1px solid rgba(255,200,68,0.25);border-radius:10px;padding:1rem;text-align:center;"><div style="font-family:Orbitron,monospace;font-size:1.1rem;color:#ffcc44;">{str(last)[:16]}</div><div style="font-size:11px;color:rgba(255,200,68,0.5);letter-spacing:1px;">DERNIÈRE RÉPONSE</div></div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── FILTRES ───────────────────────────────────────────────────────────────────
with st.expander("🎛️ FILTRES"):
    fc1, fc2 = st.columns(2)
    with fc1:
        villes = ["Toutes"] + sorted(df["ville"].dropna().unique().tolist())
        f_ville = st.selectbox("Ville", villes)
    with fc2:
        genres = ["Tous"] + sorted(df["genre"].dropna().unique().tolist())
        f_genre = st.selectbox("Genre", genres)

dff = df.copy()
if f_ville != "Toutes": dff = dff[dff["ville"] == f_ville]
if f_genre != "Tous": dff = dff[dff["genre"] == f_genre]

# ── TABLEAU ───────────────────────────────────────────────────────────────────
cols_display = ["timestamp","genre","age","ville","est_otaku","heures_semaine","famille_accepte","stigmatise","note_communaute","avenir_culture"]
cols_display = [c for c in cols_display if c in dff.columns]
st.dataframe(
    dff[cols_display].reset_index(drop=True),
    use_container_width=True,
    height=400
)

st.markdown("<br>", unsafe_allow_html=True)

# ── EXPORT ────────────────────────────────────────────────────────────────────
csv = dff.to_csv(index=False).encode("utf-8")
st.download_button(
    label="⬇️ TÉLÉCHARGER LES DONNÉES (CSV)",
    data=csv,
    file_name="otaku_cameroun_donnees.csv",
    mime="text/csv",
    use_container_width=True
)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown('<div style="font-family:Orbitron,monospace;font-size:11px;color:#3dffa0;letter-spacing:2px;margin-bottom:0.8rem;">APERÇU COMPLET — TOUTES LES COLONNES</div>', unsafe_allow_html=True)
st.dataframe(dff.reset_index(drop=True), use_container_width=True, height=350)
