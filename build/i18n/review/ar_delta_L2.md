# Arabic (ar) delta review L2: 24 December 2026

Independent second-level review of every entry in build/i18n/_delta_dec24.json as it stands in build/i18n/ar.json.

Entries checked: 143 (ui 139, svc 4). Entries changed: 13 (ui 10, svc 3).
check_translations.py ar after edits: 0 problems.

Method: each entry back-translated to English and compared with the source for meaning, conditions, numbers, days and
legal sense; terms checked against review/ar_glossary.json; hard rules of TRANSLATOR_BRIEF.md checked.

## Consistency checks
- "Old Rate (Pre-CEPA)" = المعدل القديم (قبل CEPA) in normal_duty, roo_s3, about_rates_text: identical.
- "New Rate (Post-CEPA)" = المعدل الجديد (بعد CEPA) in new_rate, new_rate_on, roo_lead, glide, about_rates_text: identical.
- Bare "Old Rate" = المعدل القديم in cat_X, about_limits_text and now the banana svc text.
- Glossary: None = لا قيود (sv_yes, sh_2), Unbound = لا التزام (sv_no, sv_tech, sh_3), excluded = مستثنى, category = الفئة,
  wholly obtained, certificate of origin, import declaration, non-originating, value addition, tariff line,
  intra-corporate transferee, contractual service supplier: all match.
- Numbers/days checked: 5 working days, 12 months (x2), 15/30/90 days, 10%, 5 years, 127, 100%, 50%/20%, 2 years/90 days,
  35%/40%/5 points, Chapter 71, 1 June 2026, 1803-1806: all correct.

## Changes

| Key | Before | After | Reason |
|---|---|---|---|
| roo_s2 | يجب أن تُنقل السلع مباشرة بين الهند وعُمان. ولا يُسمح بالمرور عبر بلد آخر إلا تحت الرقابة الجمركية، ودون أي عملية سوى التفريغ وإعادة التحميل أو حفظها في حالة جيدة. | يجب أن تُنقل السلع مباشرة بين الهند وعُمان. ولا يُسمح بالمرور عبر بلد آخر إلا تحت الرقابة الجمركية، ودون إجراء أي عملية عليها سوى التفريغ أو إعادة التحميل أو ما يلزم لحفظها في حالة جيدة. | List of allowed operations was mixed ("and ... or"); now clearly: unloading, reloading, or what is needed to keep goods in good condition, nothing else. |
| roo_s3 | يقدّمها المستورد إلى الجمارك مع البيان الجمركي. وبدونها تحتسب الجمارك المعدل القديم (قبل CEPA). | يقدّمها المستورد إلى الجمارك مع البيان الجمركي. وبدونها تطبّق الجمارك المعدل القديم (قبل CEPA). | تحتسب is unusual with "rate"; تطبّق is the normal customs verb (Old Rate wording unchanged). |
| roo_codes_text | WO = متحصَّل عليه بالكامل. CC = يجب أن يتغيّر فصل المواد المستوردة (HS على مستوى 2 خانة). CTH = تغيير البند (4 خانات). CTSH = تغيير البند الفرعي (6 خانات). VA x% = قيمة مضافة لا تقل عن x% في الهند أو عُمان. الصهر والصب (Melt and pour) = يجب أن يتم أول صهر وصب للصلب في الهند أو عُمان. | WO = متحصَّل عليه بالكامل. CC = يجب أن يتغيّر فصل المواد المستوردة، أي أول خانتين (2) من رمز HS. CTH = تغيير البند (4 خانات). CTSH = تغيير البند الفرعي (6 خانات). VA x% = قيمة مضافة لا تقل عن x% في الهند أو عُمان. الصهر والصب (Melt and pour) = يجب أن يتم أول صهر وصب للصلب في الهند أو عُمان. | "2 خانة" is ungrammatical; now أول خانتين (2), same digit-in-brackets method as sn_4 (L1 Q2). |
| pr_cc | يجب أن تكون كل مادة مستوردة من فصل HS (أول 2 خانة) مختلف عن فصل المنتج النهائي. | يجب أن تكون كل مادة مستوردة من فصل HS مختلف عن فصل المنتج النهائي؛ والفصل هو أول خانتين (2) من الرمز. | Same grammar fix for "أول 2 خانة" (L1 Q2). |
| coo_late | يمكن إصدارها حتى 12 شهراً بعد الشحن، مع عبارة "ISSUED RETROSPECTIVELY" (صادرة بأثر رجعي). | لا يزال بالإمكان إصدارها خلال مدة تصل إلى 12 شهراً من تاريخ الشحن، مع عبارة "ISSUED RETROSPECTIVELY" (صادرة بأثر رجعي). | "still" was lost; "up to 12 months after shipment" now reads as a period counted from the shipment date. |
| coo_third | مسموح. اكتب "فوترة من طرف ثالث (third-party invoicing)" وبيانات الشركة المُصدِرة للفاتورة في الخانة 7. | مسموح. اكتب "فوترة من طرف ثالث (third-party invoicing)" وبيانات الشركة التي أصدرت الفاتورة في الخانة 7. | الشركة المُصدِرة للفاتورة is easily read as المُصدِّر (exporter) without diacritics; changed to "the company that issued the invoice". |
| sq_visit | العملاء يأتون إلى بلدك للحصول على الخدمة | قدوم العملاء إلى بلدك للحصول على الخدمة | Made a verbal noun like the other three rows (تأسيس / خدمة / إرسال). |
| mob_who | لمن | المستفيدون | لمن is too bare as a column heading (L1 Q7); المستفيدون is short and clear, and does not clash with mob_cat الفئة. |
| sn_4 | يمكن لمورّدي الخدمات التعاقديين البقاء حتى سنتين (2)، قابلة للتجديد لسنتين (2) إضافيتين (بعد أن كانت المدة 90 يوماً). | يمكن لمورّدي الخدمات التعاقديين البقاء مدة تصل إلى سنتين (2)، قابلة للتجديد لسنتين إضافيتين (بعد أن كانت المدة 90 يوماً). | قابلة had no feminine noun to agree with; added مدة. Second (2) dropped as redundant (one digit satisfies the check; L1 Q3). |
| duty_on | المعدل في التاريخ | المعدل في التاريخ المحدد | المعدل في التاريخ read as "the rate in the date"; now "rate on the selected date". |
| svc: Both sources exclude bananas from CEPA (Oman Customs X; Anne... | يستثني المصدران كلاهما الموز من CEPA (الجمارك العُمانية: X؛ الملحق 2B: مستثنى): لا استفادة من CEPA، وتُطبَّق الرسوم العادية في عُمان. | يستثني المصدران كلاهما الموز من CEPA (الجمارك العُمانية: X؛ الملحق 2B: مستثنى): لا استفادة من CEPA، ويُطبَّق المعدل القديم في عُمان. | Source "normal duty" here means the Old Rate: use المعدل القديم as on the screens (L1 Q10, per review brief). |
| svc: Annex 2B gives category A (0% from 1 June 2026). Oman Custom... | يمنح الملحق 2B الفئة A (0% اعتباراً من 1 يونيو 2026). وتصنّف الجمارك العُمانية البند E لأن شباك الصيد من الواردات المقيّدة في عُمان: يلزم الحصول على موافقة استيراد، ثم يُطبَّق معدل 0% بموجب CEPA. | يمنح الملحق 2B الفئة A (0% اعتباراً من 1 يونيو 2026). وتضع الجمارك العُمانية على البند الرمز E لأن شباك الصيد من الواردات المقيّدة في عُمان: يلزم الحصول على موافقة استيراد، ثم يُطبَّق معدل 0% بموجب CEPA. | تصنّف الجمارك البند E reads as "classifies the line as E"; now "puts the code E on the line". |
| svc: Not set in Annex 3B for this heading (only 1803 to 1806 have... | غير محددة في الملحق 3B لهذا البند (القواعد موجودة فقط للبنود من 1803 إلى 1806): تأكّد لدى جهة الإصدار | لا توجد قاعدة منشأ لهذا البند في الملحق 3B (القواعد محددة فقط للبنود من 1803 إلى 1806): تأكّد لدى جهة الإصدار | Subject (the rule) was only implied by a feminine adjective; now explicit "there is no rule of origin for this heading in Annex 3B". |

## L1 open questions settled
1. "Rate" = المعدل: kept. It matches معدل MFN already in the file; السعر can read as price; فئة الرسم clashes with الفئة = category.
2. "2-digit": changed to أول خانتين (2) (roo_codes_text, pr_cc). "4 خانات" / "6 خانات" are correct grammar and stay.
3. sn_4 "2 years": word plus digit kept as سنتين (2); the repeated (2) after the renewal removed.
4. th_sno = م: kept. It is the usual serial-number column heading in Omani and GCC government tables.
5. Melt and pour = الصهر والصب (with English in brackets): kept.
6. build-up / build-down = طريقة الإضافة / طريقة الخصم: kept; matches f2 and roo_kb.
7. mob_who: changed from لمن to المستفيدون.
8. Press Information Bureau = مكتب الإعلام الصحفي (English in brackets): kept; usual Arabic name.
9. sh_7 بانتظار التفاوض: kept; it correctly says negotiation is still to come.
10. Banana svc text: changed to المعدل القديم, per the review brief (normal duty here means the Old Rate).

## Note outside the delta (not changed)
- ui mod_EXC (not in this delta) still says الرسوم العادية (MFN). If that screen also now says "Old Rate", align it in a later pass.

## Entries checked with no change
All other 130 delta entries (ui 129, svc 1: the plastic bags text) were back-translated and found correct, plain and natural.
