# Review level 3: business wording and consistency (final independent review)

You did NOT write or review this translation before. Two earlier levels checked accuracy. Your job:
1. Consistency: build a glossary of how each recurring English term is translated (duty, customs duty, tariff,
   tariff line, HS code, category, phased out, eliminated, excluded, rule of origin, certificate of origin, value
   addition, market access, national treatment, None, Unbound, mode of supply, foreign equity, business visitor,
   intra-corporate transferee, contractual service supplier, independent professional, horizontal commitments,
   exporter, importer, estimate). Make every entry use the same term. Save it as build/i18n/review/<lang>_glossary.json
   ({"English term": "target term"}).
2. Register: rewrite anything that reads like word-for-word machine translation into the wording that exporters,
   customs brokers, chartered accountants and business owners actually use. Prefer common business loanwords where
   that is normal usage. Keep UI labels (buttons, tabs, short labels) short enough for a button.
3. Search words ("products"): make sure each entry has the everyday word people would type.
4. Read every entry once more for meaning; fix anything still wrong.
Follow build/i18n/TRANSLATOR_BRIEF.md hard rules. Edit build/i18n/<lang>.json in place (Python, ensure_ascii=False,
indent=1), then run: python3 build/i18n/check_translations.py <lang> and fix anything reported.
Write build/i18n/review/<lang>_L3.md: the glossary, a table of every change (key or English shortened, before, after,
reason) and a final sign-off line stating entries checked. Reply with only entries checked, entries changed, and any
term you think a native-speaking customs professional should still confirm.
