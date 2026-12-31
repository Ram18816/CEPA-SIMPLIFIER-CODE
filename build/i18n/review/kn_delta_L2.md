# Kannada (kn): 24 December delta, Level 2 independent review

Scope: the 143 entries in build/i18n/_delta_dec24.json (139 "ui" keys + 4 "svc" texts), as they stand in build/i18n/kn.json.
I back-translated every entry into English and compared it with the source. I checked meaning, conditions, numbers, days,
legal sense, the glossary (review/kn_glossary.json), the TRANSLATOR_BRIEF hard rules and the length of short labels.

- Entries checked: **143** (139 ui + 4 svc)
- Entries changed: **7** (6 ui + 1 svc)
- Automatic check after the edits (`python3 build/i18n/check_translations.py kn`, full file): **0 problems**
- Diff against the file before review: only the 7 entries below changed.

## Rate wording check

- Old Rate (Pre-CEPA) = **ಹಳೆಯ ದರ (CEPA ಗಿಂತ ಮೊದಲು)**: the same string in normal_duty, roo_s3, cat_X, about_rates_text,
  about_limits_text and now also in the banana svc note.
- New Rate (Post-CEPA) = **ಹೊಸ ದರ (CEPA ನಂತರ)**: the same string in new_rate, new_rate_on, roo_lead, glide, about_rates_text.
- No other wording for either rate occurs anywhere in kn.json.

## Changes

| Key | Before | After | Reason |
|---|---|---|---|
| ui.roo_codes_text | … CTH = ಹೆಡಿಂಗ್ ಬದಲಾಗಬೇಕು (4-ಅಂಕಿ). CTSH = ಸಬ್-ಹೆಡಿಂಗ್ ಬದಲಾಗಬೇಕು (6-ಅಂಕಿ). … | … (4-ಅಂಕಿಯ) … (6-ಅಂಕಿಯ) … | The same text says "2-ಅಂಕಿಯ HS"; made the three forms the same. |
| ui.coo_late | ಶಿಪ್‌ಮೆಂಟ್ ಆದ 12 ತಿಂಗಳವರೆಗೂ ಅದನ್ನು ಇನ್ನೂ ನೀಡಬಹುದು; … | ಶಿಪ್‌ಮೆಂಟ್ ಆದ ನಂತರ 12 ತಿಂಗಳವರೆಗೂ ಅದನ್ನು ಇನ್ನೂ ನೀಡಬಹುದು; … | Without ನಂತರ the time limit could be read loosely. Adding it makes "up to 12 months **after** shipment" clear. |
| ui.sn_2 | ಓಮನ್‌ನಲ್ಲಿ ಈ ಹೆಚ್ಚಿನ ವಲಯಗಳಲ್ಲಿ ಭಾರತೀಯ ಕಂಪನಿಗಳು … | ಓಮನ್‌ನಲ್ಲಿ ಈ ವಲಯಗಳ ಪೈಕಿ ಹೆಚ್ಚಿನವುಗಳಲ್ಲಿ ಭಾರತೀಯ ಕಂಪನಿಗಳು … | "ಈ ಹೆಚ್ಚಿನ ವಲಯಗಳಲ್ಲಿ" can read as "in these additional sectors". The source says "in **most** of these sectors". |
| ui.sh_4_t | ಸ್ಥಳೀಯ ಸಂಸ್ಥೆಗಳಿಗೆ ಸಮಾನ ಉಪಚಾರ | ಸ್ಥಳೀಯ ಕಂಪನಿಗಳಿಗೆ ಸಮಾನ ಪರಿಗಣನೆ | (L1 question 5) ಉಪಚಾರ reads as hospitality or medical care. ಸ್ಥಳೀಯ ಸಂಸ್ಥೆಗಳು is the usual term for local government bodies (municipalities, panchayats). ಸಮಾನ ಪರಿಗಣನೆ matches the reviewed svc entry "National treatment (Art. 8.4)" = ನ್ಯಾಷನಲ್ ಟ್ರೀಟ್‌ಮೆಂಟ್: ಸ್ಥಳೀಯರಿಗೆ ಸಮಾನ ಪರಿಗಣನೆ. |
| ui.sh_4 | … ಸ್ಥಳೀಯ ಸಂಸ್ಥೆಗಳಿಗಿಂತ ಕಡಿಮೆಯಾಗಿ ನಡೆಸಿಕೊಳ್ಳುವಂತಿಲ್ಲ; … | … ಸ್ಥಳೀಯ ಕಂಪನಿಗಳಿಗಿಂತ ಕೀಳಾಗಿ ನಡೆಸಿಕೊಳ್ಳುವಂತಿಲ್ಲ; … | Same "local bodies" problem. "ಕಡಿಮೆಯಾಗಿ ನಡೆಸಿಕೊಳ್ಳು" is not idiomatic; "ಕೀಳಾಗಿ ನಡೆಸಿಕೊಳ್ಳು" is the natural way to say "treated worse". |
| ui.sh_7 | … ಅರ್ಜಿಗಳನ್ನು ಶೀಘ್ರವಾಗಿ ಪರಿಗಣಿಸಬೇಕು … | … ಅರ್ಜಿಗಳನ್ನು ಶೀಘ್ರವಾಗಿ ವಿಲೇವಾರಿ ಮಾಡಬೇಕು … | ಪರಿಗಣಿಸು means "consider". The source says applications are "handled" quickly, which in Karnataka administrative usage is ವಿಲೇವಾರಿ (decided and disposed of). |
| svc "Both sources exclude bananas …" | … CEPA ರಿಯಾಯಿತಿ ಇಲ್ಲ, ಓಮನ್‌ನ ಸಾಮಾನ್ಯ ಸುಂಕ ಅನ್ವಯಿಸುತ್ತದೆ. | … CEPA ರಿಯಾಯಿತಿ ಇಲ್ಲ, ಓಮನ್‌ನ ಹಳೆಯ ದರ (CEPA ಗಿಂತ ಮೊದಲು) ಅನ್ವಯಿಸುತ್ತದೆ. | (L1 question 9) Here "normal duty" means the Old Rate. The review brief asks for the screen's Old Rate word, and cat_X says the same thing for X lines. |

The other 3 svc texts do not use "normal duty", so they were left as they are. Their numbers and conditions match the source:
0% from 1 June 2026, category A/E, approval then 0%, the prohibited-bag carve-out, and 1803 to 1806.

## L1 open questions: decisions

1. **CEPA ಗಿಂತ ಮೊದಲು**: kept. It is the grammatical, natural form. "CEPA ಮೊದಲು" lacks the case marker, and "CEPA ಗೆ ಮುಂಚೆ"
   sounds spoken and informal on a rate label. It is used identically everywhere.
2. **Melt and pour**: kept as ಮೆಲ್ಟ್ ಅಂಡ್ ಪೋರ್ (melt and pour) in the code legend, because the steel trade uses the English term.
   pr_melt uses the plain Kannada ಕರಗಿಸಿ ಎರಕ ಹೊಯ್ಯಬೇಕು. Both are correct.
3. **Issuing authority = (ಸರ್ಟಿಫಿಕೇಟ್) ನೀಡುವ ಪ್ರಾಧಿಕಾರ**: accepted. It is standard and clear, and it is used consistently in
   coo_issue_om, coo_check ("ಅದನ್ನು ನೀಡಿದ ಪ್ರಾಧಿಕಾರ") and the Annex 3B svc note. I suggest adding it to the glossary.
4. **ಮೂಲ (ಒರಿಜಿನ್)**: accepted in coo_keep, coo_check and rm_min_t, where ಮೂಲ alone could mean "original" or "source". I
   suggest adding "origin (of goods) = ಮೂಲ (ಒರಿಜಿನ್)" to the glossary. I did not edit the glossary, which is out of scope.
5. **ಸಮಾನ ಉಪಚಾರ**: changed to ಸಮಾನ ಪರಿಗಣನೆ, and ಸಂಸ್ಥೆಗಳು to ಕಂಪನಿಗಳು (see sh_4_t and sh_4 above).
6. **ಬ್ಯಾಲೆನ್ಸ್ ಆಫ್ ಪೇಮೆಂಟ್ಸ್ (ಪಾವತಿ ಸಮತೋಲನ) ಬಿಕ್ಕಟ್ಟು**: kept. ಪಾವತಿ ಸಮತೋಲನ is the usual Kannada economics term, and the
   loanword helps CAs and brokers.
7. **ಕ್ರ. ಸಂ.** (S. No.) and **ತೆರವುಗೊಳಿಸಿ** (Clear): both kept. ಕ್ರ. ಸಂ. is the standard Kannada abbreviation on forms and tables.
   ತೆರವುಗೊಳಿಸಿ is the usual Kannada UI word for clearing a field and does not suggest deleting data, as ಅಳಿಸಿ would.
8. **ಸ್ವಯಂ-ಘೋಷಣೆ / ಒರಿಜಿನ್ ಡಿಕ್ಲರೇಷನ್**: kept. ಸ್ವಯಂ-ಘೋಷಣೆ is the common word in Indian government forms, such as GST
   self-declaration, and the loanword in brackets in coo_decl ties it to the legal term.
9. **Banana note "normal duty"**: changed to the Old Rate phrase (see the table above).

## Entries checked without change (136)

ui: app_sub, dir_hint_oman, dir_hint_india, goods_label, goods_hint, clear_btn, list_more, browse_ch, th_chapter, th_desc,
th_lines, th_sno, new_rate, new_rate_on, show_more, d_line, d_official, roo_lead, roo_s1_t, roo_s1, roo_s2_t, roo_s2,
roo_s3_t, roo_s3, roo_find, roo_codes, pr_wo, pr_cc, pr_cth, pr_ctsh, pr_except, pr_va, pr_va_small, pr_melt, pr_either,
th_rule_plain, psr_filter_l, va_title, va_lead, va_fob, va_nom, va_need, va_enter, va_result, va_ok, va_no, va_note,
coo_title, coo_issue_in_t, coo_issue_in, coo_issue_om_t, coo_issue_om, coo_when_t, coo_when, coo_late_t, coo_valid_t,
coo_valid, coo_use_t, coo_use, coo_lang_t, coo_lang, coo_fix_t, coo_fix, coo_third_t, coo_third, coo_keep_t, coo_keep,
coo_decl_t, coo_decl, coo_check_t, coo_check, roo_more, rm_dm_t, rm_dm, rm_cum_t, rm_cum, rm_min_t, rm_min, svc_lead,
svc_label, svc_all, sv_q, sv_a, sv_d, sq_setup, sq_remote, sq_visit, sq_staff, sv_yes, sv_no, sv_tech, sv_visa, sv_cond,
sv_own100, sv_ownpct, sv_see_below, mob_cat, mob_who, mob_stay, svc_new, sn_1, sn_3, sn_4, sn_5, svc_new_src, svc_how,
sh_1_t, sh_1, sh_2_t, sh_2, sh_3_t, sh_3, sh_5_t, sh_5, sh_6_t, sh_6, sh_7_t, top_lead, about_rates, about_rates_text,
about_hs_src, pr_all, tagline, goods_placeholder, duty_on, th_hs, th_cat, normal_duty, glide, glide_note, cat_X,
about_sources_text, about_limits_text.
svc: fishing-nets note, plastic-bags note, Annex 3B note.

Notes on entries I checked but did not change:
- coo_check: 15, 30 and 90 days are matched to authenticity, document copies and origin doubts. Correct.
- coo_when: 5 working days after the export date. Correct.
- rm_dm: the textiles weight-or-FOB condition is kept.
- coo_third: the L1 added "write it in English". This fits coo_lang (the certificate is in English) and keeps the English
  in brackets as DELTA rule 4 requires.
- svc_new_src adds "(PIB)" after the Bureau's name. This is harmless and the abbreviation is widely used.
- sv_no, sv_tech and sh_3_t use ಬದ್ಧತೆ ಇಲ್ಲ (the glossary term for Unbound). sv_yes and sh_2_t are identical. sh_2 glosses "None"
  with the glossary term ಯಾವುದೇ ನಿರ್ಬಂಧವಿಲ್ಲ (brief rule 5).
- Short labels (buttons, table headers, status words) are short.
