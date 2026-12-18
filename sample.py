import os

os.makedirs("badges", exist_ok=True)

# (filename, label, accent_color)
tech_badges = [
    ("python", "Python", "#3776AB"),
    ("cpp", "C++", "#00599C"),
    ("sql", "SQL", "#4479A1"),
    ("html5", "HTML5", "#E34F26"),
    ("css3", "CSS3", "#1572B6"),
    ("pandas", "Pandas", "#150458"),
    ("numpy", "NumPy", "#013243"),
    ("scikit-learn", "Scikit-Learn", "#F7931E"),
    ("lightgbm", "LightGBM", "#02569B"),
    ("statsmodels", "Statsmodels", "#3F51B5"),
    ("tableau", "Tableau", "#E97627"),
    ("matplotlib", "Matplotlib", "#11557C"),
    ("seaborn", "Seaborn", "#4C72B0"),
    ("plotly", "Plotly", "#3F4F75"),
    ("mysql", "MySQL", "#4479A1"),
    ("jupyter", "Jupyter", "#F37626"),
    ("streamlit", "Streamlit", "#FF4B4B"),
    ("git", "Git", "#F05032"),
    ("github", "GitHub", "#6e7681"),
]

svg_template = """<svg xmlns="http://w3.org" width="{width}" height="28" viewBox="0 0 {width} 28">
  <rect width="{width}" height="28" rx="4" fill="#161b22" stroke="#30363d" stroke-width="1"/>
  <rect x="0" y="0" width="6" height="28" rx="2" fill="{color}"/>
  <text x="{text_x}" y="18" fill="#e6edf3" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif" font-size="12" font-weight="600" text-anchor="middle">{label}</text>
</svg>"""

for filename, label, color in tech_badges:
  width = max(72, len(label) * 8 + 26)
  text_x = (width + 6) / 2
  svg_content = svg_template.format(
      width=width, color=color, text_x=text_x, label=label
  )
  with open(f"badges/{filename}.svg", "w", encoding="utf-8") as f:
    f.write(svg_content)

print("Generated 19 SVG badges inside the 'badges/' folder!")
