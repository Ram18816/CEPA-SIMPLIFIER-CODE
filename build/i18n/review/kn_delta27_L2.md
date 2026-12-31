# Kannada (kn): 27 December delta, Level 2 independent review

Scope: the 33 entries in build/i18n/_delta_dec27.json (21 ui keys, 12 svc texts), as they stand in build/i18n/kn.json.
I back-translated each entry into English and compared it with the source. For each one I checked that India and Oman are named, that the direction is right, the grammar of the country names, the glossary terms, and that the headers are short.

Entries checked: 33. Entries changed: 1.

## Changes

| key | before | after | reason |
|---|---|---|---|
| svc "Employees of an Indian company that has no office in Oman but has a services contract with a business in Oman; …" | … ಆದರೆ ಓಮನ್‌ನ ವ್ಯವಹಾರದೊಂದಿಗೆ ಸೇವಾ ಒಪ್ಪಂದ ಹೊಂದಿರುವ … | … ಆದರೆ ಓಮನ್‌ನಲ್ಲಿರುವ ವ್ಯಾಪಾರ ಸಂಸ್ಥೆಯೊಂದಿಗೆ ಸೇವಾ ಒಪ್ಪಂದ ಹೊಂದಿರುವ … | ವ್ಯವಹಾರ can be read as "dealing/transaction", so the back-translation was "a contract with Oman's dealings". "a business in Oman" means a firm, and the file uses ವ್ಯಾಪಾರ ಸಂಸ್ಥೆ for that (sh_4, svc_lead_*). ಓಮನ್‌ನಲ್ಲಿರುವ follows the English "in Oman". |

## Checked and left unchanged (notes)

- Direction: all _oman keys are about Indian businesses or staff going to Oman, and all _india keys are about Omani businesses or staff going to India. sq_visit_oman = ಓಮನ್‌ನ ಗ್ರಾಹಕರು ಸೇವೆಗಾಗಿ ಭಾರತಕ್ಕೆ ಬರುವುದು (clients from Oman come to India). sq_visit_india is the reverse. Both are correct.
- No entry contains ಅಲ್ಲಿ ("there"), ಆ ದೇಶ, ಸ್ವದೇಶ or ನಿಮ್ಮ ದೇಶ. ಆ ಸೇವೆ in the entry above means "that service", not "there". sh_1 to sh_3 say "the country you are going to" (ನೀವು ಹೋಗುತ್ತಿರುವ ದೇಶ), as the English does, and sh_2 and sh_3 add (ಓಮನ್ ಅಥವಾ ಭಾರತ).
- Case forms are correct throughout: ಓಮನ್‌ನಲ್ಲಿ/ಭಾರತದಲ್ಲಿ, ಓಮನ್‌ಗೆ/ಭಾರತಕ್ಕೆ, ಓಮನ್‌ನಿಂದ/ಭಾರತದಿಂದ, ಓಮನ್‌ನ/ಭಾರತದ. "Omani" is written as the attributive ಓಮನ್, as in the rest of the file. The file never uses ಓಮಾನಿ.
- sv_see_below_oman and sv_see_below_india quote who_travel_oman (ಯಾರು ಓಮನ್‌ಗೆ ಪ್ರಯಾಣಿಸಬಹುದು) and who_travel_india (ಯಾರು ಭಾರತಕ್ಕೆ ಪ್ರಯಾಣಿಸಬಹುದು) character for character.
- sv_no_*: ಬದ್ಧತೆ ಇಲ್ಲ matches the glossary term for Unbound and the reviewed "Not promised" wording.
- sh_4 keeps ಸ್ಥಳೀಯ ಕಂಪನಿಗಳು. This was a deliberate 24 December L2 choice, because ಸ್ಥಳೀಯ ಸಂಸ್ಥೆಗಳು means local government bodies.
- sh_3 leaves "Unbound" without a gloss, as the reviewed 24 December text did. The heading sh_3_t already says ಬದ್ಧತೆ ಇಲ್ಲ.
- The sq_* headers are short verbal-noun phrases that fit after sv_q.
- check_translations.py kn: 0 problems. No "_old_svc_hint" key remains.
