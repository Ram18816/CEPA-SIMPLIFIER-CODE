# Kannada (kn): 27 December delta (country names in services wording), Level 1 draft

Source: build/i18n/_delta_dec27.json. Merged into build/i18n/kn.json. I compared the file before and after the merge.
Only the 33 delta entries changed, and the "_old_svc_hint" key was deleted.

## Count

| Section | Entries translated |
|---|---|
| ui: 14 new _oman / _india keys | 14 |
| ui: 7 rewritten sh_ entries (sh_1 to sh_7) | 7 |
| svc: new services texts | 12 |
| **Total** | **33** |

Automatic check (`python3 build/i18n/check_translations.py kn`): **0 problems**.

## Country names and direction

- Grammar used: ಓಮನ್‌ನಲ್ಲಿ / ಭಾರತದಲ್ಲಿ (in), ಓಮನ್‌ಗೆ / ಭಾರತಕ್ಕೆ (to), ಓಮನ್‌ನಿಂದ / ಭಾರತದಿಂದ (from),
  ಓಮನ್‌ನ / ಭಾರತದ (of). "Indian" is ಭಾರತೀಯ. "Omani" is ಓಮನ್, used as an adjective as the file already does
  (ಓಮನ್ ಸರಕುಗಳು, ಓಮನ್ ಸೇವಾ ಪೂರೈಕೆದಾರರು).
- _oman keys are about Indian businesses and staff going to Oman. _india keys are about Omani businesses and staff going
  to India. sq_visit_oman = ಓಮನ್‌ನ ಗ್ರಾಹಕರು ಸೇವೆಗಾಗಿ ಭಾರತಕ್ಕೆ ಬರುವುದು (clients from Oman come to India). sq_visit_india
  is the reverse.
- None of the 33 entries uses "there", "that country", "home country" or "your country". The old words ಆ ದೇಶ,
  ಸ್ವದೇಶ, ಇನ್ನೊಂದು ದೇಶ and ವಿದೇಶದಲ್ಲಿ, found in the old hints and in sh_2, sh_3 and sh_4, are gone.
  sh_1, sh_2 and sh_3 keep "the country you are going to" (ನೀವು ಹೋಗುತ್ತಿರುವ ದೇಶ) because the English says it. sh_2 and
  sh_3 add "(ಓಮನ್ ಅಥವಾ ಭಾರತ)" because the English does.

## Reused reviewed terms

- "Not promised" in sv_no_oman and sv_no_india = ಬದ್ಧತೆ ಇಲ್ಲ, the same as sv_tech and sh_3_t. The full entries:
  ಬದ್ಧತೆ ಇಲ್ಲ: ಓಮನ್‌ನ ಸ್ವಂತ ಕಾನೂನು ನಿರ್ಧರಿಸುತ್ತದೆ / ಬದ್ಧತೆ ಇಲ್ಲ: ಭಾರತದ ಸ್ವಂತ ಕಾನೂನು ನಿರ್ಧರಿಸುತ್ತದೆ.
- sv_see_below_*: these quote who_travel_oman (ಯಾರು ಓಮನ್‌ಗೆ ಪ್ರಯಾಣಿಸಬಹುದು) and who_travel_india
  (ಯಾರು ಭಾರತಕ್ಕೆ ಪ್ರಯಾಣಿಸಬಹುದು) exactly. The strings were inserted from the file itself.
- svc texts reuse the terms from the old reviewed translations: ಪೂರ್ವಸಿದ್ಧತೆ, ನೇರ ಮಾರಾಟ ಇಲ್ಲ, ಓಮನ್ ಕಾರ್ಮಿಕ ಕಾನೂನುಗಳು,
  ವರ್ಗಾವಣೆಗೊಂಡ ವ್ಯವಸ್ಥಾಪಕರು, ಕಾರ್ಯನಿರ್ವಾಹಕರು ಮತ್ತು ತಜ್ಞರು, ಶಾಖೆ / ಅಂಗಸಂಸ್ಥೆ / ಸಹಸಂಸ್ಥೆ, ರಾಷ್ಟ್ರೀಯತೆಯ ಪುರಾವೆ,
  ಒಪ್ಪಂದದ ಸೇವಾ ಪೂರೈಕೆದಾರ, ಸ್ವತಂತ್ರ ವೃತ್ತಿಪರ, ವೃತ್ತಿಪರ ನಷ್ಟಭರಿಕೆ (ಪ್ರೊಫೆಷನಲ್ ಇಂಡೆಮ್ನಿಟಿ) ವಿಮೆ, ಪ್ರತಿನಿಧಿ ಕಚೇರಿ,
  ನಿಗದಿತ ಪ್ರವಾಸಿ ಪ್ರದೇಶಗಳು, 50-ವರ್ಷದ ನವೀಕರಿಸಬಹುದಾದ ಗುತ್ತಿಗೆ, ಬದ್ಧತೆ ಇಲ್ಲ (ನಾನ್-ಲೈಫ್), ಸರಕು ಸಾಗಣೆ ವಿಮೆ.
- sh_ entries keep the sentences reviewed on 24 December (ಕೀಳಾಗಿ ನಡೆಸಿಕೊಳ್ಳುವಂತಿಲ್ಲ, ವಿಲೇವಾರಿ, ಸಮಾನ ಪರಿಗಣನೆ wording
  and so on). Only the country names were added in place of ಪ್ರತಿ ದೇಶ, ಎರಡೂ ದೇಶಗಳು, ಆ ದೇಶ and ಇನ್ನೊಂದು ದೇಶ.
- Table headers sq_*: short verbal-noun phrases (… ಸ್ಥಾಪಿಸುವುದು, … ಬರುವುದು, … ಕಳುಹಿಸುವುದು). They fit under
  sv_q "ನೀವು ಮಾಡಬಯಸುವುದು". For sq_remote_*, ಸೇವೆ is used without a verb to keep the header short.

## Terms I was unsure of (for the native-speaker reviewer)

1. **ಓಮನ್ (as the adjective "Omani")**: I used it as the file does (ಓಮನ್ ವ್ಯಾಪಾರಸ್ಥರು, ಓಮನ್ ಹೂಡಿಕೆದಾರರು, ಓಮನ್ ಸಿಬ್ಬಂದಿ).
   ಓಮಾನಿ is another option. In "ಓಮನ್‌ನ ಒಪ್ಪಂದದ ಸೇವಾ ಪೂರೈಕೆದಾರರು" I used the genitive so that it cannot be read as
   "Oman contract".
2. **ಆಸ್ತಿ (ರಿಯಲ್ ಎಸ್ಟೇಟ್)**: the new English says "property", where the old text said "real estate". I kept the old
   loanword in brackets.
3. **ವ್ಯಾಪಾರಸ್ಥರು** (business people): this is new in this file. ಉದ್ಯಮಿಗಳು is the more formal option.
4. **"Contract workers"** (svc, India's list): I kept the glossary term ಒಪ್ಪಂದದ ಸೇವಾ ಪೂರೈಕೆದಾರರು. I did not use a literal
   "contract workers" phrase, because ಗುತ್ತಿಗೆ ಕಾರ್ಮಿಕರು means labourers hired on contract.
5. **"India's list" = ಭಾರತದ ಪಟ್ಟಿ**: this matches sh_1, where "list" is ಪಟ್ಟಿ. The old hint used ಶೆಡ್ಯೂಲ್.
6. **ಭಾರತ ಮತ್ತು ಓಮನ್ ನಡುವೆ** (sh_6, sh_7): I did not add a case marker before ನಡುವೆ. This is the common written form.
