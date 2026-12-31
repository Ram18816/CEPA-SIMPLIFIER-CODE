# Hindi (hi): 24 December 2026 new text, Level 2 independent review

Scope: every entry in build/i18n/_delta_dec24.json as it stands in build/i18n/hi.json.
Method: back-translated each entry into English and compared with the source (meaning, conditions, numbers, days,
legal sense); checked terms against review/hi_glossary.json; checked the Old/New Rate phrases; checked wording and
label length; applied TRANSLATOR_BRIEF.md hard rules.

- Entries checked: 143 (ui 139, svc 4).
- Entries changed: 10 (ui 9, svc 1).
- Automatic check after edits: `python3 build/i18n/check_translations.py hi` -> 0 problems.
- "Old Rate (Pre-CEPA)" = "पुराना रेट (CEPA से पहले)" and "New Rate (Post-CEPA)" = "नया रेट (CEPA के बाद)": identical in
  every delta entry that uses them (new_rate, new_rate_on, roo_lead, roo_s3, normal_duty, glide, cat_X,
  about_rates_text, about_limits_text) and now also in the bananas svc text. about_rates ("Old and new rates") is a
  generic heading, kept as "पुराने और नए रेट".

## Changes

| Key | Before | After | Reason |
|---|---|---|---|
| roo_s3 | आयातक इसे इम्पोर्ट डिक्लेरेशन (बिल ऑफ एंट्री) के साथ कस्टम्स को देता है। इसके बिना कस्टम्स पुराना रेट (CEPA से पहले) वसूलता है। | आयातक इसे इम्पोर्ट डिक्लेरेशन (भारत में बिल ऑफ एंट्री) के साथ कस्टम्स को देता है। इसके बिना कस्टम्स पुराना रेट (CEPA से पहले) वसूलता है। | "Bill of Entry" is the Indian name only; goods going to Oman use Oman's customs declaration. Now says "in India" (settles L1 question on import declaration). |
| pr_except | अध्याय या हेडिंग {x} के मटीरियल से यह बदलाव पूरा नहीं माना जाएगा। | इस बदलाव की शर्त पूरी करने के लिए अध्याय या हेडिंग {x} का मटीरियल इस्तेमाल नहीं किया जा सकता। | Old wording ("the change is not considered complete by materials of…") was unclear; now says plainly the materials cannot be used to meet the change. |
| pr_va | कम से कम {n}% वैल्यू एडिशन भारत या ओमान में होना चाहिए (बिल्ड-अप तरीके से {m}%)। | कम से कम {n}% वैल्यू एडिशन भारत या ओमान में होना चाहिए (बिल्ड-अप तरीका अपनाएँ तो {m}%)। | Condition "if you use the build-up method" made explicit. |
| va_ok | {n}% पूरा | {n}% की शर्त पूरी | "{n}% पूरा" reads as "{n}% complete"; now "{n}% requirement met". Still short. |
| coo_fix | मिटाना या ऊपर लिखना मना है। गलत सर्टिफिकेट की जगह नया सर्टिफिकेट जारी होता है। | मिटाना या ओवरराइटिंग मना है। गलत सर्टिफिकेट की जगह नया सर्टिफिकेट जारी होता है। | "ऊपर लिखना" reads as "write above"; "writing over" = ओवरराइटिंग (common trade usage). |
| coo_check | कस्टम्स जारी करने वाली अथॉरिटी से सर्टिफिकेट की जाँच करवा सकता है: असली होने पर जवाब 15 दिन में, दस्तावेज़ों की कॉपी 30 दिन में और ओरिजिन पर शंका का जवाब 90 दिन में देना होता है। | कस्टम्स जारी करने वाली अथॉरिटी से सर्टिफिकेट की जाँच करवा सकता है: सर्टिफिकेट असली है या नहीं, इसका जवाब 15 दिन में, दस्तावेज़ों की कॉपी 30 दिन में और ओरिजिन पर शंका का जवाब 90 दिन में देना होता है। | Meaning error: "असली होने पर" = "if it is genuine"; source is a reply on authenticity (whether genuine or not) within 15 days. |
| sv_see_below | नीचे "कौन जा सकता है" देखें। | नीचे "कौन यात्रा कर सकता है" देखें। | Must match the screen heading "Who can travel" (a_people = "कौन यात्रा कर सकता है"). |
| about_rates_text | पुराना रेट (CEPA से पहले) वह ड्यूटी है जो CEPA से पहले लगती थी: ओमान की सामान्य कस्टम ड्यूटी, या Annex 2A में छपी भारत की MFN दर। नया रेट (CEPA के बाद) उस माल पर, आपकी चुनी तारीख को, लगने वाली ड्यूटी है जो रूल्स ऑफ ओरिजिन पूरे करता है। | पुराना रेट (CEPA से पहले) वह ड्यूटी है जो CEPA से पहले लगती थी: ओमान की सामान्य कस्टम ड्यूटी, या Annex 2A में छपा भारत का MFN रेट। नया रेट (CEPA के बाद) वह ड्यूटी है जो रूल्स ऑफ ओरिजिन पूरे करने वाले माल पर, आपकी चुनी हुई तारीख को, लगती है। | Rate word unified to रेट as on screens ("MFN रेट" instead of "MFN दर"); New Rate sentence reordered so it reads naturally and the condition attaches clearly to the goods. |
| about_limits_text | भारत का पुराना रेट (CEPA से पहले) Annex 2A में छपी 2022 की MFN दर है; आज की लागू दर अलग हो सकती है। एंटी-डंपिंग ड्यूटी अब भी लागू है। केवल मार्गदर्शन के लिए: ओमान कस्टम्स या CBIC से पुष्टि करें। | भारत का पुराना रेट (CEPA से पहले) Annex 2A में छपा 2022 का MFN रेट है; आज का लागू रेट अलग हो सकता है। एंटी-डंपिंग ड्यूटी अब भी लागू है। केवल मार्गदर्शन के लिए: ओमान कस्टम्स या CBIC से पुष्टि करें। | Rate word unified to रेट ("MFN रेट", "लागू रेट") as on screens; settles L1 question on रेट/दर. |
| svc: "Both sources exclude bananas from CEPA (Oman Customs X; Anne…" | दोनों स्रोतों में केला CEPA से बाहर रखा गया है (ओमान कस्टम्स X; Annex 2B में बाहर रखा गया): CEPA का कोई फ़ायदा नहीं, ओमान की सामान्य ड्यूटी लागू। | दोनों स्रोतों में केला CEPA से बाहर रखा गया है (ओमान कस्टम्स X; Annex 2B में बाहर रखा गया): CEPA का कोई फ़ायदा नहीं, ओमान का पुराना रेट (CEPA से पहले) लागू। | "Oman's normal duty" here means the Old Rate: uses the screen term पुराना रेट (CEPA से पहले). |

## L1 open questions settled

| Term | Decision |
|---|---|
| Rate: रेट or दर | रेट everywhere in the delta entries (screens use it; common trade usage). "MFN दर" / "लागू दर" changed to "MFN रेट" / "लागू रेट". |
| foreign ownership (sv_own100, sv_ownpct) | Keep "विदेशी इक्विटी": glossary term for foreign equity, standard in Indian FDI wording ("100% विदेशी इक्विटी"). |
| import declaration / Bill of Entry | Keep "इम्पोर्ट डिक्लेरेशन"; the gloss is now "(भारत में बिल ऑफ एंट्री)" because Bill of Entry is only the Indian document (roo_s3). coo_use unchanged. |
| Melt and pour (roo_codes_text) | Keep the English label: the rule column shows "(melt and pour)" in English, so users must recognise it; the Hindi explanation follows it. |
| "Yes, no extra limits" | Keep "हाँ, कोई अतिरिक्त सीमा नहीं" (built on glossary None = कोई सीमा नहीं). |
| "Not promised" | Keep "कोई प्रतिबद्धता नहीं" (glossary Unbound); sh_3 explains it, and sh_3_t, sv_no, sv_tech match. |
| issuing authority | Keep "जारी करने वाली अथॉरिटी" (consistent in coo_issue_om, coo_check, svc text 4). |
| balance-of-payments crisis | Keep "भुगतान संतुलन (बैलेंस ऑफ पेमेंट्स) संकट". |
| Press Information Bureau | Keep "पत्र सूचना कार्यालय (PIB)" (official Hindi name). |
| World Customs Organization | Keep "विश्व सीमा शुल्क संगठन (WCO)". |

## Other notes

- "India–Oman" left in Latin in app_sub and tagline: matches the established product name in app_title and about_intro (accepted at L3).
- All other entries back-translated correctly with all conditions, numbers and days (5 working days, 12 months, 5 years,
  15/30/90 days, 10%, 127, 100%, 50%/20%, 2+2 years/90 days, 1 June 2026, Notification No. 48/2026) and were left unchanged.
