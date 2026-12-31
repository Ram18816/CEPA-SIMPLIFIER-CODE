# Hindi (hi): 27 December 2026 country-name wording, Level 1 draft

Source: build/i18n/_delta_dec27.json. Merged into build/i18n/hi.json; no other entry changed. "_old_svc_hint" removed.

- Entries translated: 33 (ui 21: 14 new _oman / _india keys, 7 sh_ entries overwritten; svc 12 new texts).
- Every entry names India / Oman (भारत / ओमान, भारतीय / ओमानी); no "वहाँ", "उस देश", "अपने देश", "दूसरे देश" or "दोनों देश".
  Direction checked for each key (e.g. sq_visit_oman = "ओमान के ग्राहक सेवा लेने भारत आते हैं").
- sv_no_*: "कोई प्रतिबद्धता नहीं: ओमान/भारत का अपना कानून तय करता है" (reviewed "Not promised" term kept).
- sv_see_below_*: quote who_travel_oman / who_travel_india exactly ("कौन ओमान जा सकता है" / "कौन भारत जा सकता है").
- svc texts reuse the old reviewed terms (ट्रांसफ़र किए गए, ओमान स्थित इकाई, कर्मियों, सर्विस कॉन्ट्रैक्ट, जनता को सीधी बिक्री नहीं,
  प्रोफेशनल इंडेम्निटी इंश्योरेंस, रिप्रेज़ेंटेटिव ऑफिस, रियल एस्टेट, नवीकरणीय लीज़, कोई प्रतिबद्धता नहीं (गैर-जीवन ...)).
- sq_* headers kept short (verb-noun labels, 4 to 8 words).
- Automatic check: `python3 build/i18n/check_translations.py hi` -> 0 problems.

## Terms I was unsure of

| Term | Used | Note |
|---|---|---|
| Omani contract workers (svc 7) | ओमानी कॉन्ट्रैक्ट वर्कर (कॉन्ट्रैक्चुअल सर्विस सप्लायर) | New English is plainer; glossary term kept in brackets so it matches the schedule category. |
| business people | कारोबारी | Old text said "लोग"; glossary "business visitor" = बिज़नेस विज़िटर not used since English no longer uses the term. |
| property (svc 10) | रियल एस्टेट | Kept from the old reviewed text; प्रॉपर्टी is the everyday alternative. |
| "the country you are going to (Oman or India)" (sh_2, sh_3) | ओमान या भारत, जिस देश में भी आप जा रहे हैं | Avoids "वह देश" ("that country"). |
| sh_1 "the list of the country you are going to" | spelled out both cases: ओमान जा रहे हैं ... ओमान की लिस्ट / भारत जा रहे हैं ... भारत की लिस्ट | Longer than the English but names both countries. |
| insurers outside India (svc 12) | भारत के बाहर की इंश्योरेंस कंपनियों से, जैसे ओमान की कंपनियों से | बीमा कंपनियाँ is the formal option. |
