# Hindi (hi): 27 December 2026 (B) delta, Level 1 draft

Source: build/i18n/_delta_dec27b.json. Merged into build/i18n/hi.json["ui"]; no other entry changed (git diff shows only the 15 added keys).

- Entries translated: 15 (ui 15; svc 0).
- mod_TRM / mod_TRTO / mod_TRTO1 / mod_TRI follow the existing family:
  mod_TR "ड्यूटी {n} सालों में {p}% कम" ("cut by" = "{p}% कम"), mod_TEPM "{m} साल के इंतज़ार के बाद, ...",
  mod_TEI "ड्यूटी तुरंत ..." ("at once" = तुरंत). "Cut to" = "घटकर {p}%" to keep it distinct from "cut by".
- mod_quota uses the existing in_TRQ term "टैरिफ रेट कोटा"; "the normal duty" = "सामान्य ड्यूटी" (glossary "normal (MFN) duty",
  without MFN since the source has none).
- sfx_2b keeps "Annex 2B" in Latin and reuses "ओमान कस्टम्स से पुष्टि करें" (sources_differ, cat_blank, footer).
- va_over reuses va_nom / va_fob terms: "आयातित मटीरियल", "FOB मूल्य", "आँकड़े".
- Screen-reader labels kept short: टेक्स्ट का आकार / छोटा / सामान्य / बड़ा टेक्स्ट, सेक्शन, सवाल (as in ask_title "सवाल पूछें").
- Automatic check: `python3 build/i18n/check_translations.py hi` -> 0 problems.

## Terms I was unsure of

| Term | Used | Note |
|---|---|---|
| import approval (sfx_approval) | इम्पोर्ट अप्रूवल | Business loanword, matches "इम्पोर्ट डिक्लेरेशन" in roo_s3; "आयात मंज़ूरी" is the plainer Hindi alternative. |
| Sections (sections_label) | सेक्शन | Loanword; "खंड" is formal. Used as menu name read by screen readers. |
| cut to {p}% (mod_TRTO, mod_TRTO1) | घटकर {p}% | No existing entry for "cut to"; chosen to contrast with "{p}% कम" (cut by). |

## Self-review

| Key | Hindi | Back-translation | Matches source? |
|---|---|---|---|
| va_over | आयातित मटीरियल का मूल्य FOB मूल्य से ज़्यादा नहीं हो सकता: दोनों आँकड़े जाँचें। | The value of imported material cannot be more than the FOB value: check both figures. | Yes |
| sfx_quota | (कोटा के भीतर) | (within quota) | Yes |
| sfx_approval | (इम्पोर्ट अप्रूवल के बाद) | (after import approval) | Yes |
| sfx_2b | (Annex 2B; ओमान कस्टम्स से पुष्टि करें) | (Annex 2B; confirm with Oman Customs) | Yes ("check with" rendered as the app's standard "confirm with") |
| mod_quota | (टैरिफ रेट कोटा के भीतर; कोटा से ऊपर सामान्य ड्यूटी लागू) | (within the tariff rate quota; above the quota the normal duty applies) | Yes |
| mod_TRM | {m} साल के इंतज़ार के बाद, ड्यूटी {n} सालों में {p}% कम | After a {m}-year wait, duty {p}% less over {n} years | Yes; {p} {n} {m} kept |
| mod_TRTO | ड्यूटी {n} सालों में घटकर {p}% | Duty reduced to {p}% over {n} years | Yes; {p} {n} kept |
| mod_TRTO1 | ड्यूटी घटकर {p}% | Duty reduced to {p}% | Yes; {p} kept |
| mod_TRI | ड्यूटी तुरंत {p}% कम | Duty immediately {p}% less | Yes; {p} kept |
| size_label | टेक्स्ट का आकार | Size of text | Yes |
| size_s | छोटा टेक्स्ट | Small text | Yes (comparative implied; button is the smaller step) |
| size_m | सामान्य टेक्स्ट | Normal text | Yes |
| size_l | बड़ा टेक्स्ट | Big text | Yes (comparative implied) |
| sections_label | सेक्शन | Sections | Yes |
| question_label | सवाल | Question | Yes |

No changes needed after self-review; check re-run: 0 problems.
