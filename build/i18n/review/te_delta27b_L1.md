# Telugu (te): Level 1 translation of the 27 December 2026 (B) update

Source: build/i18n/_delta_dec27b.json. Merged into build/i18n/te.json["ui"] (Python, ensure_ascii=False, indent=1).

## Count

- "ui": 15 new entries (va_over, sfx_quota, sfx_approval, sfx_2b, mod_quota, mod_TRM, mod_TRTO, mod_TRTO1, mod_TRI,
  size_label, size_s, size_m, size_l, sections_label, question_label).
- No other entry changed (checked against a copy taken before the merge: exactly these 15 keys differ).
- `python3 build/i18n/check_translations.py te`: 0 problems.

## Wording

- Treatment family follows the existing entries: mod_TR "{n} సంవత్సరాల్లో డ్యూటీ {p}% తగ్గింపు" (cut BY), mod_TEP
  "... దశలవారీగా 0% కి" (phased TO), mod_TEPM "మొదటి {m} సంవత్సరాలు మార్పు లేదు, తర్వాత ..." (the wait), mod_TEI "వెంటనే".
  "cut to {p}%" = "{p}% కి" (with కి, as in TEP); "cut by {p}%" = "{p}% తగ్గింపు" (no కి, as in TR).
- "Annex 2B" = అనెక్స్ 2B, "Oman Customs" = ఒమన్ కస్టమ్స్, "check with Oman Customs" = "ఒమన్ కస్టమ్స్‌తో నిర్ధారించుకోండి"
  (as in sources_differ, cat_blank, footer). "tariff-rate quota" = టారిఫ్ రేట్ కోటా (as in in_TRQ).
- "import approval" = దిగుమతి అనుమతి (అనుమతి, as in the svc approval entries).
- va_over uses the va_nom / va_fob terms: దిగుమతి చేసిన మెటీరియల్స్ విలువ, FOB విలువ; "figures" = అంకెలు (as in va_lead).

## Terms I was unsure of

1. size_s / size_l: "Smaller text" / "Larger text" = "చిన్న అక్షరాలు" / "పెద్ద అక్షరాలు" (small / large letters). The
   comparative is implied by the A− / A+ buttons; a strict comparative ("ఇంకా చిన్న") reads awkwardly as a label.
2. size_label "Text size" = "అక్షరాల సైజు" (loanword సైజు rather than పరిమాణం).
3. sfx_quota "(within quota)" = "(కోటా లోపల)"; "కోటా పరిధిలో" is an alternative.

## Self-review

Back-translation of each entry, compared with the source:

| key | Telugu | back-translation | result |
|---|---|---|---|
| va_over | దిగుమతి చేసిన మెటీరియల్స్ విలువ FOB విలువ కంటే ఎక్కువ ఉండకూడదు: రెండు అంకెలను చెక్ చేయండి. | The value of imported materials must not be more than the FOB value: check the two figures. | matches |
| sfx_quota | (కోటా లోపల) | (inside the quota) | matches |
| sfx_approval | (దిగుమతి అనుమతి తర్వాత) | (after import permission) | matches |
| sfx_2b | (అనెక్స్ 2B; ఒమన్ కస్టమ్స్‌తో నిర్ధారించుకోండి) | (Annex 2B; confirm with Oman Customs) | matches ("check" = confirm, consistent with existing entries) |
| mod_quota | (టారిఫ్ రేట్ కోటా లోపల; కోటా దాటితే సాధారణ డ్యూటీ వర్తిస్తుంది) | (within a tariff rate quota; if the quota is exceeded, the normal duty applies) | matches |
| mod_TRM | మొదటి {m} సంవత్సరాలు మార్పు లేదు, తర్వాత {n} సంవత్సరాల్లో డ్యూటీ {p}% తగ్గింపు | No change for the first {m} years, then duty cut by {p}% over {n} years | matches; {p} {n} {m} kept |
| mod_TRTO | {n} సంవత్సరాల్లో డ్యూటీ దశలవారీగా {p}% కి | Duty phased to {p}% over {n} years | matches ("cut to"; "to" kept via కి) |
| mod_TRTO1 | డ్యూటీ {p}% కి తగ్గింపు | Duty reduced to {p}% | matches |
| mod_TRI | డ్యూటీ వెంటనే {p}% తగ్గింపు | Duty immediately cut by {p}% | matches |
| size_label | అక్షరాల సైజు | Letter size | matches |
| size_s | చిన్న అక్షరాలు | Small letters | meaning kept (comparative implied; see unsure 1) |
| size_m | సాధారణ అక్షరాలు | Normal letters | matches |
| size_l | పెద్ద అక్షరాలు | Large letters | meaning kept (see unsure 1) |
| sections_label | విభాగాలు | Sections | matches |
| question_label | ప్రశ్న | Question | matches |

No changes were needed after the self-review; check_translations.py still reports 0 problems.
