"""Builds docs/draft/draft.html (16:9 slides). PDF: print the HTML to PDF (landscape, 1280x720 pages).
Sections, titles and order follow the course template (Data Visualization 2026/27)."""
import html, os

REPO = "https://github.com/Abdullah-Arab/DVP-2627"
TITLE = "Where my days go"
SUB = "One student's move to Milan, read from his own Google Maps Timeline · Milan, 2026"
TODO = '<span class="todo">🚧 TO DO</span>'

def esc(s): return html.escape(s)

slides = []
def slide(section, body, kicker=""):
    slides.append((section, kicker, body))

# Cover
slide("Cover", f"""
<div class="cover">
  <div class="tag">Data Visualization 2026/27 · Project work · <b>DRAFT</b></div>
  <h1>{esc(TITLE)}</h1>
  <p class="sub">{esc(SUB)}</p>
  <div class="coverimg">{TODO} Cover image: one of my charts (the weekly map of where my time goes)</div>
  <table class="meta">
    <tr><td>Student name</td><td>Abdullah Arab</td></tr>
    <tr><td>Student ID</td><td>956028</td></tr>
    <tr><td>E-mail address</td><td>a.arab1@campus.unimib.it</td></tr>
    <tr><td>Repository</td><td><a href="{REPO}">{REPO}</a></td></tr>
    <tr><td>Licence</td><td>This work is licensed under CC BY 4.0. Details: section 9.</td></tr>
  </table>
</div>""")

slide("1 · Research questions", f"""
<h3>Primary research question</h3>
<p class="q"><b>Q1</b> How did my daily movement change after I moved to Milan: how far I travel, by which modes, and to which places?</p>
<h3>Secondary questions</h3>
<p class="q"><b>Q2</b> Where does my time go in a typical week (university, gym, home, city centre, elsewhere), and how regular is my routine?</p>
<p class="q"><b>Q3</b> Does the weather change how I move: do I walk less and use public transport more on rainy or cold days?</p>
<p class="q"><b>Q4</b> How much of the public transport within walking distance of my usual places do I actually use?</p>
<h3>Context and audience</h3>
<p>Millions of people carry a detailed diary of their movements in Google Maps without ever reading it. My audience is other students and newcomers to a city: the project gives them a reusable, privacy-safe way to read their own Timeline export, and shows what it reveals with my own move to Milan as the case study.</p>
<p class="note">{TODO} The questions may change after I explore the data (I will record each change in Exercise 8). The period before/after the move depends on how many months my export contains.</p>
""")

slide("2 · About the data", f"""
<h3>Datasets</h3>
<ul>
<li><b>Dataset 1 · My Google Maps Timeline export</b> (Timeline.json, exported from the phone; older Google Takeout format also supported). Published by: me (personal data recorded by Google Maps). Measures: <i>visits</i> (place, start/end time, place category) and <i>activity segments</i> (start/end, distance, travel mode: walking, cycling, bus, metro, tram, train, car), with raw location points. Place and years: Milan (and before the move, my previous city), 2026. {TODO} exact period and number of records.</li>
<li><b>Dataset 2 · OpenStreetMap</b>: neighbourhood boundaries, public transport stops and points of interest (universities, gyms, shops) for my city, via the Overpass API.</li>
<li><b>Dataset 3 · Open-Meteo historical weather</b>: daily precipitation, temperature and wind for my city, for the same days.</li>
<li><b>Dataset 4 (optional) · Comune di Milano</b>: the 88 NIL neighbourhoods of Milan, to aggregate visits by official neighbourhood.</li>
</ul>
<h3>Quality and limits</h3>
<p>Known limits to check: travel modes are <i>inferred</i> by Google and can be wrong (bus vs car, metro underground with no GPS); gaps when the phone is off or location is disabled; visits shorter than a few minutes may be missing; the export format changed in 2024 (on-device Timeline). {TODO} cleaning report (Exercise 4): counts of missing, inconsistent and corrected records.</p>
<h3>Cleaning and merge</h3>
<p>{TODO} Planned: parse both export formats into one table; convert times to Europe/Rome; remove duplicates last; blur home and private places; join visits to neighbourhoods (spatial join: point in polygon) and days to weather (key: date). I will report how many rows matched.</p>
""")

slide("3 · Sources and licences", f"""
<div class="src"><b>Source 1 · My Google Maps Timeline export</b><br>
Published by: me (data subject); recorded by Google Maps on my phone · Data page: personal export (not public)<br>
Licence: not applicable: my own personal data. Google's Terms of Service state that the content in my account remains mine (policies.google.com/terms).<br>
Terms of use: checked; I am the author and the data subject · Written permission: not needed (my own data). <b>Not redistributed</b>: the repository has the export steps, the code and only aggregated data (course rules, sensitive data).</div>
<div class="src"><b>Source 2 · OpenStreetMap</b> (boundaries, stops, points of interest)<br>
Published by: OpenStreetMap contributors · Data page: openstreetmap.org, via the Overpass API (overpass-api.de)<br>
Licence: Open Database License (ODbL) 1.0 · Terms of use: checked: reuse allowed with attribution «© OpenStreetMap contributors»; derived databases published under ODbL · openstreetmap.org/copyright<br>
Written permission: not needed</div>
<div class="src"><b>Source 3 · Open-Meteo historical weather API</b><br>
Published by: Open-Meteo · Data page: open-meteo.com/en/docs/historical-weather-api<br>
Licence: CC BY 4.0 · Terms of use: checked: free for non-commercial use with attribution · open-meteo.com/en/terms<br>
Written permission: not needed</div>
<div class="src"><b>Source 4 (optional) · Comune di Milano, NIL boundaries</b><br>
Published by: Comune di Milano · Data page: dati.comune.milano.it · Licence: CC BY 4.0 {TODO} confirm on the dataset page · Written permission: not needed</div>
<p><b>Other materials:</b> {TODO} fonts and icons (to list), or «None».</p>
""")

slide("4 · Methodology", f"""
<ul>
<li><b>Data collection:</b> Timeline export from the phone (manual); Overpass API queries and Open-Meteo Archive API calls with Python (requests), saved as raw JSON.</li>
<li><b>Processing and cleaning:</b> Python 3 (pandas, geopandas, shapely). {TODO} versions.</li>
<li><b>Transformations, in order:</b> parse the export into <i>visits</i> and <i>trips</i> → convert times to local time → privacy filter (detect home and frequent private places, replace with a category, snap points to a 250 m grid) → clean (gaps, mode errors, duplicates last) → spatial join to neighbourhoods and POI categories → join weather by date → aggregate by week, mode, place category, neighbourhood → suppress small counts.</li>
<li><b>Analytical techniques:</b> descriptive statistics (distance per day, share of time by place, share of trips by mode), before/after comparison of the move, comparison of rainy vs dry days, regularity of weekly routine.</li>
<li><b>Reproducibility:</b> 1-raw-data (steps + synthetic sample), 2-transformations (scripts in order), 3-chart-data (aggregated data of each chart), 4-method (notes, reports). Anyone can rerun everything on their own export.</li>
</ul>
<h3>One number, followed back</h3>
<p>{TODO} After the analysis: one number from a chart traced back file by file to the raw export.</p>
""")

slide("5 · Findings", f"""
<p class="note">{TODO} The findings come after the analysis. Planned findings, one for each question:</p>
<div class="find"><b>Finding 1</b> [Average distance per day and main travel mode, before vs after the move] <br><span class="ans">Answers: Q1 · From: trips by mode and distance, by month</span></div>
<div class="find"><b>Finding 2</b> [Share of my weekly hours by place category; how similar my weeks are] <br><span class="ans">Answers: Q2 · From: visits by place category and week</span></div>
<div class="find"><b>Finding 3</b> [Walking distance on rainy vs dry days] <br><span class="ans">Answers: Q3 · From: trips joined to daily weather</span></div>
<div class="find"><b>Finding 4</b> [Share of nearby stops I used at least once] <br><span class="ans">Answers: Q4 · From: OSM stops within 500 m of my usual places vs my transit trips</span></div>
""")

charts = [
    ("Chart 1 · [Title with the result: how my travel modes changed after the move]", "Stacked bars or small multiples by month and travel mode", "Python (Plotly)", "Q1"),
    ("Chart 2 · [Title with the result: where my week goes]", "Calendar heatmap (hour × weekday) by place category", "Python (Plotly)", "Q2"),
    ("Chart 3 · [Title with the result: map of the neighbourhoods where I spend time]", "Choropleth of hours by neighbourhood (aggregated, privacy-safe)", "Datawrapper or kepler.gl", "Q1, Q2"),
    ("Chart 4 · [Title with the result: walking on rainy vs dry days]", "Dot plot / raincloud of daily walking distance by weather", "Datawrapper", "Q3"),
]
for t, kind, tool, q in charts:
    slide("6 · Visualisations and story", f"""
<h2 class="ct">{esc(t)}</h2>
<div class="chart">{TODO} Planned chart: {esc(kind)}</div>
<p class="line">Data: my Timeline export (aggregated) · OpenStreetMap (ODbL) · Open-Meteo (CC BY 4.0). Chart made with {esc(tool)}.</p>
<p><b>Answers: {q}</b> · [The answer, in one sentence, with its number]</p>
<p>[What the reader should see, and how it connects to the question and to the previous chart]</p>
<p><b>Limits:</b> [what this chart does not show; inferred travel modes; gaps in recording]</p>
""")

slide("7 · Answer and limits", f"""
<h3>Answer, question by question</h3>
<p><b>Q1</b> {TODO} [Answer with numbers]</p>
<p><b>Q2</b> {TODO} [Answer with numbers]</p>
<p><b>Q3</b> {TODO} [Answer with numbers]</p>
<p><b>Q4</b> {TODO} [Answer with numbers]</p>
<h3>Limits</h3>
<p>One person's data: the case study describes me, not Milan or students in general. Travel modes and places are inferred by Google. Privacy blurring reduces spatial precision on purpose. {TODO} complete after the analysis.</p>
<h3>What next</h3>
<p>Anyone can run the pipeline on their own export and compare; an in-browser version (data never leaves the device) would make it usable without code (planned as Exercise 9).</p>
""")

ex = [
    ("1 · Your Learning Agreement", "mandatory", "exercises/01-learning-agreement.md", "Done"),
    ("4 · Quality assessment and cleaning of your data", "mandatory", "4-method/04-cleaning-report.md", "🚧 TO DO"),
    ("6 · Merge different datasets", "optional", "4-method/06-merge-log.md", "🚧 planned"),
    ("7 · Tests with several tools and libraries", "mandatory", "4-method/07-tests-log.md", "🚧 TO DO"),
    ("8 · How your research questions changed", "optional", "4-method/08-questions-changed.md", "🚧 planned"),
    ("9 · An alternative output", "optional", "in-browser dashboard", "🚧 planned"),
    ("10 · A communication plan", "optional", "4-method/10-communication-plan.md", "🚧 planned"),
    ("11 · Accessibility check", "mandatory", "4-method/11-accessibility-report.md", "🚧 TO DO"),
]
rows = "".join(f"<tr><td>{esc(a)}</td><td>{b}</td><td><a href='{REPO}/blob/main/{c}'>{esc(c)}</a></td><td>{esc(d)}</td></tr>" if "/" in c else f"<tr><td>{esc(a)}</td><td>{b}</td><td>{esc(c)}</td><td>{esc(d)}</td></tr>" for a, b, c, d in ex)
slide("8 · Exercises", f"""
<table class="grid"><tr><th>Exercise</th><th>Mandatory or optional</th><th>Evidence in my repository (link)</th><th>Note</th></tr>{rows}</table>
""")

slide("9 · Licence of this work", f"""
<p>This work is shared with the following licence:</p>
<p class="q">«{esc(TITLE)}» by Abdullah Arab is licensed under <b>CC BY 4.0</b>. <a href="https://creativecommons.org/licenses/by/4.0/">creativecommons.org/licenses/by/4.0</a></p>
<h3>Why it is compatible with the licence of my data</h3>
<p>Open-Meteo (CC BY 4.0) and the Comune di Milano data (CC BY 4.0) only require attribution, which every chart gives. OpenStreetMap is under ODbL 1.0: my charts are «Produced Works», which may be shared under any licence with the attribution «© OpenStreetMap contributors»; the aggregated tables derived from OSM in my repository are published under ODbL 1.0, as the share-alike clause requires. Dataset 1 is my own data and adds no conditions. The code is under MIT.</p>
""")

slide("A · Generative AI Usage", f"""
<table class="grid small">
<tr><th></th><th>Phase and date</th><th>Tool, model and purpose</th><th>Prompt and iterations</th><th>Verification, outcome and reason</th><th>Link to the full conversation</th></tr>
<tr><td>1</td><td>Find, 29 Dec 2026</td><td>Claude (Anthropic), Claude Opus, via my assistant «Rafiq»: summarise the course materials and check my project ideas against the rules; suggest alternatives</td><td>«…go through the course materials… check those 2 ideas and/or suggest some other 2» · 2 prompts</td><td>Rules checked against the course rules and FAQ on e-Learning. Idea chosen by me (Timeline). Accepted as a starting point; research questions to be revised</td><td><a href="{REPO}/blob/main/ai-conversations/2026-12-29-course-summary-and-project-ideas.md">2026-12-29-course-summary…</a></td></tr>
<tr><td>2</td><td>Present, 29 Dec 2026</td><td>Same tool: set up the repository skeleton, fill in my Exercise 1 statement from the template and lay out this draft on the template sections</td><td>«…let's setup the draft right now…» · 1 prompt</td><td>{TODO} I check every slide against the template checklist and every licence link before submitting. Outcome: [accepted / modified]</td><td><a href="{REPO}/blob/main/ai-conversations/2026-12-29-draft-and-repository-setup.md">2026-12-29-draft-and…</a></td></tr>
</table>
<p class="note">More rows will be added as I work. No raw location data is given to any AI service: only the schema, a synthetic sample and aggregated results.</p>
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
