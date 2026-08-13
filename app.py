from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


st.set_page_config(
    page_title="FIG | Flood Industrial Guard",
    page_icon="🌊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

DATA_DIR = Path(__file__).parent / "data"
nodes = pd.read_csv(DATA_DIR / "nodes.csv")
penerima = pd.read_csv(DATA_DIR / "penerima_log.csv")


st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Outfit:wght@500;600;700;800&display=swap');
    :root { --ink:#18222c; --muted:#70808e; --green:#1c5d82; --green-dark:#0f3d5c; --amber:#e08a2c; --line:#dce5e9; --bg:#f3f7f8; }
    .stApp { background:var(--bg); font-family:'DM Sans',sans-serif; color:var(--ink); }
    #MainMenu, footer, header, [data-testid="stHeader"] { display:none !important; }
    /* Hilangkan hanya offset bawaan sebelum header FIG, bukan jarak konten di bawahnya. */
    [data-testid="stAppViewContainer"], [data-testid="stMain"] { padding-top:0 !important; margin-top:0 !important; }
    .block-container, [data-testid="stMainBlockContainer"] { max-width:1540px; padding-top:0 !important; margin-top:0 !important; }
    .block-container { padding-right:2rem !important; padding-bottom:2.2rem !important; padding-left:2rem !important; }
    [data-testid="stSidebar"] { display:none; }
    .fig-header { background:linear-gradient(105deg,var(--green-dark) 0%,#1c6a92 52%,var(--green-dark) 100%); width:100vw; margin:0 0 26px calc(50% - 50vw); padding:13px max(2.3rem, calc((100vw - 1540px) / 2 + 2rem)); color:white; box-shadow:0 2px 10px rgba(15,61,92,.24); }
    .head-row { max-width:1540px; margin:auto; display:flex; justify-content:center; align-items:center; text-align:center; }
    .brand { display:flex; align-items:center; justify-content:center; }
    .brand-name { font-family:'Outfit',sans-serif; font-size:21px; font-weight:800; letter-spacing:.15px; }
    .brand-sub { font-size:12.5px; opacity:.83; margin-top:1px; }
    .live { font-size:12px; font-weight:700; background:#eaf3f8; color:var(--green); padding:7px 12px; border-radius:7px; white-space:nowrap; }
    .live-dot { color:var(--amber); font-size:15px; vertical-align:-1px; }
    .page-title { text-align:center; margin: 0 0 22px; }
    .page-title h1 { font-family:'Outfit',sans-serif; font-size:29px; line-height:1.15; margin:0; font-weight:800; color:#1d2933; }
    .page-title p { margin:5px 0 0; color:#74808b; font-size:14.5px; }
    /* `key="settings-panel"` memberi container ini class st-key-settings-panel. */
    .st-key-settings-panel { background:#ffffff; border:1px solid #e1e8eb; border-radius:14px; box-shadow:0 4px 16px rgba(24,34,44,.10); box-sizing:border-box; padding:22px; }
    .st-key-settings-panel, .st-key-settings-panel * { font-family:'DM Sans',sans-serif; }
    .st-key-settings-panel h3 { color:#1d2933; font-family:'Outfit',sans-serif; font-size:20px; font-weight:700; line-height:1.2; margin:0 0 3px; }
    .st-key-settings-panel .section-label { color:#465866; font-size:13px; font-weight:700; letter-spacing:0; text-transform:none; margin:10px 0 3px; }
    .st-key-settings-panel .site-info { background:#eaf3f8; border-left:4px solid var(--green); border-radius:5px; padding:9px 11px; margin:1px 0 2px; }
    .st-key-settings-panel .site-info b { display:block; color:var(--green-dark); font-size:13px; font-weight:700; }
    .st-key-settings-panel .site-info span { color:#527388; font-size:12px; }
    .st-key-settings-panel .control-note { font-size:12px; color:#72808b; line-height:1.45; margin:1px 0 0; }
    .st-key-settings-panel [data-testid="stSelectbox"] { margin-bottom:0; }
    .st-key-settings-panel [data-testid="stSlider"] { margin:0; }
    .st-key-settings-panel [data-testid="stToggle"] { margin:0; }
    .st-key-settings-panel [data-testid="stSelectbox"] label,
    .st-key-settings-panel [data-testid="stSlider"] label,
    .st-key-settings-panel [data-testid="stToggle"] label { color:#40505d !important; font-family:'DM Sans',sans-serif !important; font-size:13px !important; font-weight:600 !important; }
    .st-key-area-card { background:#fff; border:1px solid #e1e8eb; border-radius:12px; box-shadow:0 3px 12px rgba(20,45,58,.055); box-sizing:border-box; overflow:hidden; padding:0 16px 16px; }
    .st-key-area-card[data-testid="stVerticalBlock"], .st-key-area-card [data-testid="stVerticalBlock"] { gap:20px !important; }
    .st-key-area-card .card-bar { background:linear-gradient(90deg,var(--green-dark),#1c6a92); color:#fff; border-radius:11px 11px 0 0; padding:14px 16px; margin:0 -16px; font-family:'Outfit',sans-serif; font-size:16px; font-weight:700; }
    .st-key-area-card .risk-strip { display:flex; align-items:center; justify-content:space-between; padding:11px 14px; border-radius:8px; color:white; margin:0; }
    .risk-strip .place { font-size:14px; font-weight:700; } .risk-strip .update { font-size:12px; opacity:.9; }
    .metric { border:1px solid #e3eaed; border-radius:10px; padding:14px 14px 12px; min-height:112px; background:#fff; }
    .metric .label { color:#6b7884; font-size:11px; font-weight:700; letter-spacing:.065em; }
    .metric .value { font-family:'Outfit',sans-serif; color:#1c2d37; font-size:29px; font-weight:800; line-height:1.08; margin:7px 0 4px; }
    .metric .caption { color:#798692; font-size:12px; }
    .metric.danger { border-top:4px solid #db4b4b; } .metric.rain { border-top:4px solid #2c8eb9; } .metric.asset { border-top:4px solid #d49331; }
    .prediction-card { display:flex; align-items:center; justify-content:space-between; gap:16px; background:#fff; border:1px solid #e3eaed; border-left:4px solid var(--prediction-color); border-radius:10px; box-shadow:0 3px 12px rgba(20,45,58,.055); padding:13px 14px; }
    .prediction-title { color:#1c2d37; font-family:'Outfit',sans-serif; font-size:15px; font-weight:700; }
    .prediction-copy { color:#586876; font-size:13px; line-height:1.45; margin-top:3px; }
    .prediction-badge { flex:0 0 auto; background:#eef3f5; border-radius:999px; color:#536372; font-size:11.5px; font-weight:700; padding:6px 9px; white-space:nowrap; }
    .prediction-note { color:var(--muted); font-size:11.5px; line-height:1.4; margin:0 2px; }
    .st-key-area-card .map-caption { display:flex; justify-content:space-between; padding:0 1px; color:#536372; font-size:13px; font-weight:700; }
    .st-key-area-map { border:1px solid #dbe5e8; border-radius:9px; overflow:hidden; margin:0; padding:0 !important; }
    .st-key-area-card .legend { margin:0 2px; }
    /* BaseWeb select: keep the control neutral in every interaction state. */
    [data-testid="stSelectbox"] div[data-baseweb="select"] > div,
    [data-testid="stSelectbox"] div[data-baseweb="select"] > div:hover,
    [data-testid="stSelectbox"] div[data-baseweb="select"] > div:focus,
    [data-testid="stSelectbox"] div[data-baseweb="select"] > div:focus-within {
        background-color:#ffffff !important;
        border-color:#d5dfe4 !important;
        border-radius:7px !important;
        color:var(--ink) !important;
        box-shadow:none !important;
    }
    [data-testid="stSelectbox"] div[data-baseweb="select"] span,
    [data-testid="stSelectbox"] div[data-baseweb="select"] input,
    [data-testid="stSelectbox"] div[data-baseweb="select"] svg {
        color:var(--ink) !important;
        fill:currentColor !important;
    }
    /* The options menu is portalled outside the panel, so style it globally. */
    div[data-baseweb="popover"] div[role="listbox"],
    div[data-baseweb="menu"] {
        background:#ffffff !important;
        border:1px solid #d5dfe4 !important;
        color:var(--ink) !important;
    }
    div[data-baseweb="popover"] [role="option"],
    div[data-baseweb="menu"] [role="option"] {
        background:#ffffff !important;
        color:var(--ink) !important;
    }
    div[data-baseweb="popover"] [role="option"]:hover,
    div[data-baseweb="popover"] [role="option"][aria-selected="true"],
    div[data-baseweb="menu"] [role="option"]:hover,
    div[data-baseweb="menu"] [role="option"][aria-selected="true"] {
        background:#eaf3f8 !important;
        color:var(--ink) !important;
    }
    .st-key-settings-panel .stSlider [data-testid="stTickBar"] { display:none; }
    .alert-card { border:1px solid #e0e8eb; border-left:4px solid #d64a4a; border-radius:9px; padding:13px 14px; background:#fff; min-height:142px; }
    .alert-card.green { border-left-color:#22905a; } .alert-role { color:#1c2d37; font-weight:700; font-size:14px; } .alert-time { color:#83909a; font-size:11.5px; margin:4px 0 9px; } .alert-msg { color:#586876; font-size:13px; line-height:1.45; }
    .legend { display:flex; gap:11px; flex-wrap:wrap; color:#657580; font-size:11.5px; margin:8px 2px 0; } .legend i { width:8px; height:8px; border-radius:100%; display:inline-block; margin-right:4px; }
    .footnote { color:#788590; font-size:11.5px; margin-top:20px; text-align:center; }
    @media(max-width:850px) { .block-container { padding:0 1rem 1.5rem !important; } .fig-header { margin:0 0 18px calc(50% - 50vw); padding:12px 1rem; } .brand-name {font-size:17px} .page-title h1{font-size:24px} }
    </style>
    <div class="fig-header"><div class="head-row"><div class="brand"><div><div class="brand-name">FIG — Flood Industrial Guard</div><div class="brand-sub">Early warning intelligence for mining operations & surrounding communities</div></div></div></div></div>
    """,
    unsafe_allow_html=True,
)

left, right = st.columns([1, 2.85], gap="large")
with left:
    with st.container(key="settings-panel", gap="small"):
        st.markdown("### ⚙️ Pengaturan")
        st.markdown('<div class="section-label">Area of Interest</div>', unsafe_allow_html=True)
        site_options = (nodes["site_name"] + " · " + nodes["node_id"]).tolist()
        selected = st.selectbox("Lokasi operasi", site_options, label_visibility="collapsed")
        selected_id = selected.rsplit(" · ", 1)[-1]
        node = nodes.loc[nodes["node_id"] == selected_id].iloc[0]
        st.markdown(f'<div class="site-info"><b>{node["region"]}, Indonesia</b><span>Node {node["node_id"]} · Data terakhir {node["last_updated"]}</span></div>', unsafe_allow_html=True)
        st.markdown('<div class="section-label">Layer Peta</div>', unsafe_allow_html=True)
        show_nodes = st.toggle("Titik sensor & infrastruktur", value=True)
        show_risk = st.toggle("Sebaran status risiko", value=True)
        st.markdown('<div class="section-label">Ambang Monitoring</div>', unsafe_allow_html=True)
        threshold = st.slider("Curah hujan peringatan (mm/jam)", 30, 100, int(node["ambang_bahaya_mm_jam"]), 5)
        st.markdown('<div class="control-note">Peringatan diprioritaskan ketika curah hujan melewati ambang dan waktu golden hour menyempit.</div>', unsafe_allow_html=True)

with right:
    risk_colors = {"Tinggi": "#c84242", "Sedang": "#d58a2d", "Rendah": "#258956"}
    risk_color = risk_colors.get(node["status_risiko"], "#637381")
    with st.container(key="area-card", gap="small"):
        with st.container(key="area-header", gap="small"):
            st.markdown('<div class="card-bar">📍 Area Monitoring & Situational Awareness</div>', unsafe_allow_html=True)
        with st.container(key="area-risk", gap="small"):
            st.markdown(f'<div class="risk-strip" style="background:{risk_color}"><div class="place">{node["site_name"]} <span style="font-weight:400;opacity:.8">· {node["region"]}</span></div><div class="update">STATUS RISIKO: <b>{node["status_risiko"].upper()}</b></div></div>', unsafe_allow_html=True)
        with st.container(key="area-metrics", gap="small"):
            c1, c2, c3 = st.columns(3)
            c1.markdown(f'<div class="metric danger"><div class="label">GOLDEN HOUR TERSISA</div><div class="value">{node["golden_hour_menit"]} menit</div><div class="caption">Waktu respons efektif sebelum dampak meluas</div></div>', unsafe_allow_html=True)
            c2.markdown(f'<div class="metric rain"><div class="label">CURAH HUJAN SAAT INI</div><div class="value">{node["curah_hujan_mm_jam"]} mm/jam</div><div class="caption">Ambang peringatan: {threshold} mm/jam</div></div>', unsafe_allow_html=True)
            c3.markdown(f'<div class="metric asset"><div class="label">ASET TERANCAM</div><div class="value">Rp {node["estimasi_aset_terancam_rp_m"]} Miliar</div><div class="caption">Estimasi nilai aset pada zona terdampak</div></div>', unsafe_allow_html=True)
        with st.container(key="area-prediction", gap="small"):
            prediction_color = risk_colors.get(node["prediksi_status"], "#637381")
            prediction_phrase = "tetap berada pada" if node["prediksi_status"] == node["status_risiko"] else "naik ke"
            st.markdown(f'''<div class="prediction-card" style="--prediction-color:{prediction_color}"><div><div class="prediction-title">🔮 Prediksi 3 Jam Ke Depan</div><div class="prediction-copy">Risiko diperkirakan {prediction_phrase} <b>{node["prediksi_status"]}</b> pukul <b>{node["prediksi_waktu"]}</b> — Confidence model: <b>{node["prediksi_confidence"]}%</b></div></div><div class="prediction-badge">{node["prediksi_confidence"]}% confidence</div></div><div class="prediction-note">Prediksi berbasis pemodelan hidrologi hiper-lokal — ditampilkan untuk transparansi tingkat kepastian model.</div>''', unsafe_allow_html=True)
        with st.container(key="area-caption", gap="small"):
            st.markdown('<div class="map-caption"><span>Peta sebaran node & titik krusial</span><span style="font-weight:500;color:#87939d">Klik titik untuk detail</span></div>', unsafe_allow_html=True)
        map_data = nodes if show_nodes else nodes[nodes["node_id"] == selected_id]
        fig_map = px.scatter_map(
            map_data, lat="lat", lon="lon", color="status_risiko" if show_risk else None,
            color_discrete_map={"Tinggi":"#d64949", "Sedang":"#e3a33b", "Rendah":"#2a9b65"},
            hover_name="site_name", hover_data={"node_id":True, "golden_hour_menit":True, "curah_hujan_mm_jam":True, "lat":False, "lon":False},
            zoom=4.6, center={"lat":-0.75, "lon":124.7}, height=390,
        )
        fig_map.update_traces(marker={"size": 17, "opacity": 0.92})
        fig_map.update_layout(map_style="carto-positron", margin={"r":0,"t":0,"l":0,"b":0}, showlegend=False)
        with st.container(key="area-map-space", gap="small"):
            with st.container(key="area-map", gap="small"):
                st.plotly_chart(fig_map, use_container_width=True, config={"displayModeBar":False})
        st.markdown('<div class="legend"><span><i style="background:#d64949"></i>Risiko tinggi</span><span><i style="background:#e3a33b"></i>Risiko sedang</span><span><i style="background:#2a9b65"></i>Risiko rendah</span></div>', unsafe_allow_html=True)

st.markdown("<div style='height:18px'></div>", unsafe_allow_html=True)
st.markdown("<div style='font-family:Outfit,sans-serif;font-size:19px;font-weight:700;color:#25333d;margin-bottom:10px'>Distribusi Peringatan & Aksi Mitigasi</div>", unsafe_allow_html=True)
log_node = penerima[penerima["node_id"] == selected_id]
notify_1, notify_2, insight = st.columns([1, 1, 1.1], gap="large")
for container, recipient, css_class, icon, label in [(notify_1, "Manager Tambang", "", "⛑️", "Tim Operasional Tambang"), (notify_2, "Pemangku Desa", "green", "🏘️", "Komunitas & Pemangku Desa")]:
    row = log_node.loc[log_node["penerima"] == recipient]
    if not row.empty:
        alert = row.iloc[0]
        message, when = alert["aksi_mitigasi"], alert["waktu_diterima"]
    else:
        message, when = "Belum ada instruksi mitigasi aktif untuk lokasi ini.", "Menunggu pembaruan sensor"
    container.markdown(f'<div class="alert-card {css_class}"><div class="alert-role">{icon} {label}</div><div class="alert-time">Diterima: {when}</div><div class="alert-msg">{message}</div></div>', unsafe_allow_html=True)

with insight:
    gap_to_threshold = float(node["curah_hujan_mm_jam"]) - threshold
    signal = "melewati" if gap_to_threshold >= 0 else "berada di bawah"
    st.markdown(f'<div class="alert-card green"><div class="alert-role">📊 Insight Risiko</div><div class="alert-time">Ringkasan pembacaan saat ini</div><div class="alert-msg">Intensitas hujan <b>{signal}</b> ambang monitoring sebesar <b>{abs(gap_to_threshold):.0f} mm/jam</b>. Prioritaskan pengamanan akses, alat berat, dan jalur evakuasi selama golden hour.</div></div>', unsafe_allow_html=True)

st.markdown('<div class="footnote">Data pada dashboard ini merupakan simulasi MVP untuk validasi konsep Flood Industrial Guard — GEMASTIK 2026.</div>', unsafe_allow_html=True)
