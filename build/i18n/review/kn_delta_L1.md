# Kannada (kn): 24 December delta, Level 1 draft

Source: build/i18n/_delta_dec24.json. Merged into build/i18n/kn.json; no other entry changed (verified by diff: 143 changed
entries, all of them delta keys).

## Count

| Section | Entries translated |
|---|---|
| ui (new or changed screen words) | 139 |
| svc (new services / notes texts) | 4 |
| **Total** | **143** |

Automatic check (`python3 build/i18n/check_translations.py kn`, full file): **0 problems**. Before the merge it reported
139 problems: 132 missing ui keys, 4 missing svc texts, and 7 old values that no longer matched the changed English
(tagline, goods_placeholder, normal_duty, glide, glide_note, th_cat, about_sources_text). The merge fixed all of them.

## Rate wording (client requirement)

- Old Rate (Pre-CEPA) = **ಹಳೆಯ ದರ (CEPA ಗಿಂತ ಮೊದಲು)**
- New Rate (Post-CEPA) = **ಹೊಸ ದರ (CEPA ನಂತರ)**

ದರ is the everyday business word for "rate" (already used in the file, e.g. MFN ದರ). Each phrase is the same string
everywhere: normal_duty, new_rate, new_rate_on, glide, roo_lead, roo_s3, cat_X, about_rates_text, about_limits_text. Where
the English has only "Old Rate" (cat_X, about_limits_text), the full phrase is still used so it stays the same everywhere.
No case suffix is attached to either phrase.

## Terms and choices

- Glossary terms used: ಮೂಲದ ನಿಯಮಗಳು, ಸರ್ಟಿಫಿಕೇಟ್ ಆಫ್ ಒರಿಜಿನ್, ಸಂಪೂರ್ಣವಾಗಿ ಪಡೆದದ್ದು, ಮೌಲ್ಯವರ್ಧನೆ, ಮೂಲದ / ಮೂಲವಲ್ಲದ,
  ಟ್ಯಾರಿಫ್ ಲೈನ್, HS ಕೋಡ್, ವರ್ಗ, ಹೊರಗಿಡಲಾಗಿದೆ, ಆಮದುದಾರ, ರಫ್ತುದಾರ, ಅಂದಾಜು, ಶೆಡ್ಯೂಲ್, ವಲಯ, ಬದ್ಧತೆ, ಮಾಹಿತಿ ಮೂಲ,
  ಓಮನ್ ಕಸ್ಟಮ್ಸ್, ಇಂಟ್ರಾ-ಕಾರ್ಪೊರೇಟ್ ಟ್ರಾನ್ಸ್‌ಫರೀ, ಒಪ್ಪಂದದ ಸೇವಾ ಪೂರೈಕೆದಾರ (ಕಾಂಟ್ರ್ಯಾಕ್ಚುಯಲ್ ಸರ್ವಿಸ್ ಸಪ್ಲೈಯರ್),
  ರಿಯಾಯಿತಿ ಇಲ್ಲ, ಸಾಮಾನ್ಯ ಸುಂಕ; existing file terms ಅಧ್ಯಾಯ, ಅನುಬಂಧ, ಹೆಡಿಂಗ್, ಸಬ್-ಹೆಡಿಂಗ್, ಕಚ್ಚಾ ವಸ್ತುಗಳು,
  ಆಮದು ಘೋಷಣೆ, ಬಿಲ್ಡ್-ಡೌನ್ / ಬಿಲ್ಡ್-ಅಪ್, "ಯಾರು ಪ್ರಯಾಣಿಸಬಹುದು" (matches a_people).
- "Not promised" (sv_no, sv_tech, sh_3_t) = ಬದ್ಧತೆ ಇಲ್ಲ, the glossary term for Unbound, so the plain label matches the
  schedule term. "Yes, no extra limits" = ಹೌದು, ಹೆಚ್ಚುವರಿ ಮಿತಿ ಇಲ್ಲ (sv_yes and sh_2_t identical); sh_2 adds the glossary
  gloss "None" (ಯಾವುದೇ ನಿರ್ಬಂಧವಿಲ್ಲ), as about_svc does.
- Kept in Latin: CEPA, HS, FOB, VA, WO, CC, CTH, CTSH, MFN, DGFT, CBIC, R&D, IT, QR, e-CoO, trade.gov.in, "ISSUED
  RETROSPECTIVELY" (with a Kannada gloss in brackets), Annex and Chapter numbers, Notification No. 48/2026-Customs (N.T.),
  UN Comtrade.
- coo_third: ಮೂರನೇ ಪಕ್ಷದ ಇನ್‌ವಾಯ್ಸಿಂಗ್ ("third-party invoicing"), with "ಇಂಗ್ಲಿಷ್‌ನಲ್ಲಿ ಬರೆದು" ("write it in English")
  added, because the certificate is in English and the exporter must write the English words in box 7.
- New placeholder {x} in pr_except is kept (it is not in the brief's list, but the check requires it).
- Shipment = ಶಿಪ್‌ಮೆಂಟ್; format = ಫಾರ್ಮ್ಯಾಟ್; licence = ಲೈಸೆನ್ಸ್; work permit = ವರ್ಕ್ ಪರ್ಮಿಟ್ (everyday business loanwords).

## Terms I was unsure of (for the native-speaker reviewer)

1. **CEPA ಗಿಂತ ಮೊದಲು** (Pre-CEPA): picked over the shorter **CEPA ಮೊದಲು** / **CEPA ಗೆ ಮುಂಚೆ**. Please confirm which a
   Karnataka business user would expect on a rate label.
2. **ಮೆಲ್ಟ್ ಅಂಡ್ ಪೋರ್ (melt and pour)** / **ಕರಗಿಸಿ ಎರಕ ಹೊಯ್ಯಬೇಕು**: the steel trade may just use the English term.
3. **ನೀಡುವ ಪ್ರಾಧಿಕಾರ** (issuing authority): there is no glossary term for this yet.
4. **ಮೂಲ (ಒರಿಜಿನ್)** in coo_keep, coo_check and rm_min_t: ಒರಿಜಿನ್ was added because ಮೂಲ alone can read as
   "original". It might be better added to the glossary.
5. **ಸ್ಥಳೀಯ ಸಂಸ್ಥೆಗಳಿಗೆ ಸಮಾನ ಉಪಚಾರ** (sh_4_t, national treatment in plain words): ಉಪಚಾರ can also mean
   hospitality or medical care. ಸಮಾನ ನಡವಳಿಕೆ or the glossary loanword ನ್ಯಾಷನಲ್ ಟ್ರೀಟ್‌ಮೆಂಟ್ are other options.
6. **ಬ್ಯಾಲೆನ್ಸ್ ಆಫ್ ಪೇಮೆಂಟ್ಸ್ (ಪಾವತಿ ಸಮತೋಲನ) ಬಿಕ್ಕಟ್ಟು** (sh_6).
7. **ಕ್ರ. ಸಂ.** (S. No.) and **ತೆರವುಗೊಳಿಸಿ** (Clear): ಅಳಿಸಿ is shorter but can mean "delete".
8. **ಒರಿಜಿನ್ ಡಿಕ್ಲರೇಷನ್** / **ಸ್ವಯಂ-ಘೋಷಣೆ** (exporter's origin declaration).
9. svc banana note: "Oman's normal duty" is kept as ಸಾಮಾನ್ಯ ಸುಂಕ (glossary) and not as the Old Rate phrase, because the
   English says "normal duty". The reviewer may want to match it to ಹಳೆಯ ದರ (CEPA ಗಿಂತ ಮೊದಲು).
