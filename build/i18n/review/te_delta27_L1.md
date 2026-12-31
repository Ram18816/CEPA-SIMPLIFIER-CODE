# Telugu (te): Level 1 translation of the 27 December 2026 country-name update

Source: build/i18n/_delta_dec27.json. Merged into build/i18n/te.json (Python, ensure_ascii=False, indent=1).

## Count

- "ui": 21 entries (14 new keys: sq_setup/remote/visit/staff, svc_lead, sv_see_below, sv_no, each _oman and _india;
  7 rewritten keys overwritten: sh_1 to sh_7).
- "svc": 12 entries (new English text as key).
- Total: 33 entries. "_old_svc_hint" deleted. No other entry changed (checked against a copy taken before the merge).
- `python3 build/i18n/check_translations.py te`: 26 problems before, 0 after.

## Wording

- Country forms: ఒమన్‌లో / భారత్‌లో (in), ఒమన్‌కు / భారత్‌కు (to), ఒమన్ నుండి / భారత్ నుండి (from), భారత్ వెలుపల
  (outside India). Adjectives: భారతీయ (Indian), ఒమన్ (Omani, as in existing entries such as "ఒమన్ పౌరులు").
- No "there", "that country", "home country" or "your country" wording. "the country you are going to" (sh_1-sh_3) =
  "మీరు వెళ్తున్న దేశం", followed by "(ఒమన్ లేదా భారత్)" as in the English.
- sv_no_* = "హామీ లేదు: ఒమన్ / భారత్ సొంత చట్టమే నిర్ణయిస్తుంది" (same "హామీ లేదు" as sv_no and sh_3_t).
- sv_see_below_* quote who_travel_oman / who_travel_india exactly: "ఒమన్‌కు ఎవరు వెళ్లవచ్చు", "భారత్‌కు ఎవరు వెళ్లవచ్చు".
- Old reviewed terms reused: సర్వీస్ కాంట్రాక్ట్, ప్రొఫెషనల్స్, ఇంట్రా-company "బదిలీ చేయబడిన", బ్రాంచ్, సబ్సిడియరీ,
  అనుబంధ సంస్థ, రిప్రజెంటేటివ్ ఆఫీసు, ప్రొఫెషనల్ ఇండెమ్నిటీ ఇన్సూరెన్స్, నిర్దేశిత పర్యాటక ప్రాంతాలు, 50 సంవత్సరాల
  పునరుద్ధరించదగిన లీజులు, ఎలాంటి కమిట్‌మెంట్ లేదు (Unbound), ఒమన్ కార్మిక చట్టాలు.

## Terms I was unsure of

1. "contract workers" (India's list has no category for Omani contract workers ...) = "కాంట్రాక్ట్ వర్కర్లు". The English
   dropped the legal term; the glossary term "కాంట్రాక్చువల్ సర్వీస్ సప్లయర్" was not used. Confirm.
2. "business people" = "వ్యాపారవేత్తలు". Not in the glossary (glossary has బిజినెస్ విజిటర్ for the category).
3. "property" = "ఆస్తి" (the old text had "రియల్ ఎస్టేట్" for "real estate"). Confirm the plain word is preferred.
4. "insurers" = "ఇన్సూరెన్స్ కంపెనీల" (loanword phrase, not a formal coinage).
5. sq_staff_* shortened to "ఒమన్‌లో పనికి భారత్ నుండి సిబ్బందిని పంపడం" to keep the table header short.
6. "Omani" as an adjective is written "ఒమన్" (following existing entries), not "ఒమానీ".
