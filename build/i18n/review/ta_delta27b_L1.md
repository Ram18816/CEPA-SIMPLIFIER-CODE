# Tamil (ta): 27 December delta B (after independent testing), Level 1 draft

Source: build/i18n/_delta_dec27b.json ("ui", 15 keys; "svc" is empty). Merged into build/i18n/ta.json["ui"];
no other entry changed (checked by comparing every value before and after the merge).

- Entries translated: 15.
- Automatic check (`python3 build/i18n/check_translations.py ta`): 0 problems.

## Consistency with existing entries
- Treatment family (mod_TR "{n} ஆண்டுகளில் டியூட்டி {p}% குறைப்பு", mod_TEP/mod_TEPM "...படிப்படியாக 0%-ஆகக் குறையும்",
  "{m} ஆண்டு காத்திருப்புக்குப் பின்,", mod_TEI "உடனடியாக"):
  - "cut by {p}%" = "{p}% குறைப்பு" (as mod_TR); "cut to {p}%" = "{p}%-ஆகக் குறைப்பு" (the "-ஆக" ending as in
    mod_TEP's "0%-ஆக"). The two differ only by "-ஆக", which is the normal Tamil way to mark "to" vs "by".
  - mod_TRM reuses mod_TEPM's wait clause word for word; mod_TRI reuses mod_TEI's "உடனடியாக".
- Oman Customs = "ஓமன் சுங்கத்துறை", "check with" = "...யிடம் உறுதிசெய்யவும்" (as footer, sources_differ, cat_blank).
- Annex 2B kept in Latin, as in d_annex2b.
- Quota: "கோட்டா", tariff-rate quota = "டேரிஃப் ரேட் கோட்டா" (as in_TRQ); normal duty = "சாதாரண டியூட்டி" (as mod_EXC).
- Import approval = "இறக்குமதி அனுமதி" (as the existing fishing-nets note on Annex 2B / Oman Customs line E).
- va_over: "figures" = "தொகைகள்" (as va_lead); "imported materials" = "இறக்குமதி மூலப்பொருட்கள்" (as va_nom/va_note).
- Screen-reader labels: plain everyday words (எழுத்து அளவு, சிறிய/சாதாரண/பெரிய எழுத்து, பிரிவுகள், கேள்வி).

## Terms I was unsure of (for review)
1. sfx_approval "(after import approval)": written as "(இறக்குமதி அனுமதிக்குப் பின்)". "அனுமதி" is used, matching
   the existing import-approval note; elsewhere in svc "approval" (government/RBI) is "ஒப்புதல்". A reviewer may
   prefer "இறக்குமதி ஒப்புதல்", but "இறக்குமதி அனுமதி" is the usual trade phrase (import permit/approval).
2. sections_label "Sections": "பிரிவுகள்". It labels the menu; if the reviewer prefers the word "மெனு" for a
   screen reader, that is an alternative.

## Self-review (back-translation)
| key | Tamil | back-translation | result |
|---|---|---|---|
| va_over | இறக்குமதி மூலப்பொருட்களின் மதிப்பு FOB மதிப்பை விட அதிகமாக இருக்க முடியாது: இரண்டு தொகைகளையும் சரிபார்க்கவும். | The value of imported materials cannot be more than the FOB value: check both figures. | matches |
| sfx_quota | (கோட்டாவுக்குள்) | (within the quota) | matches; brackets kept |
| sfx_approval | (இறக்குமதி அனுமதிக்குப் பின்) | (after import approval) | matches; brackets kept |
| sfx_2b | (Annex 2B; ஓமன் சுங்கத்துறையிடம் உறுதிசெய்யவும்) | (Annex 2B; confirm with Oman Customs) | matches; brackets and ";" kept |
| mod_quota | (டேரிஃப் ரேட் கோட்டாவுக்குள்; அதற்கு மேல் சாதாரண டியூட்டி பொருந்தும்) | (within a tariff rate quota; above it the normal duty applies) | matches; both conditions kept |
| mod_TRM | {m} ஆண்டு காத்திருப்புக்குப் பின், {n} ஆண்டுகளில் டியூட்டி {p}% குறைப்பு | After a {m}-year wait, duty reduction of {p}% over {n} years | matches; {p} {n} {m} each once, "by" (not "to") |
| mod_TRTO | {n} ஆண்டுகளில் டியூட்டி {p}%-ஆகக் குறைப்பு | Duty reduction to {p}% over {n} years | matches; "to" kept |
| mod_TRTO1 | டியூட்டி {p}%-ஆகக் குறைப்பு | Duty reduction to {p}% | matches; no period added |
| mod_TRI | டியூட்டி உடனடியாக {p}% குறைப்பு | Duty reduced immediately by {p}% | matches; "by" kept |
| size_label | எழுத்து அளவு | Letter (text) size | matches |
| size_s | சிறிய எழுத்து | Small text | "Smaller" vs "small": Tamil uses the plain adjective for the comparative in a label; meaning kept |
| size_m | சாதாரண எழுத்து | Normal text | matches |
| size_l | பெரிய எழுத்து | Large text | as size_s |
| sections_label | பிரிவுகள் | Sections | matches |
| question_label | கேள்வி | Question | matches |

No changes were needed after the self-review; the check still reports 0 problems.
