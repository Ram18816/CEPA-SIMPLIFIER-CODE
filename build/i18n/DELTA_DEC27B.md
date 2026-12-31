# Small update, 27 December 2026 (after independent testing)

15 new screen entries are in build/i18n/_delta_dec27b.json ("ui"). Set <lang>.json["ui"][key] = translation for
each. Do not change any other entry.

What they are:
- va_over: an error message in the value-addition calculator.
- sfx_quota, sfx_approval, sfx_2b: short notes in brackets that follow a duty rate, e.g. "0% (within quota)".
  Keep the brackets. Keep "Annex 2B" and "Oman Customs" consistent with the existing entries for those names.
- mod_quota: follows a treatment description; mod_TRM, mod_TRTO, mod_TRTO1, mod_TRI: India's tariff treatments.
  Keep {p}, {n}, {m} placeholders exactly. Use the same words as the existing mod_TR, mod_TEP and mod_TEPM entries
  (read them in <lang>.json) so the treatments read as one family.
- size_label, size_s, size_m, size_l, sections_label, question_label: names read aloud by screen readers for the
  A− A A+ buttons, the menu and the question box. Short, plain words.

Follow build/i18n/TRANSLATOR_BRIEF.md and build/i18n/review/<lang>_glossary.json. Then run
python3 build/i18n/check_translations.py <lang> and fix everything it reports. Write
build/i18n/review/<lang>_delta27b_L1.md (count, unsure terms).

Then, as a second, independent step, re-read each of your 15 translations as a reviewer would: back-translate each
into English, compare with the source, and fix anything that differs in meaning, number or placeholder. Record
the back-translations in the same log file under "Self-review".
Reply with only the count and any unsure terms.
