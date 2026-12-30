from pathlib import Path

agent = Path("app/pages/AI_Agent.py")
code = agent.read_text(encoding="utf-8-sig")
code = code.replace('st.write("Open complaints:", complaints or "none")',
    'st.write("**Open complaints:**")\nfor c in complaints or ["None"]:\n    st.write("-", c)')
agent.write_text(code, encoding="utf-8")

style = Path("app/style.py")
css = style.read_text(encoding="utf-8-sig")
if "Poppins" not in css:
    css = css.replace("<style>", """<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;700&display=swap');
html, body, h1, h2, h3, p, li, label, input, textarea, button, [data-testid="stMetricValue"] {
  font-family: 'Poppins', sans-serif !important; }""", 1)
    style.write_text(css, encoding="utf-8")
print("done")
