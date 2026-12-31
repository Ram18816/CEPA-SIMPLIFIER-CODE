# Three reworded entries, 27 December 2026 (second test round)

Testers found the old wording ambiguous ("after a 5-year wait" read as 5 + 10 = 15 years; "cut to 2.5%" was wrong
for lines already below 2.5%). The English in build/i18n/_delta_dec27c.json ("ui") now says:
- mod_TRM: the cut is made in yearly steps over {n} years in total, and nothing is cut in the first {m} years.
- mod_TEPM: the same for duty phased to 0%.
- mod_TRTO1: "cut to at most {p}%" (lines already lower keep their lower rate).
For each of the 6 languages ar, hi, te, ta, ml, kn: overwrite <lang>.json["ui"][key] with a translation that makes
clear the total period is {n} years (not {m}+{n}). Keep {p}, {n}, {m} exactly. Match the style of the other mod_*
entries in that file. Follow build/i18n/TRANSLATOR_BRIEF.md and the glossary in build/i18n/review/<lang>_glossary.json.
Run python3 build/i18n/check_translations.py <lang> for each and fix anything reported.
Write build/i18n/review/delta27c_L1.md with, per language, the three translations and an English back-translation.
Reply with only "done" and any doubts.
