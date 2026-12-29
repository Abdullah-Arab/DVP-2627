# Where my days go

Data Visualization project work (UniMiB, a.y. 2026/27, Prof. Andrea Nelson Mauro) by Abdullah Arab.

**What it is:** a reusable pipeline that turns anyone's **Google Maps Timeline export** into privacy-safe aggregates and charts, plus my own case study: how my daily movement changed after moving to Milan.

> Status: **DRAFT** (29 Dec 2026). The structure, research questions, sources and licences are set; the pipeline, the cleaning report and the charts are in progress. Parts not finished are marked 🚧.

## Privacy first
The Timeline export is personal location data. Following the course rules (sensitive data):
- the raw export is **never** committed (see `.gitignore`), and never shared with any AI service;
- home and frequent private places are detected and blurred before any analysis output;
- only aggregated data (by neighbourhood / grid cell / week, small counts suppressed) are published in `3-chart-data/`;
- a **synthetic sample** in `1-raw-data/sample/` shows the format, so anyone can run the code without real data.

## Use it on your own data (🚧 in progress)
1. Export your Timeline: **iPhone** Google Maps → your profile → Settings → Personal content → *Export Timeline data*; **Android** Settings → Location → Location services → Timeline → *Export Timeline data*. Older Google Takeout exports are supported too.
2. Put the file in `1-raw-data/private/` (git-ignored).
3. Set your city in `config.yaml` and run the steps in `2-transformations/` in order (README there).
4. Charts and the aggregated tables appear in `3-chart-data/`.

## Repository layout
| Folder | Content |
| -- | -- |
| `1-raw-data/` | how to get each source; synthetic sample; real data stays local (`private/`, git-ignored) |
| `2-transformations/` | parsing, privacy filter, cleaning, merges (scripts/notebooks, run in order) |
| `3-chart-data/` | aggregated data behind every chart |
| `4-method/` | methodology notes, cleaning report (Ex. 4), test log (Ex. 7), accessibility report (Ex. 11) |
| `exercises/` | evidence of each exercise |
| `ai-conversations/` | exports of the AI conversations declared in Appendix A |
| `docs/draft/` | the draft PDF and its editable source |

## Sources and licences
Personal Google Maps Timeline export (my own data, not redistributed) · OpenStreetMap (ODbL 1.0, © OpenStreetMap contributors) · Open-Meteo historical weather (CC BY 4.0) · optional: Comune di Milano NIL boundaries (CC BY 4.0). Details: section 3 of the PDF.

## Licence
Text and charts: **CC BY 4.0**. Aggregated tables derived from OpenStreetMap: **ODbL 1.0**. Code: **MIT**.

Repository created on 29 December 2026.
