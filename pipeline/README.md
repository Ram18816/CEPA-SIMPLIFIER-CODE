# Data pipeline: how the official PDFs became the dataset

These scripts were run once, in this order, to turn the official CEPA PDFs into `data/cepa.db`,
`data/services.json` and `data/CEPA_Master.xlsx`. The website does not run them; it only uses their output.

| Step | Script | What it does |
|---|---|---|
| 1 | `parse_oman_customs.py` | Reads the Oman Customs Tariff 2026 (315 pages, Arabic + English) word by word with positions; attaches the IND (India) category, the general duty and the English description to each 12-digit code. |
| 2 | `parse_schedules.py` | Extracts the text of CEPA Annex 2B (Oman) and Annex 2A (India). |
| 3 | `build_sched.py` | Splits each schedule line into S.No, HS code, description, MFN rate and modality; repairs wrapped lines. |
| 4 | OCR (Tesseract, command in the comment below) | Scanned Chapter 3, Annex 3B, Chapter 8 and Annex 8C were converted to text. |
| 5 | `parse_psr.py` | Turns the OCR text of Annex 3B into 175 product-specific rules; unclear rows were corrected by checking the scan by eye. |
| 6 | `build_master.py`, `finalize.py` | Joins Oman Customs to Annex 2B on HS code, cross-checks categories, flags anti-dumping lines, assigns the rule of origin, computes duty estimates, matches India's top-100 exports. |
| 7 | `services_data.py` | The services and mobility commitments from Annex 8A, 8B and 8C, written as structured data sector by sector. |
| 8 | `make_excel.py`, `build_app_db.py` | Writes the master Excel and the app database. Then `build/make_static.py` builds `docs/index.html`. |

OCR command used for scanned PDFs:
`pdftoppm -r 250 -gray -png file.pdf page && tesseract page-01.png page-01 --psm 6`

Libraries: pdfplumber, pandas, openpyxl, Tesseract OCR.

To re-run, make a folder `source_files/` in the repository and put the official files in it with these names:
`oman_customs.pdf`, `Annex_2A_India_Goods_Schedule.pdf`, `Annex_2B_Oman_Goods_Schedule.pdf`,
`Indias_Top_100_exports_to_Oman.xls`. The scripts find it by themselves (no paths to edit). Run them from one
working folder: they pass their results to each other as `.pkl` files in that folder.

Corrections made by hand after checking the PDF page, with the page number for each, are listed in
`corrections_dec27.json` (27 Dec 2026) and in `DATA_QUALITY.md`.

Checks built into the result: the dataset reproduces the Government of India's headline figures exactly
(98.08% of Oman's tariff lines duty-free; 77.79% of India's 12,556 lines liberalised).
