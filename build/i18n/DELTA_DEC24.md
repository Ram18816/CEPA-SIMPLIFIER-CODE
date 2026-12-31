# New and changed text, 24 December 2026

The tool was redesigned. 139 screen-word entries are new or changed and 4 services/notes texts are new.
They are in build/i18n/_delta_dec24.json (English). Translate them into <lang> and MERGE them into
build/i18n/<lang>.json:
- every key in delta "ui" -> set <lang>.json["ui"][key] (overwrite the old value for changed keys);
- every key in delta "svc" -> set <lang>.json["svc"][English text] = translation.
Do not change any other entry.

Rules:
1. Follow build/i18n/TRANSLATOR_BRIEF.md (placeholders, Latin terms, Western digits, business register).
2. Use the agreed terms in build/i18n/review/<lang>_glossary.json for every recurring concept, so the new text
   matches the reviewed text already in the file.
3. Rate wording (required by the client): "Old Rate (Pre-CEPA)" and "New Rate (Post-CEPA)". Translate "Old Rate" /
   "New Rate" with the everyday business word for rate, and keep "CEPA" in Latin inside the brackets, meaning
   "before CEPA" / "after CEPA". Use exactly the same two phrases everywhere they occur.
4. Keep these exactly: CEPA, HS, FOB, VA, WO, CC, CTH, CTSH, MFN, DGFT, CBIC, CPC, R&D, IT, "ISSUED RETROSPECTIVELY",
   "third-party invoicing" may be translated but keep the English in brackets, trade.gov.in, Annex numbers, Chapter numbers.
5. Short labels (buttons, table headers, status words such as "Yes, no extra limits") must stay short.
6. Plain, simple language: these screens were rewritten because users found the legal wording confusing.

Then run: python3 build/i18n/check_translations.py <lang>  and fix everything it reports (it now checks the full file).
Write a log to build/i18n/review/<lang>_delta_L1.md (count of entries translated, terms you were unsure of).
