import streamlit as st

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;700&display=swap');
html, body, h1, h2, h3, p, li, label, input, textarea, button, [data-testid="stMetricValue"] {
  font-family: 'Poppins', sans-serif !important; }
@keyframes rise { from {opacity:0; transform:translateY(24px)} to {opacity:1; transform:none} }
@keyframes flow { 0% {background-position:0% 50%} 50% {background-position:100% 50%} 100% {background-position:0% 50%} }

[data-testid="stAppViewContainer"] {
  background: linear-gradient(-45deg, #0b1020, #1e1b4b, #0b1020, #062f3a);
  background-size: 400% 400%; animation: flow 18s ease infinite; }
[data-testid="stHeader"] { background: transparent; }

h1 { background: linear-gradient(90deg, #a78bfa, #22d3ee, #f472b6, #a78bfa);
  background-size: 300% 100%; -webkit-background-clip: text; background-clip: text;
  color: transparent !important; animation: flow 6s linear infinite; }

[data-testid="stMetric"] { background: rgba(255,255,255,.06); padding: 18px;
  border: 1px solid rgba(167,139,250,.35); border-radius: 16px;
  animation: rise .7s ease both; transition: transform .25s, box-shadow .25s; }
[data-testid="stMetric"]:hover { transform: translateY(-6px);
  box-shadow: 0 12px 30px rgba(139,92,246,.35); }

[data-testid="stPlotlyChart"], [data-testid="stDataFrame"] { animation: rise .9s ease both; }

.stButton button { background: linear-gradient(90deg, #7c3aed, #0891b2);
  color: white; border: 0; border-radius: 12px; transition: transform .2s, box-shadow .2s; }
.stButton button:hover { transform: scale(1.04); color: white;
  box-shadow: 0 0 22px rgba(34,211,238,.5); }

@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }
[data-testid="stSidebarNavLink"] { border-radius:10px; transition:all .2s; }
[data-testid="stSidebarNavLink"]:hover { transform:translateX(5px); }
[data-testid="stSidebarNavLink"][aria-current="page"] {
  background:linear-gradient(90deg,#7c3aed,#0891b2); }
h1 { background:none !important; color:#ffffff !important; -webkit-text-fill-color:#ffffff; animation:none !important; }
</style>
"""

def apply():
    st.markdown(CSS, unsafe_allow_html=True)

