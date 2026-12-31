# Kannada (kn): 27 December delta B (calculator error, rate notes, India treatments, screen-reader labels), Level 1 draft

Source: build/i18n/_delta_dec27b.json. Merged into build/i18n/kn.json["ui"]. I compared the file before and after the merge.
Only the 15 new entries changed. No other entry was touched. The file format (1-space indent, no trailing newline) was kept.

## Count

| Group | Entries |
|---|---|
| va_over | 1 |
| sfx_quota, sfx_approval, sfx_2b | 3 |
| mod_quota, mod_TRM, mod_TRTO, mod_TRTO1, mod_TRI | 5 |
| size_label, size_s, size_m, size_l, sections_label, question_label | 6 |
| **Total** | **15** |

Automatic check (`python3 build/i18n/check_translations.py kn`): **0 problems**.

## Consistency with existing entries

- "Annex 2B" = ಅನುಬಂಧ 2B (as in d_annex2b, top_lead). "Oman Customs" = ಓಮನ್ ಕಸ್ಟಮ್ಸ್ (glossary; sources_differ, footer).
- Treatment family (mod_TR, mod_TEP, mod_TEPM, mod_TEI):
  - "over {n} years" = {n} ವರ್ಷಗಳಲ್ಲಿ; "after a {m}-year wait" = {m} ವರ್ಷಗಳ ಕಾಯುವ ಅವಧಿಯ ನಂತರ, placed first as in mod_TEPM.
  - "cut by {p}%" = ಸುಂಕ {p}% ಕಡಿತ (as mod_TR). "cut to {p}%" = ಸುಂಕ {p}% ಗೆ ಕಡಿತ: the dative ಗೆ marks "to",
    as in mod_TEP (0% ಗೆ). "at once" = ತಕ್ಷಣ (as mod_TEI).
- "tariff-rate quota" = ಟ್ಯಾರಿಫ್ ರೇಟ್ ಕೋಟಾ (as in_TRQ). "normal duty" = ಸಾಮಾನ್ಯ ಸುಂಕ (glossary).
- "imported materials" = ಆಮದು ಮಾಡಿದ ಕಚ್ಚಾ ವಸ್ತುಗಳು and "figures" = ಮೊತ್ತಗಳು (as va_nom, va_lead, va_enter).
- "text" = ಪಠ್ಯ (as copy_fail, d_official). "question" = ಪ್ರಶ್ನೆ (as ask_title).

## Unsure terms

- size_s / size_l: ಚಿಕ್ಕ ಪಠ್ಯ / ದೊಡ್ಡ ಪಠ್ಯ ("small / large text"). Kannada usually leaves the comparative implicit; a literal
  "smaller" (ಇನ್ನಷ್ಟು ಚಿಕ್ಕ) sounds unnatural for a button name. A reviewer may prefer ಅಕ್ಷರದ ಗಾತ್ರ over ಪಠ್ಯದ ಗಾತ್ರ for size_label.
- sfx_approval: "import approval" = ಆಮದು ಅನುಮೋದನೆ. ಆಮದು ಪರವಾನಗಿ (import licence) would be narrower, so I did not use it.

## Self-review

I re-read each translation as a reviewer, back-translated it into English and compared it with the source for meaning,
numbers and placeholders.

| Key | Kannada | Back-translation | Result |
|---|---|---|---|
| va_over | ಆಮದು ಮಾಡಿದ ಕಚ್ಚಾ ವಸ್ತುಗಳ ಮೌಲ್ಯ FOB ಮೌಲ್ಯಕ್ಕಿಂತ ಹೆಚ್ಚಿರಲು ಸಾಧ್ಯವಿಲ್ಲ: ಎರಡೂ ಮೊತ್ತಗಳನ್ನು ಪರಿಶೀಲಿಸಿ. | The value of imported materials cannot be more than the FOB value: check both figures. | Matches; FOB kept |
| sfx_quota | (ಕೋಟಾದೊಳಗೆ) | (within the quota) | Matches; brackets kept |
| sfx_approval | (ಆಮದು ಅನುಮೋದನೆ ಪಡೆದ ನಂತರ) | (after getting import approval) | Matches |
| sfx_2b | (ಅನುಬಂಧ 2B; ಓಮನ್ ಕಸ್ಟಮ್ಸ್‌ನೊಂದಿಗೆ ಪರಿಶೀಲಿಸಿ) | (Annex 2B; check with Oman Customs) | Matches; 2B kept |
| mod_quota | (ಟ್ಯಾರಿಫ್ ರೇಟ್ ಕೋಟಾದೊಳಗೆ; ಕೋಟಾ ಮೀರಿದ ಪ್ರಮಾಣಕ್ಕೆ ಸಾಮಾನ್ಯ ಸುಂಕ ಅನ್ವಯ) | (within the tariff rate quota; the normal duty applies to quantities above the quota) | Matches; condition kept |
| mod_TRM | {m} ವರ್ಷಗಳ ಕಾಯುವ ಅವಧಿಯ ನಂತರ, {n} ವರ್ಷಗಳಲ್ಲಿ ಸುಂಕ {p}% ಕಡಿತ | After a {m}-year waiting period, duty cut by {p}% over {n} years | Matches; {p} {n} {m} kept and in the right roles |
| mod_TRTO | {n} ವರ್ಷಗಳಲ್ಲಿ ಸುಂಕ {p}% ಗೆ ಕಡಿತ | Duty cut to {p}% over {n} years | Matches; "to" (ಗೆ), not "by" |
| mod_TRTO1 | ಸುಂಕ {p}% ಗೆ ಕಡಿತ | Duty cut to {p}% | Matches |
| mod_TRI | ಸುಂಕ ತಕ್ಷಣ {p}% ಕಡಿತ | Duty cut at once by {p}% | Matches; "by" (no ಗೆ) |
| size_label | ಪಠ್ಯದ ಗಾತ್ರ | Text size | Matches |
| size_s | ಚಿಕ್ಕ ಪಠ್ಯ | Small text | Same meaning; comparative implicit (see Unsure terms) |
| size_m | ಸಾಮಾನ್ಯ ಪಠ್ಯ | Normal text | Matches |
| size_l | ದೊಡ್ಡ ಪಠ್ಯ | Large text | Same meaning; comparative implicit (see Unsure terms) |
| sections_label | ವಿಭಾಗಗಳು | Sections | Matches |
| question_label | ಪ್ರಶ್ನೆ | Question | Matches |

The self-review found nothing that needed fixing. The automatic check was run again after the review: 0 problems.
