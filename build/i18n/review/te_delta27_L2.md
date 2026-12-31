# Telugu (te): Level 2 independent review of the 27 December 2026 country-name update

Scope: the 21 "ui" keys and 12 "svc" texts in build/i18n/_delta_dec27.json, as they stand in build/i18n/te.json.
Each was back-translated into English and compared with the source. Checked for each: India and Oman named, direction
(_oman = Indian business/staff going to Oman; _india = Omani business/staff going to India; sq_visit_oman = clients from
Oman come to India), no "there" / "home country" / "your country" wording, country-name grammar (ఒమన్‌లో/భారత్‌లో,
ఒమన్‌కు/భారత్‌కు, ఒమన్ నుండి/భారత్ నుండి), glossary terms (review/te_glossary.json), short headers.

Result: 33 entries checked, 2 changed. Every direction was right. sv_see_below_oman / sv_see_below_india quote
who_travel_oman / who_travel_india exactly (checked character by character, including the ZWNJ). No "_old_svc_hint" key
remains. `python3 build/i18n/check_translations.py te`: 0 problems.

| key | before | after | reason |
|---|---|---|---|
| svc: "Indian business people, not based in Oman, visiting Oman for business talks ..." | ఒమన్‌లో నివాసం లేని భారతీయ వ్యాపారవేత్తలు వ్యాపార చర్చల కోసం లేదా ఒమన్‌లో వ్యాపారం ఏర్పాటుకు సన్నాహక పనుల కోసం ఒమన్‌ను సందర్శించడం (ప్రజలకు నేరుగా అమ్మకాలు కాదు). | ఒమన్‌లో నివాసం లేని, వ్యాపార చర్చల కోసం లేదా ఒమన్‌లో వ్యాపారం ఏర్పాటుకు సన్నాహక పనుల కోసం ఒమన్‌ను సందర్శించే భారతీయ వ్యాపారవేత్తలు (ప్రజలకు నేరుగా అమ్మకాలు కాదు). | Grammar: the old text was a noun followed by a gerund ("business people ... visiting [the act]"), so it read as an activity, not a group of people. The relative form (సందర్శించే ... వ్యాపారవేత్తలు) describes who the category is, like the other mobility entries do. |
| svc: "India's list has no category for Omani contract workers or independent professionals." | భారత్ జాబితాలో ఒమన్ కాంట్రాక్ట్ వర్కర్లు లేదా ఇండిపెండెంట్ ప్రొఫెషనల్స్ కోసం కేటగిరీ లేదు. | భారత్ జాబితాలో ఒమన్ కాంట్రాక్చువల్ సర్వీస్ సప్లయర్లు లేదా ఇండిపెండెంట్ ప్రొఫెషనల్స్ కోసం కేటగిరీ లేదు. | Glossary (L1 query 1): in India "కాంట్రాక్ట్ వర్కర్లు" means casual contract labour, which is misleading. The glossary term కాంట్రాక్చువల్ సర్వీస్ సప్లయర్లు is the label the app already uses for this category heading, so the user can match the two. |

## Answers to the L1 queries

1. contract workers: changed to the glossary term (see table).
2. "business people" = వ్యాపారవేత్తలు: kept. Plain word for people, not the category name; correct.
3. "property" = ఆస్తి: kept. The English now says "property", and ఆస్తి is the plain word.
4. "insurers" = ఇన్సూరెన్స్ కంపెనీల: kept. Clear and natural.
5. sq_staff_* short form: kept. Direction right, header short.
6. "Omani" written ఒమన్ as an adjective: kept, consistent with the rest of te.json.

## Entries checked, no change (back-translation agrees with the source)

ui: sh_1 to sh_7, sq_setup_oman, sq_setup_india, sq_remote_oman, sq_remote_india, sq_visit_oman (clients from Oman come
to India, right), sq_visit_india, sq_staff_oman, sq_staff_india, svc_lead_oman, svc_lead_india, sv_see_below_oman,
sv_see_below_india, sv_no_oman, sv_no_india.
svc: the other 10 texts (ICTs Indian to Oman, 50% cap; Indian contractual employees going to Oman; Omani business
visitors/investors in India; Omani ICTs to India; Mode 3 sector header; Omani accounting indemnity insurance taken out
in Oman; two representative-office entries; Oman property/50-year leases; Unbound non-life freight insurance =
ఎలాంటి కమిట్‌మెంట్ లేదు as in the glossary).
"None" / "Unbound" are kept in Latin script inside quotes in sh_2 / sh_3 on purpose: they quote the word written in the
schedule, the same way about_svc and the horizontal text do.
