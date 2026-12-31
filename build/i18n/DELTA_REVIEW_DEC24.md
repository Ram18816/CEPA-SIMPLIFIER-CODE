# Independent review of the 24 December new text

You did NOT translate this text. Review only the entries listed in build/i18n/_delta_dec24.json, as they now stand in
build/i18n/<lang>.json ("ui" keys and the 4 "svc" texts).
For each: back-translate into English and compare with the source; fix meaning errors, missing conditions, wrong
numbers or days, wrong legal sense; check the terms match build/i18n/review/<lang>_glossary.json; check "Old Rate
(Pre-CEPA)" and "New Rate (Post-CEPA)" are rendered identically everywhere; make wording plain and natural for
business users; keep short labels short. Follow build/i18n/TRANSLATOR_BRIEF.md hard rules.
Edit build/i18n/<lang>.json in place (Python, ensure_ascii=False, indent=1), then run
python3 build/i18n/check_translations.py <lang> and fix anything reported.
Write build/i18n/review/<lang>_delta_L2.md: table of every change (key, before, after, reason) and entries checked.
Reply with only: entries checked, entries changed.

Also: the screens now call the pre-CEPA duty the "Old Rate". Where the 4 svc texts or entries say "normal duty" in the
sense of the Old Rate, prefer the same Old Rate word used on the screens. Read the L1 log
build/i18n/review/<lang>_delta_L1.md for the translator's open questions and settle each one.
