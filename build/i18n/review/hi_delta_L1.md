# Hindi (hi): 24 December 2026 new text, Level 1 draft

Source: build/i18n/_delta_dec24.json. Merged into build/i18n/hi.json; no other entry changed.

- Entries translated: 143 (ui 139: 128 new keys, 11 changed keys overwritten; svc 4 new texts).
- Rate wording used everywhere: "Old Rate (Pre-CEPA)" = "पुराना रेट (CEPA से पहले)"; "New Rate (Post-CEPA)" = "नया रेट (CEPA के बाद)".
  Where the English says only "Old Rate" (cat_X, about_limits_text) the full phrase is used, so it stays identical.
- Glossary terms followed (सर्टिफिकेट ऑफ ओरिजिन, रूल्स ऑफ ओरिजिन, वैल्यू एडिशन, पूरी तरह प्राप्त, टैरिफ लाइन, HS कोड,
  कैटेगरी, निर्यातक / आयातक, नॉन-ओरिजिनेटिंग, इंट्रा-कॉर्पोरेट ट्रांसफ़री, कॉन्ट्रैक्चुअल सर्विस सप्लायर, कोई सीमा नहीं / कोई प्रतिबद्धता नहीं).
- Automatic check: `python3 build/i18n/check_translations.py hi` -> 0 problems (full file).

## Terms I was unsure of (for a native customs professional to confirm)

| Term | Used | Note |
|---|---|---|
| Rate (Old/New Rate) | रेट | Everyday trade loanword; दर is the formal option (the file already uses "MFN दर" in about_limits_text, kept). |
| foreign ownership (sv_own100, sv_ownpct) | विदेशी इक्विटी | Taken from the glossary term "foreign equity"; विदेशी स्वामित्व is the literal option. |
| import declaration | इम्पोर्ट डिक्लेरेशन (roo_s3 adds "बिल ऑफ एंट्री") | Bill of Entry is the Indian document name; it is added once for clarity. |
| Melt and pour (roo_codes_text) | left in English as the code label, explained in Hindi | Appears as a rule code in the table. |
| "Yes, no extra limits" | हाँ, कोई अतिरिक्त सीमा नहीं | Built on glossary "None" = कोई सीमा नहीं. |
| "Not promised" | कोई प्रतिबद्धता नहीं | Glossary "Unbound" term, which is less plain than "promised". |
| issuing authority | जारी करने वाली अथॉरिटी | |
| balance-of-payments crisis | भुगतान संतुलन (बैलेंस ऑफ पेमेंट्स) संकट | |
| Press Information Bureau | पत्र सूचना कार्यालय (PIB) | |
| World Customs Organization | विश्व सीमा शुल्क संगठन (WCO) | |
