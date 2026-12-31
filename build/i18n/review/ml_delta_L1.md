# Malayalam (ml): delta of 24 December 2026, level 1 draft

Entries translated and merged into `ml.json`: **143** (139 `ui` entries: 128 new, 11 changed; 4 `svc` entries).
No other entry was changed. `check_translations.py ml` result: **0 problems** (full file).

## Fixed phrases used
- Old Rate (Pre-CEPA) = പഴയ നിരക്ക് (CEPA-ക്ക് മുമ്പ്); New Rate (Post-CEPA) = പുതിയ നിരക്ക് (CEPA-ക്ക് ശേഷം).
  Used word for word wherever these occur (normal_duty, new_rate, new_rate_on, glide, roo_lead, roo_s3, cat_X,
  about_rates_text, about_limits_text). The heading about_rates is "പഴയ നിരക്കും പുതിയ നിരക്കും".
  നിരക്ക് was chosen because the file already uses it for "rate" (MFN നിരക്ക്).
- Issuing authority = സർട്ടിഫിക്കറ്റ് നൽകുന്ന അതോറിറ്റി (coo_issue_om, coo_check, svc note on 1803 to 1806).
- Glossary terms used: റൂൾസ് ഓഫ് ഒറിജിൻ, സർട്ടിഫിക്കറ്റ് ഓഫ് ഒറിജിൻ, പൂർണ്ണമായും ലഭിച്ചത്, മൂല്യവർദ്ധന,
  ഒറിജിനേറ്റിംഗ് / ഒറിജിനേറ്റിംഗ് അല്ലാത്ത, ഇംപോർട്ട് ഡിക്ലറേഷൻ, കാറ്റഗറി, CEPA-ക്ക് പുറത്ത്, ഇൻട്രാ-കോർപ്പറേറ്റ് ട്രാൻസ്ഫറി,
  കോൺട്രാക്ച്വൽ സർവീസ് സപ്ലയർ, കയറ്റുമതിക്കാരൻ / ഇറക്കുമതിക്കാരൻ.

## Terms I was unsure of (for the native customs reviewer)
1. "Not promised" (sv_no, sv_tech, sh_3_t): used the glossary term for Unbound, പ്രതിബദ്ധതയില്ല, so it matches the rest of the
   file. A plainer option is ഉറപ്പ് നൽകിയിട്ടില്ല. "Yes, no extra limits" = അതെ, അധിക പരിമിതികളില്ല (glossary None = പരിമിതിയില്ല).
2. നിരക്ക് vs the loanword റേറ്റ് for "Rate": Malayali traders often say റേറ്റ് when speaking. I kept നിരക്ക് to match the file.
3. "Melt and pour": മെൽറ്റ് ആൻഡ് പോർ (Melt and pour), explained as ഉരുക്കി വാർത്തത്.
4. "Oman's normal duty" in the banana svc note: kept the existing സാധാരണ ഡ്യൂട്ടി, because the source says "normal duty"
   and not "Old Rate". The reviewer may want to change it to the Old Rate phrase so it reads the same as the screens.
5. "finished product" = അന്തിമ ഉൽപ്പന്നം; "born and raised" = ജനിച്ചു വളർന്നത്; "S. No." = ക്രമ നം.
6. "Same treatment as local firms" (sh_4_t) = പ്രാദേശിക സ്ഥാപനങ്ങൾക്കു തുല്യമായ പരിഗണന. The L3 log removed പരിഗണന as a
   literal word for "treatment" (CEPA status). Here it means "treated equally", where തുല്യ പരിഗണന is idiomatic, but please confirm.
7. Month names and "1 June" were left in Latin script, as the existing file does (svc_new_src: December 2025 – January 2026).
   "third-party invoicing" = തേർഡ്-പാർട്ടി ഇൻവോയ്സിംഗ് (third-party invoicing).
