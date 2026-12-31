# Hindi (hi): 27 December 2026 country-name wording, Level 2 independent review

Scope: the 33 entries in build/i18n/_delta_dec27.json (ui 21, svc 12) as they stand in build/i18n/hi.json.
Each entry was back-translated into English and compared with the source.

Checks:
- India / Oman named in every entry (भारत / ओमान, भारतीय / ओमानी). No "वहाँ", "उस देश", "अपने देश" (home/your country) is left.
- Direction is right in every entry: _oman = Indian businesses/staff going to Oman, _india = Omani businesses/staff going to India.
  sq_visit_oman = "ओमान के ग्राहक सेवा लेने भारत आते हैं" (clients from Oman come to India).
- Country-name grammar is correct (ओमान में, भारत से, भारत के बाहर, ओमान से लिया गया, ओमान का अपना कानून).
- Glossary terms: Unbound / Not promised = कोई प्रतिबद्धता नहीं; कारोबार स्थापित करना; स्वतंत्र प्रोफेशनल; कॉन्ट्रैक्चुअल सर्विस सप्लायर; कैटेगरी.
- sv_see_below_oman / _india quote who_travel_oman / _india exactly ("कौन ओमान जा सकता है" / "कौन भारत जा सकता है").
- sq_* headers are short.
- No "_old_svc_hint" key. `python3 build/i18n/check_translations.py hi` -> 0 problems.

Entries checked: 33. Entries changed: 1.

| Key | Before | After | Reason |
|---|---|---|---|
| ui.sh_4 | लिस्ट किए गए सेक्टरों में ओमान में भारतीय कारोबारों और भारत में ओमानी कारोबारों के साथ लोकल कारोबारों से बुरा व्यवहार नहीं होगा, सिवाय उन मामलों के जिनमें कोई शर्त लिखी है। | लिस्ट किए गए सेक्टरों में ओमान में भारतीय कारोबारों और भारत में ओमानी कारोबारों के साथ लोकल कारोबारों की तुलना में बुरा व्यवहार नहीं किया जाएगा, सिवाय उन मामलों के जिनमें कोई शर्त लिखी है। | "लोकल कारोबारों से बुरा व्यवहार" can be read as "bad treatment *by* local businesses". "की तुलना में" makes clear it means "no worse than local businesses" (national treatment). |
