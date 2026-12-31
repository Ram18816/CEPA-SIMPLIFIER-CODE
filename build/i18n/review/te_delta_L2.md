# Telugu (te): Level 2 independent review of the 24 December 2026 new text

Scope: every entry in build/i18n/_delta_dec24.json as it stands in build/i18n/te.json (139 "ui" keys, 4 "svc" texts).
Each entry was back-translated into English and compared with the source (meaning, conditions, numbers, days, legal sense),
checked against review/te_glossary.json and TRANSLATOR_BRIEF.md hard rules, and read for plain business Telugu.

- Entries checked: 143 (ui 139, svc 4).
- Entries changed: 15 (ui 12, svc 3). No entry outside the delta was changed (checked by diff against a copy taken before editing).
- `python3 build/i18n/check_translations.py te`: 0 problems after the edits.

## Changes

| Section | Key | Before | After | Reason |
|---|---|---|---|---|
| ui | roo_lead | కొత్త రేటు (CEPA తర్వాత) భారత్ లేదా ఒమన్‌లో తయారైన వస్తువులకు మాత్రమే వర్తిస్తుంది. మీ షిప్‌మెంట్‌కు అది వస్తుందో లేదో మూడు చెక్‌లు నిర్ణయిస్తాయి. | కొత్త రేటు (CEPA తర్వాత) భారత్ లేదా ఒమన్‌లో తయారైన వస్తువులకు మాత్రమే వర్తిస్తుంది. మీ షిప్‌మెంట్‌కు అది వస్తుందో లేదో మూడు అంశాలు నిర్ణయిస్తాయి. | "చెక్‌లు" can read as bank cheques (చెక్కులు); "అంశాలు" (points) is unambiguous |
| ui | roo_s1 | అది అక్కడే పూర్తిగా ఉత్పత్తి అయినది అయి ఉండాలి (అక్కడ పండించినది, పుట్టి పెరిగినది, తవ్వి తీసినది లేదా పట్టినది), లేదా కింద దాని HS కోడ్‌కు ఉన్న నియమాన్ని పాటించాలి; దిగుమతి చేసిన మెటీరియల్స్ వాడినప్పుడు ఎంత ప్రాసెసింగ్ లేదా విలువ అవసరమో ఆ నియమం చెబుతుంది. | అది అక్కడే పూర్తిగా ఉత్పత్తి అయినది అయి ఉండాలి (అక్కడ పండించినది, పుట్టి పెరిగినది, తవ్వి తీసినది లేదా చేపల వేటలో పట్టినది), లేదా కింద దాని HS కోడ్‌కు ఉన్న నియమాన్ని పాటించాలి; దిగుమతి చేసిన మెటీరియల్స్ వాడినప్పుడు ఎంత ప్రాసెసింగ్ లేదా విలువ అవసరమో ఆ నియమం చెబుతుంది. | L1 Q4: "పట్టినది" alone means just "caught"; source says "fished" |
| ui | pr_wo | భారత్ లేదా ఒమన్‌లో పూర్తిగా ఉత్పత్తి అయి ఉండాలి (అక్కడ పండించినది, పుట్టి పెరిగినది, తవ్వి తీసినది లేదా పట్టినది); దిగుమతి చేసిన మెటీరియల్స్ ఉండకూడదు. | భారత్ లేదా ఒమన్‌లో పూర్తిగా ఉత్పత్తి అయి ఉండాలి (అక్కడ పండించినది, పుట్టి పెరిగినది, తవ్వి తీసినది లేదా చేపల వేటలో పట్టినది); దిగుమతి చేసిన మెటీరియల్స్ ఉండకూడదు. | L1 Q4: same as roo_s1 |
| ui | roo_codes_text | WO = పూర్తిగా ఉత్పత్తి అయినవి. CC = దిగుమతి చేసిన మెటీరియల్స్ చాప్టర్ మారాలి (2-అంకెల HS). CTH = హెడింగ్ మారాలి (4-అంకెలు). CTSH = సబ్-హెడింగ్ మారాలి (6-అంకెలు). VA x% = భారత్ లేదా ఒమన్‌లో కనీసం x% వాల్యూ అడిషన్. మెల్ట్ అండ్ పోర్ = స్టీల్‌ను మొదట భారత్ లేదా ఒమన్‌లోనే కరిగించి పోయాలి. | WO = పూర్తిగా ఉత్పత్తి అయినవి. CC = దిగుమతి చేసిన మెటీరియల్స్ చాప్టర్ మారాలి (2-అంకెల HS). CTH = హెడింగ్ మారాలి (4-అంకెలు). CTSH = సబ్-హెడింగ్ మారాలి (6-అంకెలు). VA x% = భారత్ లేదా ఒమన్‌లో కనీసం x% వాల్యూ అడిషన్. మెల్ట్ అండ్ పోర్ = స్టీల్‌ను మొదట భారత్ లేదా ఒమన్‌లోనే కరిగించి పోత పోయాలి. | L1 Q2: "పోత పోయడం" is the normal Telugu for casting/pouring molten metal; "పోయాలి" alone reads as "pour (a liquid)". Loanword label మెల్ట్ అండ్ పోర్ kept (used as-is in the steel trade) |
| ui | pr_melt | ఇనుము లేదా స్టీల్‌ను భారత్ లేదా ఒమన్‌లోనే కరిగించి పోయాలి (మెల్ట్ అండ్ పోర్). | ఇనుము లేదా స్టీల్‌ను భారత్ లేదా ఒమన్‌లోనే కరిగించి పోత పోయాలి (మెల్ట్ అండ్ పోర్). | L1 Q2: same as roo_codes_text |
| ui | va_ok | {n}% సరిపోతుంది | {n}% నెరవేరింది | "{n}% సరిపోతుంది" reads as "{n}% is enough"; source means the {n}% requirement is met |
| ui | coo_issue_om | CEPA కోసం ఒమన్ నోటిఫై చేసిన జారీ అధికార సంస్థ. | CEPA కోసం ఒమన్ నోటిఫై చేసిన జారీ చేసే అధికార సంస్థ. | L1 Q5: "జారీ చేసే అధికార సంస్థ" (authority that issues) is the natural phrase; used the same in all 3 places |
| ui | coo_check | సర్టిఫికేట్‌ను చెక్ చేయమని కస్టమ్స్ జారీ అధికార సంస్థను అడగవచ్చు: ప్రామాణికతపై 15 రోజుల్లో, డాక్యుమెంట్ల కాపీలకు 30 రోజుల్లో, ఒరిజిన్‌పై సందేహాలకు 90 రోజుల్లో సమాధానం ఇవ్వాలి. | సర్టిఫికేట్‌ను చెక్ చేయమని కస్టమ్స్ జారీ చేసే అధికార సంస్థను అడగవచ్చు: ప్రామాణికతపై 15 రోజుల్లో, డాక్యుమెంట్ల కాపీలకు 30 రోజుల్లో, ఒరిజిన్‌పై సందేహాలకు 90 రోజుల్లో సమాధానం ఇవ్వాలి. | L1 Q5: same term as coo_issue_om |
| ui | coo_lang | ఇంగ్లీష్‌లో, CEPA ఫార్మాట్‌లో (అనెక్స్ 3C), ప్రత్యేక సీరియల్ నంబర్‌తో; ఎలక్ట్రానిక్ సర్టిఫికేట్‌పై QR కోడ్ ఉంటుంది. | ఇంగ్లీష్‌లో, CEPA ఫార్మాట్‌లో (అనెక్స్ 3C), యూనిక్ సీరియల్ నంబర్‌తో; ఎలక్ట్రానిక్ సర్టిఫికేట్‌పై QR కోడ్ ఉంటుంది. | "ప్రత్యేక" means "special", not "unique"; "యూనిక్" is the everyday business loanword |
| ui | rm_cum | భారతీయ ఎగుమతిదారు ఒమన్ ఒరిజిన్ మెటీరియల్స్‌ను భారతీయ మెటీరియల్స్‌గానే పరిగణించవచ్చు, అలాగే ఒమన్ ఎగుమతిదారు కూడా. | భారతీయ ఎగుమతిదారు ఒమన్ ఒరిజిన్ మెటీరియల్స్‌ను భారతీయ మెటీరియల్స్‌గానే పరిగణించవచ్చు, అలాగే ఒమన్ ఎగుమతిదారు భారత్ ఒరిజిన్ మెటీరియల్స్‌ను ఒమన్ మెటీరియల్స్‌గా పరిగణించవచ్చు. | "and likewise the Omani exporter too" was ambiguous (could read as Omani exporter treating Omani materials as Indian); "the other way round" now spelled out |
| ui | sq_visit | సేవ కోసం క్లయింట్లు మీ దేశానికి వస్తారు | సేవ కోసం క్లయింట్లు మీ దేశానికి రావడం | Row label made the same form as the other 3 rows (sq_setup, sq_staff end in -డం/-పడం) |
| ui | about_limits_text | భారత్ పాత రేటు (CEPA ముందు) అనెక్స్ 2A లో ఉన్న 2022 MFN రేటు; ఈరోజు వర్తించే రేటు వేరుగా ఉండవచ్చు. యాంటీ-డంపింగ్ డ్యూటీలు ఇంకా వర్తిస్తాయి. మార్గదర్శకం మాత్రమే: ఒమన్ కస్టమ్స్ లేదా CBIC తో నిర్ధారించుకోండి. | భారత్ పాత రేటు అంటే అనెక్స్ 2A లో ఉన్న 2022 MFN రేటు; ఈరోజు వర్తించే రేటు వేరుగా ఉండవచ్చు. యాంటీ-డంపింగ్ డ్యూటీలు ఇంకా వర్తిస్తాయి. మార్గదర్శకం మాత్రమే: ఒమన్ కస్టమ్స్ లేదా CBIC తో నిర్ధారించుకోండి. | Source says only "India's Old Rate" (no bracket), as in cat_X, so short form used; "అంటే" added so it reads as a definition |
| svc | Both sources exclude bananas from CEPA (Oman Customs X; Anne… | అరటిపండ్లను రెండు మూలాలూ CEPA నుండి బయట ఉంచాయి (ఒమన్ కస్టమ్స్ X; అనెక్స్ 2B: పరిధిలో లేదు): CEPA ప్రయోజనం లేదు, ఒమన్ సాధారణ డ్యూటీ వర్తిస్తుంది. | అరటిపండ్లను రెండు మూలాలూ CEPA నుండి బయట ఉంచాయి (ఒమన్ కస్టమ్స్ X; అనెక్స్ 2B: పరిధిలో లేదు): CEPA ప్రయోజనం లేదు, ఒమన్ పాత రేటు (CEPA ముందు) వర్తిస్తుంది. | "normal duty" here is the Old Rate: use the same words as the screens (normal_duty) |
| svc | Annex 2B gives category A (0% from 1 June 2026). Oman Custom… | అనెక్స్ 2B కేటగిరీ A ఇస్తుంది (1 జూన్ 2026 నుండి 0%). ఫిషింగ్ నెట్‌లు ఒమన్‌లో పరిమిత దిగుమతి కాబట్టి ఒమన్ కస్టమ్స్ ఈ లైన్‌ను E గా గుర్తించింది: దిగుమతి అనుమతి అవసరం, ఆ తర్వాత CEPA 0% వర్తిస్తుంది. | అనెక్స్ 2B కేటగిరీ A ఇస్తుంది (1 జూన్ 2026 నుండి 0%). ఫిషింగ్ నెట్‌లు ఒమన్‌లో నియంత్రిత దిగుమతి కాబట్టి ఒమన్ కస్టమ్స్ ఈ లైన్‌ను E గా గుర్తించింది: దిగుమతి అనుమతి అవసరం, ఆ తర్వాత CEPA 0% వర్తిస్తుంది. | Wrong legal sense: "పరిమిత" = limited (quantity); "restricted import" = needs approval, which is "నియంత్రిత" |
| svc | Not set in Annex 3B for this heading (only 1803 to 1806 have… | ఈ హెడింగ్‌కు అనెక్స్ 3B లో నియమం లేదు (1803 నుండి 1806 వరకు మాత్రమే నియమాలు ఉన్నాయి): జారీ అధికార సంస్థతో నిర్ధారించుకోండి | ఈ హెడింగ్‌కు అనెక్స్ 3B లో నియమం లేదు (1803 నుండి 1806 వరకు మాత్రమే నియమాలు ఉన్నాయి): జారీ చేసే అధికార సంస్థతో నిర్ధారించుకోండి | L1 Q5: same term as coo_issue_om |

## Old Rate / New Rate consistency

- Old Rate (Pre-CEPA) = "పాత రేటు (CEPA ముందు)" in normal_duty, roo_s3, about_rates_text and now in the bananas svc text (was "సాధారణ డ్యూటీ").
- New Rate (Post-CEPA) = "కొత్త రేటు (CEPA తర్వాత)" in new_rate, new_rate_on, glide, roo_lead, about_rates_text.
- Where the English has only "the Old Rate" / "India's Old Rate" with no bracket (cat_X, about_limits_text) the short form "పాత రేటు" is used, the same way in both.
- about_rates_text keeps "ఒమన్ సాధారణ కస్టమ్స్ డ్యూటీ": there it translates "Oman's general customs duty" (the definition of the Old Rate), not the Old Rate label, so it is correct.

## L1 open questions: decisions

1. "Not promised" = "హామీ లేదు": KEPT. The English screens deliberately use the plain word "promise" instead of "commitment"; హామీ is used the same way in svc_how, sh_1, sh_3_t, sv_no, sv_tech, and sh_3 ties it to the schedule word "Unbound". The glossary term కమిట్‌మెంట్ లేదు stays for entries that say "Unbound"/"no commitment" (about_svc). Meaning (no commitment) is the same, so rule 5 is met.
2. Melt and pour: loanword label "మెల్ట్ అండ్ పోర్" KEPT (the English term is used as-is in the steel trade); explanation changed to "కరిగించి పోత పోయాలి" (పోత = casting), in roo_codes_text and pr_melt.
3. Build-down / build-up = "బిల్డ్-డౌన్ / బిల్డ్-అప్ పద్ధతి": KEPT; matches f2 and the business usage.
4. "Fished" = "పట్టినది": CHANGED to "చేపల వేటలో పట్టినది" in roo_s1 and pr_wo; "పట్టినది" alone only means "caught". The other three examples read naturally and were kept.
5. Issuing authority: CHANGED to "జారీ చేసే అధికార సంస్థ" (more natural than "జారీ అధికార సంస్థ"), used identically in coo_issue_om, coo_check and the Annex 3B svc text. Suggest adding it to te_glossary.json.
6. S. No. = "క్ర. సం.": KEPT; it is the standard abbreviation on Telugu forms and registers.
7. Balance-of-payments crisis = "బ్యాలెన్స్-ఆఫ్-పేమెంట్స్ సంక్షోభం": KEPT; the English term is what business readers and the press use.
8. mod_EXC / sfx_excl: NOT CHANGED, out of scope. They are not in the delta and their English source was not changed (mod_EXC still says "normal (MFN) duty"; sfx_excl says "MFN"), so the Telugu correctly follows the English. If the English of mod_EXC is later changed to "Old Rate", the Telugu should become "CEPA పరిధిలో లేదు: పాత రేటు వర్తిస్తుంది".

## Entries checked

ui: app_sub, dir_hint_oman, dir_hint_india, goods_label, goods_hint, clear_btn, list_more, browse_ch, th_chapter, th_desc, th_lines, th_sno, new_rate, new_rate_on, show_more, d_line, d_official, roo_lead, roo_s1_t, roo_s1, roo_s2_t, roo_s2, roo_s3_t, roo_s3, roo_find, roo_codes, roo_codes_text, pr_wo, pr_cc, pr_cth, pr_ctsh, pr_except, pr_va, pr_va_small, pr_melt, pr_either, th_rule_plain, psr_filter_l, va_title, va_lead, va_fob, va_nom, va_need, va_enter, va_result, va_ok, va_no, va_note, coo_title, coo_issue_in_t, coo_issue_in, coo_issue_om_t, coo_issue_om, coo_when_t, coo_when, coo_late_t, coo_late, coo_valid_t, coo_valid, coo_use_t, coo_use, coo_lang_t, coo_lang, coo_fix_t, coo_fix, coo_third_t, coo_third, coo_keep_t, coo_keep, coo_decl_t, coo_decl, coo_check_t, coo_check, roo_more, rm_dm_t, rm_dm, rm_cum_t, rm_cum, rm_min_t, rm_min, svc_lead, svc_label, svc_all, sv_q, sv_a, sv_d, sq_setup, sq_remote, sq_visit, sq_staff, sv_yes, sv_no, sv_tech, sv_visa, sv_cond, sv_own100, sv_ownpct, sv_see_below, mob_cat, mob_who, mob_stay, svc_new, sn_1, sn_2, sn_3, sn_4, sn_5, svc_new_src, svc_how, sh_1_t, sh_1, sh_2_t, sh_2, sh_3_t, sh_3, sh_4_t, sh_4, sh_5_t, sh_5, sh_6_t, sh_6, sh_7_t, sh_7, top_lead, about_rates, about_rates_text, about_hs_src, pr_all, tagline, goods_placeholder, duty_on, th_hs, th_cat, normal_duty, glide, glide_note, cat_X, about_sources_text, about_limits_text.

svc:
- Both sources exclude bananas from CEPA (Oman Customs X; Annex 2B excluded): no CEPA benefit, Oman's normal duty applies.
- Annex 2B gives category A (0% from 1 June 2026). Oman Customs marks the line E because fishing nets are a restricted import in Oman: an import approval is needed, then CEPA's 0% applies.
- Annex 2B gives category A (0%). In Oman Customs the plastic shopping bags and waste bags under this code are prohibited imports (Oman's single-use plastic bag ban); the other bags are category A at 0%.
- Not set in Annex 3B for this heading (only 1803 to 1806 have rules): confirm with the issuing authority
