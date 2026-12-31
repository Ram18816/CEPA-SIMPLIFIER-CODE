# Translation review record

Each language file (678 entries: 189 screen words, 9 rules-of-origin answers, 97 product groups, 281 services and
visa texts, 102 search-word sets) went through four steps. Every level after the draft was done by a reviewer who had
not seen the file before.

| Language | Level 1 draft | Automatic check | Level 2 accuracy (back-translation): changes | Level 3 business wording and consistency: changes | Final automatic check |
|---|---|---|---|---|---|
| Arabic (ar) | 678 entries | 0 problems | 28 | 34 | 0 problems |
| Hindi (hi) | 678 entries | 0 problems | 7 | 20 | 0 problems |
| Telugu (te) | 678 entries | 0 problems | 6 | 46 | 0 problems |
| Tamil (ta) | 678 entries | 0 problems | 18 | 56 | 0 problems |
| Malayalam (ml) | 678 entries | 0 problems | 12 | 42 | 0 problems |
| Kannada (kn) | 678 entries | 0 problems | 18 | 48 | 0 problems |

- Automatic check (`../check_translations.py`): every entry present; every number, percentage, placeholder and
  protected term (CEPA, HS, MFN, FOB, CPC, GCC, PSR, WO, CTH, CTSH, TRQ, CBIC) kept; Western digits only; text in the
  right script; no unusual length.
- `<lang>_L2.md`: every accuracy change with before, after and reason.
- `<lang>_L3.md` and `<lang>_glossary.json`: the agreed term for each recurring concept, and every wording change.

All three levels were carried out by AI reviewers working independently. Terms each reviewer flagged for a
native-speaking customs professional to confirm are listed at the end of each L3 log. Official tariff descriptions are
not translated: they stay in English as published.

## Update of 24 December 2026 (new screens: GST-style layout, Old/New Rate wording, plain rules of origin and services)
143 new or changed entries per language (139 screen texts + 4 notes). Level 1: translated (`<lang>_delta_L1.md`).
Level 2: independent reviewer (`<lang>_delta_L2.md`). Level 3: automatic check `check_translations.py` (0 problems in
all six). Changes at level 2: ar 13, hi 10, te 15, ta 6, ml 8, kn 7. Native-speaker sign-off is still recommended.

## Update of 27 December 2026 (services wording names India and Oman)
33 entries per language (21 screen texts + 12 services texts). L1 `<lang>_delta27_L1.md`, L2 `<lang>_delta27_L2.md`,
L3 automatic check (0 problems in all six). L2 changes: ar 3, hi 1, te 2, ta 5, ml 2, kn 1.

## Update of 27 December 2026, after independent testing (15 entries per language)
Duty notes "(within quota)", "(after import approval)", "(Annex 2B; check with Oman Customs)", new India treatment
wordings, a calculator message and six screen-reader labels. L1 translation with self back-translation
(`<lang>_delta27b_L1.md`); L3 automatic check: 0 problems in all six. Checked again in the second test round.
Second test round (27 Dec): mod_TRM, mod_TEPM and mod_TRTO1 reworded in English for clarity and retranslated in all
six languages (`delta27c_L1.md`, with back-translations); automatic check 0 problems.
