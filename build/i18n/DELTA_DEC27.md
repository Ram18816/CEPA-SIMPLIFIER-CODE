# Services wording with country names, 27 December 2026

Users found "there", "home country" and "your country" confusing on the Services & people screen. The English now
names India and Oman in every sentence. 21 screen entries (14 new keys with _oman / _india versions, 7 rewritten
sh_ entries) and 12 services texts changed. They are in build/i18n/_delta_dec27.json:
- "ui": set <lang>.json["ui"][key] = translation (overwrite existing sh_ values).
- "svc": set <lang>.json["svc"][English text] = translation. "replaces" gives the old English for each new text, and
  <lang>.json["_old_svc_hint"][new English] holds the old reviewed translation: reuse its terms, but add the country
  names exactly as the new English does. When done, delete the "_old_svc_hint" key from <lang>.json.
Do not change any other entry.

Rules:
1. Follow build/i18n/TRANSLATOR_BRIEF.md and the glossary build/i18n/review/<lang>_glossary.json.
2. The whole point: name the countries. Never translate as "there", "that country", "home country" or "your
   country". Write India and Oman with the correct grammar of your language (case endings, postpositions), e.g.
   "in Oman", "from India", "to India". Keys ending _oman are about Indian businesses/staff going to Oman; keys ending
   _india are about Omani businesses/staff going to India. Keep the direction exactly as the English says
   (sq_visit_oman = clients from Oman come to India).
3. Keep the earlier reviewed terms: "Not promised" (sv_no_*), "Who can travel to Oman/India" must match the existing
   who_travel_oman / who_travel_india text exactly inside sv_see_below_*.
4. Table headers (sq_*) must stay short.
Then run python3 build/i18n/check_translations.py <lang> and fix everything it reports.
Write build/i18n/review/<lang>_delta27_L1.md (count, unsure terms). Reply with only the count and unsure terms.
