# Review level 2: accuracy (independent back-translation review)

You did NOT write this translation. Your job is to find and fix errors of meaning.
Files: source = build/i18n/_source_for_translators.json; translation = build/i18n/<lang>.json; brief = build/i18n/TRANSLATOR_BRIEF.md.

For EVERY entry in ui, roo_kb, chapters, svc:
1. Back-translate the target text into English in your head and compare it with the source.
2. Fix: wrong meaning, missing or added conditions, wrong numbers, limits, percentages or durations, wrong legal sense
   (e.g. "None" must mean "no limitation", "Unbound" must mean "no commitment"), wrong customs/trade terms,
   wrong country or direction (India vs Oman), grammar errors, text left in English that should be translated.
3. Keep every placeholder, acronym and number rule in the brief.
4. "products": fill any empty entries (new ones were added: certificate of origin, rules of origin, visa, stay, ownership,
   duty, import, export) with 2–4 search words people would type, and fix wrong ones.

Edit build/i18n/<lang>.json in place (load with Python, change values, save with ensure_ascii=False, indent=1).
Then run: python3 build/i18n/check_translations.py <lang>  and fix anything it reports.
Write a log to build/i18n/review/<lang>_L2.md: a table of every change (section, key or English text shortened to
60 characters, before, after, reason) and a count of entries checked. Reply with only the number of entries checked
and changed.
