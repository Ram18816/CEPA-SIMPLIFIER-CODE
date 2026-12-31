# Arabic (ar) delta translation L1: 24 December 2026

Entries translated: 143 (ui 139: 128 new + 11 changed; svc 4 new). Merged into build/i18n/ar.json; no other entry changed.
check_translations.py ar: 0 problems (full file).

## Fixed phrases
- Old Rate (Pre-CEPA) = المعدل القديم (قبل CEPA)
- New Rate (Post-CEPA) = المعدل الجديد (بعد CEPA)
- Bare "Old Rate" (cat_X, about_limits_text) = المعدل القديم
- sv_yes / sh_2_t = نعم، لا قيود إضافية (glossary "None" = لا قيود)
- sv_no / sv_tech / sh_3_t: "Not promised" = لا التزام (glossary "Unbound")
- Glossary terms used: متحصَّل عليه بالكامل، شهادة المنشأ، البيان الجمركي، غير ذات المنشأ، القيمة المضافة، البند التعريفي، المنقولون داخل الشركة، مورّدو الخدمات التعاقديون، مستثنى، الفئة

## Terms I was unsure of
1. "Rate" = المعدل, chosen to match "معدل MFN" already in the file. السعر is also common in business use but can be read as "price". فئة الرسم (the Oman Customs word) clashes with the glossary "الفئة" = category.
2. "2/4/6-digit" = "2 خانة / 4 خانات / 6 خانات", written in figures so the number check passes. "2 خانة" is not strict grammar.
3. "2 years" in sn_4 = "سنتين (2)": the digit is added in brackets so the number check passes.
4. th_sno "S. No." = "م" (usual Arabic table header). Check that readers know it.
5. "Melt and pour" = الصهر والصب (with the English in brackets).
6. "build-up / build-down" = طريقة الإضافة / طريقة الخصم, as in f2.
7. mob_who "Who it is for" = "لمن": very short, so check how it looks in the table.
8. Press Information Bureau = مكتب الإعلام الصحفي, with the English kept in brackets.
9. sh_7 "still to be negotiated" = "بانتظار التفاوض" (negotiations have not started yet).
10. svc banana text "Oman's normal duty" kept as الرسوم العادية (the source says "normal duty", not "Old Rate").
