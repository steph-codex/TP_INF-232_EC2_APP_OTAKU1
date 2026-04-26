import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os

st.set_page_config(page_title="Dashboard · Otaku CMR", page_icon="📊", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@400;500;600&display=swap');
html, body, [class*="css"] { font-family: 'Rajdhani', sans-serif; background-color: #0a0a12; color: #e0d8ff; }
.stApp { background-color: #0a0a12; }
section[data-testid="stSidebar"] { background: #0d0820 !important; border-right: 1px solid rgba(160,80,255,0.2); }
section[data-testid="stSidebar"] * { color: #c8b0ff !important; }
.page-title { font-family: 'Orbitron', monospace; font-size: 1.6rem; font-weight: 900; color: #fff; margin-bottom: 0.3rem; }
.page-title span { color: #b060ff; }
.metric-card { background: rgba(160,80,255,0.08); border: 1px solid rgba(160,80,255,0.25); border-radius: 10px; padding: 1.2rem; text-align: center; }
.metric-num { font-family: 'Orbitron', monospace; font-size: 2.2rem; font-weight: 900; color: #b060ff; }
.metric-num.green { color: #3dffa0; }
.metric-num.amber { color: #ffcc44; }
.metric-label { font-size: 11px; color: rgba(200,180,255,0.55); letter-spacing: 1.5px; margin-top: 4px; }
.chart-card { background: rgba(255,255,255,0.02); border: 1px solid rgba(160,80,255,0.15); border-radius: 10px; padding: 1.2rem; margin-bottom: 1rem; }
.chart-title { font-family: 'Orbitron', monospace; font-size: 11px; color: #3dffa0; letter-spacing: 2px; margin-bottom: 0.8rem; }
.stButton > button { background: linear-gradient(135deg, #6a00cc, #3d00a0) !important; color: #fff !important; border: 1px solid rgba(180,100,255,0.4) !important; font-family: 'Orbitron', monospace !important; font-size: 11px !important; letter-spacing: 2px !important; border-radius: 4px !important; }
hr { border-color: rgba(160,80,255,0.15) !important; }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("<div style='text-align:center;padding:1rem 0;'><div style='font-family:Orbitron,monospace;font-size:1.1rem;color:#b060ff;font-weight:900;'>⛩️ OTAKU CMR</div><div style='font-size:11px;color:rgba(200,180,255,0.5);letter-spacing:2px;margin-top:4px;'>INF 232 — EC2</div></div>", unsafe_allow_html=True)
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

PLOTLY_THEME = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Rajdhani", color="#c8b0ff"),
    margin=dict(t=30, b=20, l=10, r=10),
)
COLORS = ["#b060ff","#3dffa0","#ff6bb0","#ffcc44","#60c8ff","#ff8c44","#c8ff44","#ff4444"]

st.markdown('<div class="page-title">📊 Tableau de <span>Bord</span></div>', unsafe_allow_html=True)
st.markdown('<div style="font-size:13px;color:rgba(200,180,255,0.5);letter-spacing:1px;margin-bottom:1.5rem;">Vue d\'ensemble des données collectées en temps réel</div>', unsafe_allow_html=True)

if not os.path.exists(DATA_FILE):
    st.warning("⏳ Aucune donnée collectée pour l'instant. Soumettez des réponses via l'accueil.")
    st.stop()

df = pd.read_csv(DATA_FILE)
if df.empty:
    st.warning("⏳ Aucune donnée collectée pour l'instant.")
    st.stop()

# ── MÉTRIQUES ────────────────────────────────────────────────────────────────
c1, c2, c3, c4, c5 = st.columns(5)
with c1:
    st.markdown(f'<div class="metric-card"><div class="metric-num">{len(df)}</div><div class="metric-label">RÉPONSES TOTALES</div></div>', unsafe_allow_html=True)
with c2:
    villes = df["ville"].nunique()
    st.markdown(f'<div class="metric-card"><div class="metric-num green">{villes}</div><div class="metric-label">VILLES REPRÉSENTÉES</div></div>', unsafe_allow_html=True)
with c3:
    note_moy = round(df["note_communaute"].mean(), 1) if "note_communaute" in df.columns else "–"
    st.markdown(f'<div class="metric-card"><div class="metric-num amber">{note_moy}/5</div><div class="metric-label">NOTE COMMUNAUTÉ MOY.</div></div>', unsafe_allow_html=True)
with c4:
    pct_otaku = round(df["est_otaku"].isin(["Oui, totalement","Plutôt oui"]).sum() / len(df) * 100) if len(df) > 0 else 0
    st.markdown(f'<div class="metric-card"><div class="metric-num">{pct_otaku}%</div><div class="metric-label">SE DISENT OTAKU</div></div>', unsafe_allow_html=True)
with c5:
    pct_stig = round(df["stigmatise"].isin(["Oui, souvent","Oui, parfois"]).sum() / len(df) * 100) if len(df) > 0 else 0
    st.markdown(f'<div class="metric-card"><div class="metric-num" style="color:#ff6b6b;">{pct_stig}%</div><div class="metric-label">ONT ÉTÉ STIGMATISÉS</div></div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── GRAPHIQUES ROW 1 ─────────────────────────────────────────────────────────
col1, col2, col3 = st.columns([1.2, 1.2, 1])

with col1:
    st.markdown('<div class="chart-card"><div class="chart-title">RÉPARTITION PAR GENRE</div>', unsafe_allow_html=True)
    genre_counts = df["genre"].value_counts().reset_index()
    genre_counts.columns = ["Genre", "Nombre"]
    fig = px.pie(genre_counts, names="Genre", values="Nombre", color_discrete_sequence=COLORS, hole=0.5)
    fig.update_layout(**PLOTLY_THEME)
    fig.update_traces(textfont_color="#fff", textfont_size=13)
    st.plotly_chart(fig, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="chart-card"><div class="chart-title">TRANCHE D\'ÂGE</div>', unsafe_allow_html=True)
    age_order = ["Moins de 15 ans","15–18 ans","19–24 ans","25–30 ans","31–40 ans","Plus de 40 ans"]
    age_counts = df["age"].value_counts().reindex(age_order, fill_value=0).reset_index()
    age_counts.columns = ["Âge", "Nombre"]
    fig2 = px.bar(age_counts, x="Âge", y="Nombre", color="Âge", color_discrete_sequence=COLORS)
    fig2.update_layout(**PLOTLY_THEME, showlegend=False)
    fig2.update_xaxes(tickangle=-30, tickfont_size=11)
    st.plotly_chart(fig2, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col3:
    st.markdown('<div class="chart-card"><div class="chart-title">IDENTITÉ OTAKU</div>', unsafe_allow_html=True)
    otaku_counts = df["est_otaku"].value_counts().reset_index()
    otaku_counts.columns = ["Statut", "Nombre"]
    fig3 = px.pie(otaku_counts, names="Statut", values="Nombre", color_discrete_sequence=COLORS, hole=0.4)
    fig3.update_layout(**PLOTLY_THEME)
    fig3.update_traces(textfont_color="#fff", textfont_size=12)
    st.plotly_chart(fig3, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ── GRAPHIQUES ROW 2 ─────────────────────────────────────────────────────────
col4, col5 = st.columns([1.5, 1])

with col4:
    st.markdown('<div class="chart-card"><div class="chart-title">TOP VILLES REPRÉSENTÉES</div>', unsafe_allow_html=True)
    ville_counts = df["ville"].value_counts().head(8).reset_index()
    ville_counts.columns = ["Ville", "Nombre"]
    fig4 = px.bar(ville_counts, x="Nombre", y="Ville", orientation="h", color="Nombre",
                  color_continuous_scale=["#3d00a0","#b060ff","#3dffa0"])
    fig4.update_layout(**PLOTLY_THEME, coloraxis_showscale=False)
    fig4.update_yaxes(tickfont_size=12)
    st.plotly_chart(fig4, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col5:
    st.markdown('<div class="chart-card"><div class="chart-title">HEURES/SEMAINE</div>', unsafe_allow_html=True)
    heures_order = ["Moins de 2h","2–5h","6–10h","11–20h","Plus de 20h"]
    h_counts = df["heures_semaine"].value_counts().reindex(heures_order, fill_value=0).reset_index()
    h_counts.columns = ["Heures", "Nombre"]
    fig5 = px.funnel(h_counts, x="Nombre", y="Heures", color_discrete_sequence=["#b060ff"])
    fig5.update_layout(**PLOTLY_THEME)
    st.plotly_chart(fig5, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ── NOTE COMMUNAUTÉ ──────────────────────────────────────────────────────────
st.markdown('<div class="chart-card"><div class="chart-title">NOTE D\'ORGANISATION DE LA COMMUNAUTÉ OTAKU CAMEROUNAISE</div>', unsafe_allow_html=True)
col6, col7 = st.columns([2, 1])
with col6:
    note_counts = df["note_communaute"].value_counts().sort_index().reset_index()
    note_counts.columns = ["Note", "Nombre"]
    fig6 = px.bar(note_counts, x="Note", y="Nombre", color="Note",
                  color_continuous_scale=["#ff4444","#ff8c44","#ffcc44","#3dffa0","#00cc77"],
                  labels={"Note": "Note /5", "Nombre": "Répondants"})
    fig6.update_layout(**PLOTLY_THEME, coloraxis_showscale=False)
    st.plotly_chart(fig6, use_container_width=True)
with col7:
    avg = df["note_communaute"].mean()
    fig7 = go.Figure(go.Indicator(
        mode="gauge+number",
        value=avg,
        domain={"x": [0,1], "y": [0,1]},
        gauge={"axis": {"range": [1,5]},
               "bar": {"color": "#b060ff"},
               "bgcolor": "rgba(0,0,0,0)",
               "steps": [
                   {"range": [1,2], "color": "rgba(255,68,68,0.2)"},
                   {"range": [2,3], "color": "rgba(255,200,68,0.2)"},
                   {"range": [3,4], "color": "rgba(61,255,160,0.15)"},
                   {"range": [4,5], "color": "rgba(61,255,160,0.3)"},
               ]},
        number={"suffix": "/5", "font": {"color": "#b060ff", "size": 36, "family": "Orbitron"}},
        title={"text": "Moyenne", "font": {"color": "#c8b0ff", "size": 13}}
    ))
    fig7.update_layout(paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#c8b0ff"), height=200, margin=dict(t=20,b=10,l=10,r=10))
    st.plotly_chart(fig7, use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)

# ── AVENIR ───────────────────────────────────────────────────────────────────
st.markdown('<div class="chart-card"><div class="chart-title">VISION DE L\'AVENIR DE LA CULTURE OTAKU AU CAMEROUN</div>', unsafe_allow_html=True)
avenir_counts = df["avenir_culture"].value_counts().reset_index()
avenir_counts.columns = ["Vision", "Nombre"]
fig8 = px.bar(avenir_counts, x="Vision", y="Nombre", color="Vision", color_discrete_sequence=COLORS)
fig8.update_layout(**PLOTLY_THEME, showlegend=False)
st.plotly_chart(fig8, use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)

st.caption("🔄 Données mises à jour en temps réel · Rafraîchis la page pour voir les nouvelles réponses")
