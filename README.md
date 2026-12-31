# India–Oman CEPA Simplifier
Prepared by **Team HurmuZ** for the ICAI Muscat Chapter CEPA AI Hackathon (December 2026).

**Live tool:** https://ram18816.github.io/CEPA-SIMPLIFIER/ (no install; works on a phone)

Duty rates (Old Rate Pre-CEPA, New Rate Post-CEPA, year by year), rules of origin in plain words, certificate-of-origin
rules, services and staff mobility, for goods and services in both directions, in seven languages.

## What is in this repository
| Folder or file | What it is |
|---|---|
| `index.html` | The website (GitHub Pages serves this file). `CEPA_Tariff_Assistant.html` and `docs/index.html` are identical copies |
| `index_readable.html` | The same page without the packed data, for reading the code |
| `build/` | `engine.js` (search and answers), `template.html` (screens), `make_static.py` (build), `descriptions.py`, `i18n/` (7 languages and review records) |
| `data/` | Database (`cepa.db`), services data, HS 2022 descriptions, master Excel |
| `pipeline/` | Python scripts that read the official PDFs, and `corrections_dec27.json` (manual corrections with PDF pages) |
| `tests/` | 15 Python tests and 2 JavaScript checks (run automatically by GitHub on every upload) |
| `app.py`, `engine.py` | Optional server version (with Claude for written answers) |
| `presentation/` | The presentation |
| `CODE_WALKTHROUGH.md`, `TESTING.md`, `DATA_QUALITY.md`, `DEPLOY.md` | How the code works, how it was tested, how the data was checked, how to publish |


## One click, no install
- **Easiest:** double-click **`CEPA_Tariff_Assistant.html`**. It opens in any current browser (Chrome, Edge, Safari, Firefox) and works offline. You can also email this single file to anyone.
- **As a public website:** live at https://ram18816.github.io/CEPA-SIMPLIFIER/. To publish a new version, upload the new `index.html` to the repository, as [DEPLOY.md](DEPLOY.md) explains step by step (Pages stays on **main ▸ / (root)**; no software needed).

The one-click version has the full search, the AI assistant (offline mode), the top-100 cross-check, services and rules of origin.
The Flask version below adds the optional Claude answers and the Excel download.

A web app for searching CEPA tariff treatment by **HS code or product name**, with an AI assistant that
answers plain-English questions. It covers both directions:

- **India ➜ Oman (exports):** Oman Customs Tariff 2026, with the India (IND) category for every 12-digit line
- **Oman ➜ India (imports):** CEPA Annex 2A, India's schedule of 12,556 lines

For each line it shows the CEPA category, the normal duty, the CEPA duty for any date, the product-specific
rule of origin, any anti-dumping duty, and a cross-check against Annex 2B.

## Run it from GitHub (nothing to install)
1. Open this repository on GitHub.
2. Click **Code ▸ Codespaces ▸ Create codespace on main**.
3. Wait about 1 minute. The app starts on its own, and GitHub opens it in a new browser tab
   (or use the **Ports** tab, port 5000, and click the globe icon).

## Run it from GitHub on your own PC
```
git clone https://github.com/Ram18816/CEPA-SIMPLIFIER.git
cd CEPA-SIMPLIFIER
pip install -r requirements.txt
python app.py
```

## Start it (Windows)
1. Install Python 3.10+ from https://www.python.org/downloads/ and tick **"Add Python to PATH"**.
2. Unzip this folder and double-click **`run_windows.bat`**.
   The first run sets everything up (1–2 min); after that it starts in seconds.
   Your browser opens at http://localhost:5000.

Mac/Linux: `./run_mac_linux.sh`

## Reading the code
Start with [CODE_WALKTHROUGH.md](CODE_WALKTHROUGH.md). Read `index_readable.html` (index.html without its data block) or `build/engine.js` (the commented engine).

## Tabs
| Tab | What it does |
|---|---|
| Goods tariff | Type 3+ digits or letters to get a drop-down list of goods; pick one. The table shows S. No., HS code, description of goods, **Old Rate (Pre-CEPA)**, **New Rate (Post-CEPA)** on any date, CEPA category and rule of origin. Empty search = browse by chapter. Click a line for the rate in every year to 2035 |
| Ask | Plain questions, typed in any of the seven languages |
| Rules of origin | Three checks to get the New Rate, the rule for any product in plain words, a value-addition calculator, certificate-of-origin facts, all 175 product rules |
| Services & people | For each sector: can you set up a company, serve clients from home, have clients come to you, send staff; who can travel and for how long |
| Top 100 exports | India's top 100 exports with old and new rates, checked against both Oman sources |
| About | Rates, labels, sources, limits |

Descriptions: each line shows the standard HS 2022 six-digit description (`data/hs2022_descriptions.csv`, WCO
nomenclature as published by UN Comtrade) with the national tariff-line wording under it when that wording reads
cleanly (`build/descriptions.py`). The official text exactly as printed is shown in the line's detail window.

## Languages
The **Language** drop-down in the top-right corner switches the whole tool between English, Arabic (right-to-left), Telugu, Tamil,
Malayalam, Kannada and Hindi. Screen words, answers, product groups, all services and visa text and the rules of origin
are translated; official tariff descriptions stay in English as published. Questions typed in these languages for
common products and sectors are understood. Language files: `build/i18n/<code>.json`. Every file passed an automatic
check and three independent reviews (draft, back-translation accuracy, business wording); the logs are in
`build/i18n/review/`. A native-speaking customs professional should sign off each language before official use.

## AI modes
- **Offline (default):** no internet or API key needed. It detects the direction, the year, any HS code,
  the product and any rules-of-origin topic, then answers from the tariff data.
- **Claude (optional):** set an Anthropic API key before starting. Claude then writes the answers, using only the retrieved tariff records:
  - Windows: `set ANTHROPIC_API_KEY=sk-ant-...` then `run_windows.bat`
  - Mac/Linux: `export ANTHROPIC_API_KEY=sk-ant-...`
  - Optional: `CEPA_LLM_MODEL` (default `claude-sonnet-5-5`). If the API call fails, it falls back to offline mode.

## Deploy for your team
- **Docker:** `docker build -t cepa . && docker run -p 5000:5000 cepa`
- **Render / Railway / Heroku:** connect this repository. The `Procfile` runs `waitress-serve app:app`; the platform sets `PORT` itself.
- **Any server:** `pip install -r requirements.txt && waitress-serve --port=5000 app:app`

## Rebuilding the one-file app
After updating `data/cepa.db`, `data/services.json`, `build/engine.js`, `build/template.html` or a language file, run `python build/make_static.py`. It rewrites `index.html` (the file GitHub Pages serves), `docs/index.html` and `CEPA_Tariff_Assistant.html` (identical copies) and `index_readable.html` (the same page without the data block, for reading the code). Then upload `index.html` as described in DEPLOY.md.

## Tests
See [TESTING.md](TESTING.md) for the three rounds of independent testing before release.

`pip install pytest && python -m pytest -q` runs 15 Python tests; `node tests/goods_dropdown_check.js` and `node tests/services_check.js` check the goods drop-down and the services data. GitHub runs all of them, and checks that the three copies of the page are identical, on every upload. They include checks that the data reproduces the
official figures (India liberalises 77.79% of 12,556 lines; Oman gives zero-duty access on 98.08%, immediately or phased).

## Data sources and limits
- The data is parsed from: Oman Customs Tariff 2026 (ROP DG Customs), CEPA Annex 2A & 2B, Chapter 3 Rules of Origin and Annex 3B PSR
  (the last two from scanned images via OCR; unclear rows were checked by eye against the scan); services from Annex 8A (India) and 8B (Oman), Annex 8C and Chapter 8.
- Services entries summarise the schedules sector by sector; always read the cited Annex page for the exact legal wording.
- India descriptions for some wrapped lines are rebuilt from the PDF layout, so check the PDF page shown for exact wording.
- Rates for categories B and C and for India's phased lines are **estimates** that assume equal cuts each 1 June from 1 June 2026.
- India lines with a tariff-rate quota show the CEPA rate "within quota"; specific duties (for example "20% or Rs. 70 per sq. metre, whichever is higher") are shown as printed in Annex 2A.
- Anti-dumping duties (e.g. ceramic tiles, HS 6907) still apply on top of the CEPA rate.
- This tool is not legal advice. Confirm with Oman Customs (an advance ruling) or CBIC before relying on a rate.
