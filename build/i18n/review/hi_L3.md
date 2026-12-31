# Hindi (hi) review level 3: business wording and consistency

Entries checked: 678 (ui 189, roo_kb 9, chapters 97, svc 281, products 102).
Entries changed: 20.

## Glossary (also in review/hi_glossary.json)

| English | Hindi |
|---|---|
| duty | ड्यूटी |
| customs duty | कस्टम ड्यूटी |
| tariff | टैरिफ |
| tariff line | टैरिफ लाइन |
| HS code | HS कोड |
| category | कैटेगरी |
| phased out | चरणबद्ध रूप से खत्म |
| eliminated | खत्म (ड्यूटी खत्म) |
| excluded | बाहर रखा गया |
| rule of origin | रूल ऑफ ओरिजिन (बहुवचन: रूल्स ऑफ ओरिजिन) |
| certificate of origin | सर्टिफिकेट ऑफ ओरिजिन |
| value addition | वैल्यू एडिशन |
| market access | मार्केट एक्सेस |
| national treatment | नेशनल ट्रीटमेंट |
| None | कोई सीमा नहीं |
| Unbound | कोई प्रतिबद्धता नहीं |
| mode of supply | Mode 1-4 (अपने देश से / ग्राहक आपके पास / स्थानीय कारोबार / लोगों को भेजना) |
| foreign equity | विदेशी इक्विटी |
| business visitor | बिज़नेस विज़िटर |
| intra-corporate transferee | इंट्रा-कॉर्पोरेट ट्रांसफ़री |
| contractual service supplier | कॉन्ट्रैक्चुअल सर्विस सप्लायर |
| independent professional | स्वतंत्र प्रोफेशनल |
| horizontal commitments | हॉरिज़ॉन्टल सेक्शन (हर सेक्टर के नियम) |
| exporter | निर्यातक |
| importer | आयातक |
| estimate | अनुमानित |
| commitment | प्रतिबद्धता |
| commercial presence | कमर्शियल प्रेज़ेंस |
| originating / non-originating | ओरिजिनेटिंग / नॉन-ओरिजिनेटिंग |
| wholly obtained | पूरी तरह प्राप्त |
| product specific rule | प्रोडक्ट-विशेष नियम (PSR) |
| no preference | कोई रियायत नहीं |
| normal (MFN) duty | सामान्य (MFN) ड्यूटी |
| foreign investment | विदेशी निवेश |
| setting up (Mode 3) | कारोबार स्थापित करना |

Notes: chapter names keep the formal "उत्पाद" (as in the Indian Customs Tariff headings); UI labels use "प्रोडक्ट". "Oman Customs" (the authority) = ओमान कस्टम्स; "None"/"Unbound" are also quoted in English where the text explains schedule entries, because the schedule itself is in English.

## Changes

| Section | Key / English (shortened) | Before | After | Reason |
|---|---|---|---|---|
| ui | in_TEI | तुरंत समाप्ति | तुरंत खत्म | "eliminated" = खत्म everywhere (cat_A, st_phase) |
| ui | in_TEP | चरणबद्ध समाप्ति | चरणबद्ध रूप से खत्म | same term as st_phase / cat_B |
| ui | mod_TEI | ड्यूटी तुरंत हटाई गई | ड्यूटी तुरंत खत्म | same term as cat_A; shorter |
| ui | a_svc_note | सर्विसेज़ कमिटमेंट न्यूनतम खुलापन तय करते हैं; लाइसेंसिंग और स्थानीय कानून फिर भी लागू होते हैं। | सेवाओं की प्रतिबद्धताएँ न्यूनतम खुलापन तय करती हैं; लाइसेंसिंग और स्थानीय कानून फिर भी लागू होते हैं। | "commitment" = प्रतिबद्धता everywhere (was कमिटमेंट) |
| ui | ch8_title | सर्विसेज़ शेड्यूल कैसे पढ़ें (अध्याय 8) | सेवाओं का शेड्यूल कैसे पढ़ें (अध्याय 8) | "services" = सेवाएँ, as in tab and other labels |
| ui | review | समीक्षा करें | जाँचें | short everyday status word; समीक्षा करें too formal |
| ui | about_intro | 1 जून 2026 से लागू India–Oman CEPA के तहत ड्यूटी, रूल्स ऑफ ओरिजिन, सेवाओं में पहुँच और ठहरने के नियम देखें। | 1 जून 2026 से लागू India–Oman CEPA के तहत ड्यूटी, रूल्स ऑफ ओरिजिन, सेवाओं में मार्केट एक्सेस और ठहरने के नियम देखें। | "market access" = मार्केट एक्सेस (glossary) |
| ui | ask_btn | जवाब पाएँ | जवाब देखें | more natural button wording |
| ui | glide_na | इस लाइन की ड्यूटी एक प्रतिशत में नहीं है; शेड्यूल देखें। | इस टैरिफ लाइन की ड्यूटी एक तय प्रतिशत में नहीं है; शेड्यूल देखें। | clearer; "tariff line" = टैरिफ लाइन |
| ui | a_mixed | HS {code} के तहत लाइनों की कैटेगरी अलग-अलग है; सटीक 12-अंकों का कोड जाँचें। | HS {code} के तहत टैरिफ लाइनों की कैटेगरी अलग-अलग है; सटीक 12-अंकों का कोड जाँचें। | "tariff line" = टैरिफ लाइन (glossary) |
| roo_kb | Origin criteria (Art. 3.3) | माल तब योग्य है जब वह पूरी तरह भारत/ओमान में प्राप्त हो (Art. 3.4) या अपने HS कोड के लिए Annex 3B के प्रोडक्ट स्पेसिफिक रूल (PSR) को पूरा करता हो। | माल तब योग्य है जब वह पूरी तरह भारत/ओमान में प्राप्त हो (Art. 3.4) या अपने HS कोड के लिए Annex 3B के प्रोडक्ट-विशेष नियम (PSR) को पूरा करता हो। | same term as psr_title / f1 |
| roo_kb | Minimal operations (Art. 3.6) | संरक्षण (प्रिज़र्वेशन), दोबारा पैकिंग, सफाई, साधारण रूप से मिलाना (कॉम्बिनिंग), लेबलिंग, लंबाई के हिसाब से कटिंग और इसी तरह के काम ओरिजिन नहीं देते। | संरक्षण (प्रिज़र्वेशन), दोबारा पैकिंग, सफाई, साधारण रूप से मिलाना (कॉम्बिनिंग), लेबलिंग, लंबाई के हिसाब से कटिंग और इसी तरह के काम ओरिजिन का दर्जा नहीं देते। | reads naturally ("do not confer origin") |
| roo_kb | Direct consignment (Art. 3.12) | माल सीधे भेजें, या तीसरे देशों से केवल कस्टम्स नियंत्रण में, जहाँ उतारने, दोबारा लादने या संरक्षण के अलावा कोई काम न हो। | माल सीधे भेजें, या तीसरे देशों से होकर (ट्रांज़िट) केवल कस्टम्स नियंत्रण में, जहाँ उतारने, दोबारा लादने या संरक्षण के अलावा कोई काम न हो। | "through" third countries = transit, not "from" |
| svc | Unbound for crews and key shore personnel | क्रू और प्रमुख शोर (तटीय) कर्मियों के लिए कोई प्रतिबद्धता नहीं | क्रू और किनारे पर तैनात प्रमुख स्टाफ के लिए कोई प्रतिबद्धता नहीं | "शोर (तटीय) कर्मी" read as machine translation |
| svc | Foreign equity up to 70%; subsidiaries and branches permitte | विदेशी इक्विटी 70% तक; सब्सिडियरी और ब्रांच अनुमत; किसी स्थानीय बैंक में एकल होल्डिंग की सीमा 35%; हर बैंक की मस्कट में अधिकतम चार ब्रांच | विदेशी इक्विटी 70% तक; सब्सिडियरी और ब्रांच अनुमत; किसी स्थानीय बैंक में एक निवेशक की हिस्सेदारी अधिकतम 35%; हर बैंक की मस्कट में अधिकतम चार ब्रांच | "एकल होल्डिंग" unclear; plain business wording |
| svc | If either country later gives a third country better service | अगर कोई भी देश बाद में किसी तीसरे देश को सेवाओं में बेहतर पहुँच देता है, तो वह इसे इस CEPA के तहत भी देने के अनुरोध पर विचार करेगा। | अगर कोई भी देश बाद में किसी तीसरे देश को सेवाओं में बेहतर मार्केट एक्सेस देता है, तो वह इसे इस CEPA के तहत भी देने के अनुरोध पर विचार करेगा। | "market access" = मार्केट एक्सेस (glossary) |
| svc | Unbound (technical feasibility) | कोई प्रतिबद्धता नहीं (तकनीकी रूप से व्यवहार्य नहीं) | कोई प्रतिबद्धता नहीं (तकनीकी रूप से संभव नहीं) | everyday word |
| chapters | 62 | वूवन गारमेंट्स | वोवन गारमेंट्स | usual trade spelling (वोवन, not वूवन) |
| products | export | निर्यात, एक्सपोर्ट | निर्यात, एक्सपोर्ट, एक्सपोर्टर | add everyday search word for exporter |
| products | import | आयात, इम्पोर्ट, इंपोर्ट | आयात, इम्पोर्ट, इंपोर्ट, इम्पोर्टर | add everyday search word for importer |

Automatic check after edits: `python3 build/i18n/check_translations.py hi` -> 0 problems.

Sign-off: all 678 entries (ui 189, roo_kb 9, chapters 97, svc 281, products 102) read for consistency, register, search words and meaning; 20 changed; review level 3 complete for hi.
