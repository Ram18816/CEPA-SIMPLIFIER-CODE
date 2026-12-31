# Data quality report

Every figure in the tool comes from the official documents listed in the README. This report records how the
extracted data was checked. The same checks, with every exception listed, are in the `Data_Quality` and `DQ_*` sheets of `data/CEPA_Master.xlsx`.

**Result:** 13 of 18 checks passed outright. The others are either for information, or list a small number of lines
where the official sources themselves disagree; the tool flags those on screen rather than hiding them.

## How it was checked

1. **Independent re-extraction.** Random pages of Annex 2A (40), Annex 2B (40) and the Oman Customs tariff (50) were read
   again with a different method (text lines instead of word positions): 3,973 lines, 100% agreement on category and modality.
2. **Full re-read of the Oman Customs tariff.** All 315 pages re-read line by line: 13,999 codes, 0 category disagreements.
   This found 23 sub-lines the first parse had missed (for example sweetened milk and juice sub-lines, 8471.50.00.00.00); they were added.
3. **Official totals reproduced.** Oman duty-free lines 98.08% and India 77.79% are recomputed from the line data and match
   the published figures.
4. **Completeness.** Serial numbers in both schedules are continuous; HS-6 nomenclature compared across both countries;
   every chapter has a rule of origin; every services card was checked against the page it cites.
5. **Phasing.** The duty for every phased line reaches zero on the date its category says (0 errors).

## All checks

| Status | Area | Check | Result |
|---|---|---|---|
| Passed | All goods sources | Independent re-extraction of random pages | 3,973 sampled lines: 100% agree on category/modality (983 Annex 2B, 781 Annex 2A, 2209 Oman Customs). MFN agrees on 982/982 Oman lines; India MFN agrees on 753 of 774, the 21 others are mixed rates printed across several lines (verified by hand, then repaired). |
| Passed | Oman Customs | Full independent re-read of all 315 pages | 13,999 codes read independently; 13,999 shared with the dataset; 0 category disagreements. 23 lines the original parse had missed (mostly sweetener sub-lines and 8471.50.00.00.00) were added; the other 317 dataset lines sit on multi-line rows the plain-text method cannot read. |
| Passed | Repairs made | Errors found by this audit and corrected | 23 missing Oman tariff lines added; 498 Oman heading names cleaned of stray words; 181 India descriptions repaired (rate text had leaked into them); 194 India mixed rates ("X% or Rs. Y per unit, whichever is higher") recovered. |
| Passed | Annex 2B (Oman) | Official headline: duty-free lines | 7,721 of 7,872 lines = 98.08% (official 98.08%) |
| Passed | Annex 2B (Oman) | Official headline: immediate elimination | 7,712 of 7,872 = 97.967% (official 97.96%; differs only by rounding: 97.967% truncates to 97.96%) |
| Passed | Annex 2A (India) | Official headline: lines liberalised | 9,767 of 12,556 = 77.79% (official 77.79%) |
| Passed | Annex 2B (Oman) | Serial numbers complete | 7,872 rows, S.No 1–7,872: 0 missing, 0 duplicated |
| Passed | Annex 2A (India) | Serial numbers complete | 12,556 rows, S.No 1–12,556: 0 missing, 0 duplicated |
| Review | Oman: 2B vs Customs | Every Annex 2B line exists in the Oman Customs tariff | 7,571 of 7,872 found at 8 digits; 300 more at 6 digits (renumbered nationally); 1 not found |
| Review | Oman: 2B vs Customs | India category agrees between Customs tariff and Annex 2B | 14,145 of 14,310 agree (98.8%); 165 listed for review |
| For info | Oman: 2B vs Customs | Normal duty: Annex 2B (2022) vs Customs tariff (2026) | 7,478 HS8 lines compared: 7,462 unchanged, 16 changed. The tool uses the 2026 rate. |
| For info | Oman Customs | Different India categories inside one 8-digit code | 8 codes; the app warns about these in its answers |
| Passed | India vs Oman nomenclature | Same 6-digit HS codes on both sides | India 5,621 HS6, Oman 5,615 HS6; 5,614 shared; 7 only in India, 1 only in Oman |
| Passed | Annex 2A (India) | Rates and modalities readable | All 12,556 rates and modalities readable after the 27 Dec 2026 recheck (69 lines corrected from the PDF; none shows "see schedule" or "see PDF"). 181 descriptions and 194 mixed rates were repaired earlier. |
| Passed | Rules of origin | Every tariff line has a product-specific rule | Oman: 14,301 of 14,310 lines; India: 12,541 of 12,556. Unmatched lines are all in chapter 98 (special national codes not covered by Annex 3B). |
| Passed | Duty calculations | Phased duties reach zero on the right date | 0 errors |
| Passed | Services (Annex 8A/8B) | Each sector card matches its cited schedule page | 79 of 79 sector entries verified on their page |
| For info | Top 100 exports | Value of India's top-100 exports that enters Oman duty-free | US$ 3,134 mn of 3,236 mn = 96.8% (official figure for all exports: 99.38%) |

## Corrections made after the checks

- 181 India descriptions with rate or modality text mixed in were cleaned.
- 27 India descriptions that were only a number were replaced with the Oman heading wording (marked as such).
- 194 India mixed rates ("X% or Rs. Y per kg, whichever is higher") were rebuilt (the last 20 that said "See PDF" were corrected on 27 Dec 2026).
- 23 missing Oman Customs lines were added (14,316 lines; 14,310 after the 27 Dec 2026 recheck removed 6 non-lines).
- 498 Oman descriptions under 41 headings had a stray word fragment at the start; cleaned.

## Known limits

- 165 Oman lines where the Customs tariff and Annex 2B give different categories are marked "Sources differ" in the app.
- 6907.30 (mosaic cubes) is in Annex 2B but not in the 2026 Oman tariff.
- India's normal duty is the 2022 MFN rate printed in Annex 2A; the applied rate today may differ.

## Recheck of 24 December 2026
- Top 100 rows that were "Review" are resolved: S.No 24 bananas (excluded in both sources: no CEPA benefit),
  43 fishing nets (Annex 2B category A, 0%; Oman lists them as a restricted import, so an import approval is needed),
  71 plastic sacks and bags (category A, 0%; plastic shopping and waste bags under this code are banned imports in Oman).
- Annex 3B rules corrected from the scan: ex Chapter 18 (rules exist only for 1803 to 1806), 1902.11 pasta with eggs
  ((CC except chapter 11) or (CTH + VA 40%)), 7010 description.
- Descriptions: HS 2022 standard six-digit text plus clean national wording; every one of 26,866 lines checked
  non-empty by tests/goods_dropdown_check.js.

## Recheck of 27 December 2026 (independent testing team)
- India (Annex 2A): 69 lines corrected from the PDF (51 in the first round, 18 specific-duty rates in the second), including fresh and other dates 0804.10.10 / 0804.10.90
  (MFN 30%, immediate elimination within a 2,000-tonne quota), polyethylene 3901 (7.5%, 50% cut over 5 years within
  a cumulative quota), aluminium 7601 (phased over 10 years with a quota), imitation jewellery 7117 (20% or Rs. 400/kg,
  excluded), and 13 lines with a 5-year wait before cuts. No India line now shows "See PDF" or a blank treatment.
- 549 India descriptions had a literal "<Br>" from the PDF; replaced by a dash.
- Oman: 3 junk lines made from chapter-note text and 3 heading-only lines removed (14,310 lines now); 10 missing or
  odd duties filled from the PDF.
- Where the Oman Customs tariff leaves the India column blank, or marks a line E only because the import is
  restricted, but Annex 2B gives category A, the tool now shows the treaty's 0% with a note
  ("check with Oman Customs" or "after import approval") instead of "no CEPA benefit".
- Rules of origin: OCR noise removed from 3 descriptions; rules listed in chapter order; for HS 71 the plain-words
  rule no longer offers the build-up reduction (Annex 3B: value addition on FOB for HS 71).
- Every change, with its PDF page, is listed in `pipeline/corrections_dec27.json`.
- Headline figures after the recheck: 98.08% of Oman's lines get zero-duty access for India (immediately or phased,
  97.97% immediately); 77.79% of India's 12,556 lines liberalised. Both unchanged.
