# Translation brief: India–Oman CEPA Simplifier

Audience: exporters, importers, customs brokers, chartered accountants and business owners in India and Oman.
Register: the wording these people use every day in business and customs work. Not literary, not word-for-word.
Where a business community normally uses an English loanword written in the local script (for example
"కస్టమ్స్ డ్యూటీ", "ड्यूटी", "சர்டிபிகேட்"), prefer it over a rare formal coinage. Arabic: Modern Standard Arabic
as used by Oman Customs and GCC trade documents (e.g. الرسوم الجمركية، شهادة المنشأ، قواعد المنشأ، التعريفة الجمركية).

Hard rules (an automatic check enforces them):
1. Keep every placeholder exactly as written: {n} {code} {date} {v} {annex} {page} {p} {m}.
2. Keep these in Latin letters, unchanged: CEPA, HS, MFN, FOB, CPC, GCC, PSR, QR, WO, CC, CTH, CTSH, VA, TRQ, CBIC,
   US$, trade.gov.in, Art. numbers (Art. 3.4), Annex numbers (2A, 2B, 3B, 8A, 8B, 8C), HS codes, URLs.
3. Use Western digits 0-9 (not Arabic-Indic or Devanagari digits). Keep %, dates and numbers exactly.
4. Keep the symbols ➜ – × ÷ − “ ” and the meaning of every number, limit and condition. Never drop a condition.
5. "None" in a services schedule = no limitation; "Unbound" = no commitment. Translate the meaning consistently.
6. Country names: India, Oman in the target language's normal form.
7. Short UI labels (buttons, tabs) stay short.

File format: same JSON structure as _source_for_translators.json.
- "ui", "chapters": same keys, translated values.
- "roo_kb", "svc": the English text is the KEY; keep the key unchanged and put the translation as the value.
- "products": key = English product/sector; value = 2 to 4 comma-separated words or short phrases people would
  TYPE in a search box in that language for that item (native word, common loanword spelling, common variant).
  These are used for search, so include the everyday spoken term.
