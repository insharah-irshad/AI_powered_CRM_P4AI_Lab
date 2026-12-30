from pathlib import Path

Path(".streamlit").mkdir(exist_ok=True)
Path(".streamlit/config.toml").write_text('''[theme]
base = "dark"
primaryColor = "#8b5cf6"
backgroundColor = "#0b1020"
secondaryBackgroundColor = "#151b33"
''', encoding="utf-8")

Path("app/style.py").write_text('''import streamlit as st

CSS = """
<style>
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
</style>
"""

def apply():
    st.markdown(CSS, unsafe_allow_html=True)
''', encoding="utf-8")

for f in [Path("app/app.py"), *Path("app/pages").glob("*.py")]:
    code = f.read_text(encoding="utf-8-sig")
    if "style.apply()" not in code:
        new = code.replace("import streamlit as st", "import streamlit as st\nimport style", 1)
        new += "\n\nstyle.apply()\n"
        f.write_text(new, encoding="utf-8")
        print("styled", f)
