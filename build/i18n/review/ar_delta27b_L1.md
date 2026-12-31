# Arabic (ar) delta translation L1: 27 December 2026 (B)

Entries translated: 15 (ui only, all new keys from _delta_dec27b.json).
Merged into build/i18n/ar.json; no other entry changed (checked by diff against the previous file).
check_translations.py ar: 0 problems (full file).

## Fixed phrases
- Treatments follow the existing family: mod_TR = تخفيض الرسوم بنسبة {p}% على مدى {n} سنوات,
  mod_TEPM = ...، بعد فترة انتظار {m} سنوات, mod_TEI = ... فوراً. mod_TRM / mod_TRTO / mod_TRTO1 / mod_TRI reuse
  تخفيض الرسوم + بنسبة (cut by) or إلى (cut to) + على مدى {n} سنوات + بعد فترة انتظار {m} سنوات + فوراً.
- "Annex 2B" = الملحق 2B (as d_annex2b, annex_page). "Oman Customs" = الجمارك العُمانية, with تأكّد لدى as in
  sources_differ, footer, cat_blank.
- "quota" = حصة / حصة تعريفية (in_TRQ = حصة تعريفية). "normal duty" = الرسوم العادية (as mod_EXC).
- Brackets kept on sfx_quota, sfx_approval, sfx_2b and mod_quota.

## Terms I was unsure of
1. sfx_quota = (ضمن الحصة): kept short; the full term is حصة تعريفية (used in mod_quota and in_TRQ).
2. sfx_approval = (بعد الحصول على موافقة الاستيراد): "import approval" has no fixed Oman Customs term in the glossary;
   موافقة الاستيراد is the plain wording.
3. mod_TRTO = تخفيض الرسوم إلى {p}% without تدريجياً, to match mod_TR (cut) rather than mod_TEP (phased).

## Self-review (back-translation)
| key | Arabic | back-translation | result |
|---|---|---|---|
| va_over | لا يمكن أن تتجاوز قيمة المواد المستوردة قيمة FOB: راجع الرقمين. | The value of imported materials cannot exceed the FOB value: check the two figures. | matches |
| sfx_quota | (ضمن الحصة) | (within the quota) | matches |
| sfx_approval | (بعد الحصول على موافقة الاستيراد) | (after obtaining import approval) | matches |
| sfx_2b | (الملحق 2B؛ تأكّد لدى الجمارك العُمانية) | (Annex 2B; check with Oman Customs) | matches |
| mod_quota | (ضمن حصة تعريفية؛ وتُطبَّق الرسوم العادية على ما يتجاوزها) | (within a tariff quota; the normal duty applies to what exceeds it) | matches |
| mod_TRM | تخفيض الرسوم بنسبة {p}% على مدى {n} سنوات، بعد فترة انتظار {m} سنوات | Duty reduced by {p}% over {n} years, after a waiting period of {m} years | matches; {p} {n} {m} kept |
| mod_TRTO | تخفيض الرسوم إلى {p}% على مدى {n} سنوات | Duty reduced to {p}% over {n} years | matches; {p} {n} kept |
| mod_TRTO1 | تخفيض الرسوم إلى {p}% | Duty reduced to {p}% | matches; {p} kept |
| mod_TRI | تخفيض الرسوم فوراً بنسبة {p}% | Duty reduced immediately by {p}% | matches; {p} kept |
| size_label | حجم النص | Text size | matches |
| size_s | نص أصغر | Smaller text | matches |
| size_m | نص عادي | Normal text | matches |
| size_l | نص أكبر | Larger text | matches |
| sections_label | الأقسام | The sections | matches |
| question_label | السؤال | The question | matches |

No fixes were needed after the self-review. The placeholders in all 15 entries match the source (checked by script).
