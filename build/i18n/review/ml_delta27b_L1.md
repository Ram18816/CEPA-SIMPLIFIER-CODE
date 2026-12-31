# Malayalam (ml): delta of 27 December 2026 (B), level 1 draft

Entries translated and merged into `ml.json["ui"]`: **15** (all keys of `_delta_dec27b.json`). No other entry was changed
(verified by diffing against the previous file). `check_translations.py ml` result: **0 problems**.

## Consistency choices
- Treatments follow mod_TR / mod_TEP / mod_TEPM / mod_TEI:
  - "cut by {p}%" = ഡ്യൂട്ടി {p}% കുറയ്ക്കും (as mod_TR); "cut to {p}%" = ഡ്യൂട്ടി {p}% ആയി കുറയ്ക്കും (ആയി = "to", like 0% ആക്കും in mod_TEP).
  - "over {n} years" = {n} വർഷം കൊണ്ട്; "after a {m}-year wait" = {m} വർഷത്തെ കാത്തിരിപ്പിന് ശേഷം, placed first as in mod_TEPM.
  - "at once" = ഉടനടി, past tense കുറച്ചു, as in mod_TEI (ഉടനടി ഒഴിവാക്കി).
- "quota" = ക്വോട്ട, "tariff-rate quota" = താരിഫ് റേറ്റ് ക്വോട്ട (as in_TRQ, sh_2).
- "Annex 2B" kept in Latin letters (as d_annex2b, top_lead). "check with Oman Customs" = ഒമാൻ കസ്റ്റംസുമായി ഉറപ്പുവരുത്തുക (as footer, cat_blank, sources_differ).
- "normal duty" = സാധാരണ ഡ്യൂട്ടി (as mod_EXC). "imported materials", "FOB value" as in va_nom / va_fob / va_enter.
- "Question" = ചോദ്യം (as ask_title). "Sections" = വിഭാഗങ്ങൾ.

## Terms I was unsure of (for the reviewer)
1. sfx_approval "import approval": ഇറക്കുമതി അനുമതി (native word, matches ഇറക്കുമതി used throughout). A loanword option would be ഇംപോർട്ട് അപ്രൂവൽ / ഇംപോർട്ട് ലൈസൻസ്.
2. size_*: "text" = അക്ഷരങ്ങൾ (letters), not the loanword ടെക്സ്റ്റ്. "Smaller"/"Larger" rendered as ചെറിയ / വലിയ (small / large), since comparative forms sound unnatural as screen-reader labels.
3. mod_TRI tense: past (കുറച്ചു) to match mod_TEI; the other TR entries use future (കുറയ്ക്കും) as mod_TR does.

## Self-review
Back-translations of the final text, compared with the source:

| key | Malayalam | back-translation | result |
|---|---|---|---|
| va_over | ഇറക്കുമതി ചെയ്ത സാമഗ്രികളുടെ മൂല്യം FOB മൂല്യത്തേക്കാൾ കൂടുതലാകാൻ പാടില്ല: രണ്ട് കണക്കുകളും പരിശോധിക്കുക. | The value of the imported materials must not be more than the FOB value: check both figures. | same meaning |
| sfx_quota | (ക്വോട്ടയ്ക്കുള്ളിൽ) | (within quota) | same |
| sfx_approval | (ഇറക്കുമതി അനുമതി ലഭിച്ച ശേഷം) | (after import approval is obtained) | same |
| sfx_2b | (Annex 2B; ഒമാൻ കസ്റ്റംസുമായി ഉറപ്പുവരുത്തുക) | (Annex 2B; confirm with Oman Customs) | same; "confirm" is the existing wording for "check with" |
| mod_quota | (താരിഫ് റേറ്റ് ക്വോട്ടയ്ക്കുള്ളിൽ; ക്വോട്ടയ്ക്ക് മുകളിൽ സാധാരണ ഡ്യൂട്ടി ബാധകം) | (within the tariff rate quota; above the quota the normal duty applies) | same |
| mod_TRM | {m} വർഷത്തെ കാത്തിരിപ്പിന് ശേഷം, {n} വർഷം കൊണ്ട് ഡ്യൂട്ടി {p}% കുറയ്ക്കും | After a {m}-year wait, duty will be cut by {p}% over {n} years | same; {p} {n} {m} kept |
| mod_TRTO | {n} വർഷം കൊണ്ട് ഡ്യൂട്ടി {p}% ആയി കുറയ്ക്കും | Duty will be cut to {p}% over {n} years | same ("to", not "by") |
| mod_TRTO1 | ഡ്യൂട്ടി {p}% ആയി കുറയ്ക്കും | Duty will be cut to {p}% | same |
| mod_TRI | ഡ്യൂട്ടി ഉടനടി {p}% കുറച്ചു | Duty cut immediately by {p}% | same ("by") |
| size_label | അക്ഷര വലുപ്പം | Letter (text) size | same |
| size_s | ചെറിയ അക്ഷരങ്ങൾ | Small letters (smaller text) | same |
| size_m | സാധാരണ അക്ഷരങ്ങൾ | Normal letters (normal text) | same |
| size_l | വലിയ അക്ഷരങ്ങൾ | Large letters (larger text) | same |
| sections_label | വിഭാഗങ്ങൾ | Sections | same |
| question_label | ചോദ്യം | Question | same |

No meaning, number or placeholder differences found; no changes needed after review. Check re-run: 0 problems.
