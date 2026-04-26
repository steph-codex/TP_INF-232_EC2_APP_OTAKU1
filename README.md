# ⛩️ Otaku Cameroun — Application de collecte & analyse de données
### TP INF 232 EC2 · Université · Analyse de données

---

## 🎯 Présentation

Application web de **collecte et d'analyse descriptive** des données sur la culture otaku au Cameroun.  
Développée avec **Python + Streamlit** dans le cadre du TP de INF 232 EC2.

---

## 📁 Structure du projet

```
otaku_cameroun/
├── app.py                    # Page principale : accueil + formulaire
├── pages/
│   ├── 1_Dashboard.py        # Tableau de bord (métriques + graphiques)
│   ├── 2_Analyses.py         # Analyses descriptives approfondies
│   └── 3_Donnees.py          # Données brutes + export CSV
├── data/
│   └── reponses.csv          # Données collectées (généré automatiquement)
├── .streamlit/
│   └── config.toml           # Thème sombre Otaku
├── requirements.txt
└── README.md
```

---

## 🚀 Déploiement sur Streamlit Cloud (GRATUIT)

### Étape 1 — Préparer GitHub
1. Crée un compte sur [github.com](https://github.com) si tu n'en as pas
2. Crée un nouveau dépôt public appelé `otaku-cameroun`
3. Upload tous les fichiers de ce projet (garde la structure des dossiers)

### Étape 2 — Déployer sur Streamlit Cloud
1. Va sur [share.streamlit.io](https://share.streamlit.io)
2. Connecte ton compte GitHub
3. Clique **"New app"**
4. Sélectionne ton dépôt `otaku-cameroun`
5. Fichier principal : `app.py`
6. Clique **"Deploy"** → tu obtiens ton lien public en ~2 minutes !

### Étape 3 — Partager
- Copie le lien généré (ex: `https://otaku-cameroun.streamlit.app`)
- Envoie-le au prof : rollinfrancis28@gmail.com
- Partage dans des groupes otaku camerounais pour collecter des données !

---

## ⚙️ Lancer en local (optionnel)

```bash
pip install -r requirements.txt
streamlit run app.py
```

---

## 📊 Fonctionnalités

| Page | Description |
|------|-------------|
| 🏠 Accueil | Formulaire de collecte en 5 sections |
| 📊 Dashboard | Métriques temps réel + 8 graphiques interactifs |
| 🔬 Analyses | Analyses descriptives approfondies + filtres |
| 🗄️ Données | Tableau de données brutes + export CSV |

---

## 🎨 Technologies

- **Python 3.10+**
- **Streamlit** — Interface web
- **Pandas** — Manipulation des données
- **Plotly** — Visualisations interactives
- **CSV** — Stockage des données

---

*TP INF 232 EC2 · Étude Otaku Cameroun*
