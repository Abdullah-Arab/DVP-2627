"""Builds docs/draft/draft.html (16:9 slides); the PDF is printed from it.
Sections, titles and order follow the course template (Data Visualization 2026/27)."""
import html, os

REPO = "https://github.com/Abdullah-Arab/DVP-2627"
TITLE = "Where the days go"
SUB = "Reading a Google Maps Timeline export: a reusable, privacy-safe pipeline · Case study: Milan, 2026"
TODO = '<span class="todo">🚧 In progress</span>'

def esc(s): return html.escape(s)

slides = []
def slide(section, body, kicker=""):
    slides.append((section, kicker, body))

slide("Cover", f"""
<div class="cover">
  <div class="tag">Data Visualization 2026/27 · Project work · <b>DRAFT</b></div>
  <h1>{esc(TITLE)}</h1>
  <p class="sub">{esc(SUB)}</p>
  <div class="coverimg">{TODO} Cover image: one of the project charts</div>
  <table class="meta">
    <tr><td>Student name</td><td>Abdullah Arab</td></tr>
    <tr><td>Student ID</td><td>956028</td></tr>
    <tr><td>E-mail address</td><td>a.arab1@campus.unimib.it</td></tr>
    <tr><td>Repository</td><td><a href="{REPO}">{REPO}</a></td></tr>
    <tr><td>Licence</td><td>CC BY 4.0 (section 9)</td></tr>
  </table>
</div>""")

slide("1 · Research questions", f"""
<h3>Primary research question</h3>
<p class="q"><b>Q1</b> How does a person's daily movement (distance, travel modes, places) change after moving to a new city?</p>
<h3>Secondary questions</h3>
<p class="q"><b>Q2</b> How is a user's week split between places (study/work, home, sport, leisure), and how regular is it?</p>
<p class="q"><b>Q3</b> Does weather change how the user moves (walking vs public transport)?</p>
<p class="q"><b>Q4</b> What share of nearby public transport stops does the user actually use?</p>
<h3>Context and audience</h3>
<p>Google Maps Timeline records where users go, but few ever read it. This project gives any user a privacy-safe way to read their own export. Audience: students and newcomers to a city.</p>
<p>Case study: one user who moved to Milan in 2026 (the author).</p>
""")

slide("2 · About the data", f"""
<h3>Datasets</h3>
<ul>
<li><b>Google Maps Timeline export</b> (user's own data; new on-device format and older Takeout format). Visits (place, time, category) and trips (time, distance, travel mode). {TODO} period and record counts of the case study.</li>
<li><b>OpenStreetMap</b>: neighbourhoods, transit stops, points of interest.</li>
<li><b>Open-Meteo</b>: daily weather (rain, temperature, wind).</li>
<li><b>Comune di Milano NIL</b> (optional): Milan's 88 official neighbourhoods.</li>
</ul>
<h3>Quality and limits</h3>
<ul>
<li>Travel modes are inferred by Google and can be wrong.</li>
<li>Gaps when location is off; short visits may be missing.</li>
<li>The export format changed in 2024.</li>
</ul>
<h3>Cleaning and merge</h3>
<p>{TODO} Cleaning report (Exercise 4). Planned: one table from both formats, local time, privacy filter, duplicates removed last; spatial join to neighbourhoods, join to weather by date.</p>
""")

slide("3 · Sources and licences", f"""
<div class="src"><b>1 · Google Maps Timeline export</b><br>
Published by: the user (recorded by Google Maps) · Not public<br>
Licence: user's own personal data; Google Terms state the content belongs to the user (policies.google.com/terms)<br>
Written permission: not needed (case study uses the author's own data) · <b>Not redistributed</b>: only aggregates in the repository</div>
<div class="src"><b>2 · OpenStreetMap</b> · OpenStreetMap contributors · via Overpass API<br>
Licence: ODbL 1.0 · Terms: openstreetmap.org/copyright (checked: reuse with attribution, share-alike for derived databases)<br>
Written permission: not needed</div>
<div class="src"><b>3 · Open-Meteo historical weather</b> · open-meteo.com/en/docs/historical-weather-api<br>
Licence: CC BY 4.0 · Terms: open-meteo.com/en/terms (checked: non-commercial use with attribution)<br>
Written permission: not needed</div>
<div class="src"><b>4 · Comune di Milano, NIL</b> (optional) · dati.comune.milano.it<br>
Licence: CC BY 4.0 {TODO} confirm on dataset page · Written permission: not needed</div>
<p><b>Other materials:</b> None.</p>
""")

slide("4 · Methodology", f"""
<ul>
<li><b>Collection:</b> Timeline export from the phone; OSM and Open-Meteo via their APIs (Python).</li>
<li><b>Tools:</b> Python (pandas, geopandas); charts in Python (Plotly) and Datawrapper / kepler.gl.</li>
<li><b>Steps:</b> parse → local time → privacy filter (home and private places blurred, 250 m grid) → clean → join neighbourhoods, places, weather → aggregate by week, mode, place → suppress small counts.</li>
<li><b>Analysis:</b> descriptive statistics; before/after the move; rainy vs dry days; week-to-week regularity.</li>
<li><b>Repository:</b> 1-raw-data (steps, synthetic sample) · 2-transformations · 3-chart-data · 4-method.</li>
</ul>
<h3>One number, followed back</h3>
<p>{TODO} After the analysis.</p>
""")

slide("5 · Findings", f"""
<p class="note">{TODO} Planned findings:</p>
<div class="find"><b>Finding 1</b> [Distance per day and main travel mode, before vs after the move] <br><span class="ans">Answers: Q1</span></div>
<div class="find"><b>Finding 2</b> [Share of weekly hours by place type; regularity] <br><span class="ans">Answers: Q2</span></div>
<div class="find"><b>Finding 3</b> [Walking on rainy vs dry days] <br><span class="ans">Answers: Q3</span></div>
<div class="find"><b>Finding 4</b> [Share of nearby stops used] <br><span class="ans">Answers: Q4</span></div>
""")

charts = [
    ("Chart 1 · [Result: travel modes before vs after the move]", "monthly bars by travel mode", "Python (Plotly)", "Q1"),
    ("Chart 2 · [Result: where the week goes]", "heatmap, hour × weekday, by place type", "Python (Plotly)", "Q2"),
    ("Chart 3 · [Result: neighbourhoods where time is spent]", "choropleth of hours by neighbourhood", "Datawrapper or kepler.gl", "Q1, Q2"),
    ("Chart 4 · [Result: walking on rainy vs dry days]", "dot plot of daily walking distance", "Datawrapper", "Q3"),
]
for t, kind, tool, q in charts:
    slide("6 · Visualisations and story", f"""
<h2 class="ct">{esc(t)}</h2>
<div class="chart">{TODO} Planned: {esc(kind)}</div>
<p class="line">Data: Timeline export (aggregated) · OpenStreetMap (ODbL) · Open-Meteo (CC BY 4.0) · Tool: {esc(tool)}</p>
<p><b>Answers: {q}</b> · [one-sentence answer with its number]</p>
<p><b>Limits:</b> [what the chart does not show]</p>
""")

slide("7 · Answer and limits", f"""
<h3>Answers</h3>
<p><b>Q1–Q4</b> {TODO} after the analysis.</p>
<h3>Limits</h3>
<ul>
<li>The case study is one user: it does not describe a population.</li>
<li>Modes and places are inferred by Google.</li>
<li>Privacy blurring lowers spatial precision on purpose.</li>
</ul>
<h3>What next</h3>
<p>Any user can run the pipeline on their own export; an in-browser version (Exercise 9) would need no code.</p>
""")

ex = [
    ("1 · Your Learning Agreement", "mandatory", "exercises/01-learning-agreement.md", "Done"),
    ("4 · Quality assessment and cleaning", "mandatory", "4-method/04-cleaning-report.md", "🚧"),
    ("6 · Merge different datasets", "optional", "4-method/06-merge-log.md", "🚧 planned"),
    ("7 · Tests with several tools", "mandatory", "4-method/07-tests-log.md", "🚧"),
    ("8 · How the questions changed", "optional", "4-method/08-questions-changed.md", "🚧 planned"),
    ("9 · An alternative output", "optional", "in-browser dashboard", "🚧 planned"),
    ("10 · A communication plan", "optional", "4-method/10-communication-plan.md", "🚧 planned"),
    ("11 · Accessibility check", "mandatory", "4-method/11-accessibility-report.md", "🚧"),
]
rows = "".join(f"<tr><td>{esc(a)}</td><td>{b}</td><td><a href='{REPO}/blob/main/{c}'>{esc(c)}</a></td><td>{esc(d)}</td></tr>" if "/" in c else f"<tr><td>{esc(a)}</td><td>{b}</td><td>{esc(c)}</td><td>{esc(d)}</td></tr>" for a, b, c, d in ex)
slide("8 · Exercises", f"""
<table class="grid"><tr><th>Exercise</th><th>Mandatory or optional</th><th>Evidence in the repository</th><th>Status</th></tr>{rows}</table>
""")

slide("9 · Licence of this work", f"""
<p class="q">«{esc(TITLE)}» by Abdullah Arab is licensed under <b>CC BY 4.0</b> · <a href="https://creativecommons.org/licenses/by/4.0/">creativecommons.org/licenses/by/4.0</a></p>
<h3>Compatibility</h3>
<ul>
<li>Open-Meteo and Comune di Milano (CC BY 4.0): attribution only, given on every chart.</li>
<li>OpenStreetMap (ODbL 1.0): charts are Produced Works, any licence with attribution; OSM-derived tables in the repository stay ODbL.</li>
<li>Timeline export: the user's own data, no conditions. Code: MIT.</li>
</ul>
""")

slide("A · Generative AI Usage", f"""
<table class="grid small">
<tr><th></th><th>Phase and date</th><th>Tool, model and purpose</th><th>Prompt and iterations</th><th>Verification, outcome and reason</th><th>Link to the full conversation</th></tr>
<tr><td>1</td><td>Find, 29 Dec 2026</td><td>Claude Opus (Anthropic) via the «Rafiq» assistant: summarise course materials, assess project ideas, suggest alternatives</td><td>Asked to review two ideas and suggest two more · 2 prompts</td><td>Rules checked against course rules and FAQ. Idea chosen by the student. Accepted as a starting point</td><td><a href="{REPO}/blob/main/ai-conversations/2026-12-29-course-summary-and-project-ideas.md">conversation 1</a></td></tr>
<tr><td>2</td><td>Present, 29 Dec 2026</td><td>Same tool: repository skeleton, Exercise 1 from the template, draft layout and wording</td><td>Asked to set up the draft; then asked for shorter, generic wording · 2 prompts</td><td>Every slide checked against the template checklist and licence links. Modified: text shortened and made generic</td><td><a href="{REPO}/blob/main/ai-conversations/2026-12-29-draft-and-repository-setup.md">conversation 2</a></td></tr>
</table>
<p class="note">No raw location data is given to AI tools: only the schema, a synthetic sample and aggregates.</p>
""")

CSS = """
@page { size: 1280px 720px; margin: 0 }
* { box-sizing: border-box }
body { margin: 0; font-family: Inter, 'Helvetica Neue', Arial, sans-serif; color: #1d2433; }
.s { width: 1280px; height: 720px; padding: 46px 64px 40px; position: relative; page-break-after: always; overflow: hidden; background: #fff }
.s header { position: absolute; top: 18px; left: 64px; right: 64px; display: flex; justify-content: space-between; font-size: 13px; color: #6b7385; border-bottom: 1px solid #e3e6ec; padding-bottom: 6px }
.s footer { position: absolute; bottom: 16px; right: 64px; font-size: 13px; color: #6b7385 }
h1 { font-size: 54px; margin: 18px 0 6px; letter-spacing: -1px }
h2 { font-size: 34px; margin: 14px 0 12px; color: #13366b }
h2.ct { font-size: 26px }
h3 { font-size: 19px; margin: 14px 0 4px; color: #13366b }
p, li, td { font-size: 16px; line-height: 1.4 }
ul { margin: 6px 0; padding-left: 22px } li { margin: 4px 0 }
.sub { font-size: 22px; color: #4a5468; margin: 0 }
.tag { font-size: 15px; color: #6b7385; margin-top: 20px }
.coverimg { margin: 22px 0; height: 150px; border: 2px dashed #c9cfda; border-radius: 10px; display: flex; align-items: center; justify-content: center; color: #6b7385 }
.meta td:first-child { color: #6b7385; padding-right: 22px }
.q { font-size: 18px; margin: 6px 0 }
.todo { background: #fff2cc; color: #8a5a00; border: 1px solid #f0d27a; padding: 1px 7px; border-radius: 6px; font-size: 13px; font-weight: 600; white-space: nowrap }
.note { color: #4a5468; font-size: 15px }
.src { border-left: 4px solid #13366b; padding: 4px 12px; margin: 8px 0; font-size: 14.5px; line-height: 1.38 }
.find { border: 1px solid #e3e6ec; border-radius: 10px; padding: 10px 14px; margin: 10px 0; font-size: 16px }
.ans { color: #6b7385; font-size: 14px }
.chart { height: 300px; border: 2px dashed #c9cfda; border-radius: 10px; display: flex; align-items: center; justify-content: center; color: #6b7385; margin: 6px 0 8px }
.line { font-size: 13px; color: #6b7385 }
table.grid { border-collapse: collapse; width: 100%; margin-top: 8px }
table.grid th, table.grid td { border: 1px solid #e3e6ec; padding: 6px 8px; text-align: left; vertical-align: top; font-size: 14px }
table.grid th { background: #f3f5f9 }
table.small td, table.small th { font-size: 12.5px }
a { color: #13366b }
"""

out = ["<!doctype html><html lang='en'><head><meta charset='utf-8'><title>", esc(TITLE), " · DRAFT</title><style>", CSS, "</style></head><body>"]
for i, (sec, k, body) in enumerate(slides, 1):
    title = "" if sec == "Cover" else f"<h2>{esc(sec.split(' · ',1)[1] if ' · ' in sec else sec)}</h2>"
    if sec.startswith("6 ·"): title = ""
    out.append(f"<section class='s'><header><span>Data Visualization 2026/27 · Project work · DRAFT</span><span>{esc(sec)}</span></header>{title}{body}<footer>{i}</footer></section>")
out.append("</body></html>")
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "draft.html")
open(p, "w").write("".join(out))
print(p, len(slides), "slides")
