# Telugu (te): Level 1 translation of the 24 December 2026 new and changed text

Source: build/i18n/_delta_dec24.json. Merged into build/i18n/te.json (Python, ensure_ascii=False, indent=1).

## Count

- "ui": 139 entries translated (128 new keys, 11 changed keys overwritten: tagline, goods_placeholder, duty_on, th_hs,
  th_cat, normal_duty, glide, glide_note, cat_X, about_sources_text, about_limits_text).
- "svc": 4 new entries translated (English text kept as key).
- Total: 143 entries. No other entry was changed. I checked this by comparing the file with a copy taken before the merge.
- `python3 build/i18n/check_translations.py te`: 139 problems before the merge (128 missing, plus 11 in changed keys);
  0 problems after.

## Agreed wording

- Old Rate (Pre-CEPA) = "పాత రేటు (CEPA ముందు)". New Rate (Post-CEPA) = "కొత్త రేటు (CEPA తర్వాత)". "రేటు" is the
  everyday business word. Both phrases are used the same way in every entry where they occur (normal_duty, new_rate,
  new_rate_on, glide, roo_lead, roo_s3, about_rates_text, about_limits_text).
- cat_X has only "the Old Rate" in English, with no bracket. I used the short form "పాత రేటు" so the label stays short
  and the brackets do not nest.
- Terms from the glossary (te_glossary.json): HS కోడ్, టారిఫ్ లైన్, కేటగిరీ, రూల్స్ ఆఫ్ ఒరిజిన్, సర్టిఫికేట్ ఆఫ్ ఒరిజిన్,
  పూర్తిగా ఉత్పత్తి అయినవి, వాల్యూ అడిషన్, ఒరిజినేటింగ్ / నాన్-ఒరిజినేటింగ్, CEPA పరిధిలో లేదు (excluded),
  దిగుమతిదారు, ఎగుమతిదారు, అంచనా, ఇంట్రా-కార్పొరేట్ ట్రాన్స్‌ఫరీ, కాంట్రాక్చువల్ సర్వీస్ సప్లయర్, విదేశీ యాజమాన్యం.
- Kept in Latin letters: CEPA, HS, FOB, VA, WO, CC, CTH, CTSH, MFN, DGFT, CBIC, R&D, IT, QR, "ISSUED RETROSPECTIVELY",
  trade.gov.in, e-CoO, UN Comtrade, "48/2026-Customs (N.T.)", Annex and Chapter numbers. "None" and "Unbound" are
  quoted in English in sh_2 and sh_3 because that is how the schedule prints them. "third-party invoicing" is
  translated with the English in brackets.

## Terms I was unsure of (for a native-speaking customs professional to confirm)

1. "Not promised" (sv_no, sv_tech, sh_3_t) = "హామీ లేదు". The glossary has "కమిట్‌మెంట్ లేదు" for Unbound. The new screens
   avoid the legal word, so I used plain "హామీ" (promise). Please confirm, or switch to కమిట్‌మెంట్.
2. "Melt and pour" = "మెల్ట్ అండ్ పోర్" (loanword) with "కరిగించి పోయాలి" as the explanation. Is the loanword used in the
   steel trade?
3. "Build-down / build-up method" = "బిల్డ్-డౌన్ / బిల్డ్-అప్ పద్ధతి". This matches the existing f2 entry.
4. "Wholly obtained" examples (grown, born and raised, mined or fished) = "పండించినది, పుట్టి పెరిగినది, తవ్వి తీసినది లేదా
   పట్టినది". "పట్టినది" (caught) stands for "fished" and is short. Please confirm it reads naturally.
5. "Issuing authority" = "జారీ అధికార సంస్థ". This is a new term and is not in the glossary.
6. "S. No." = "క్ర. సం." (క్రమ సంఖ్య). This is the standard abbreviation, but some users may expect "S. No." in English.
7. "Balance-of-payments crisis" = "బ్యాలెన్స్-ఆఫ్-పేమెంట్స్ సంక్షోభం" (loanword plus Telugu word).
8. Consistency outside this update: some existing entries that I was not allowed to change still say
   "సాధారణ డ్యూటీ" / "సాధారణ (MFN) డ్యూటీ" for the old duty (mod_EXC, sfx_excl). The new screens call it "పాత రేటు". A
   reviewer may want to bring these into line.
