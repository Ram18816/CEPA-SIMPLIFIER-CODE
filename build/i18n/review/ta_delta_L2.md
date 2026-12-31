# Tamil (ta): 24 December delta, Level 2 independent review

Scope: the entries in build/i18n/_delta_dec24.json as they stand in build/i18n/ta.json.

- Entries checked: 143 (139 "ui" + 4 "svc"). Each was back-translated into English and compared with the source for meaning,
  conditions, numbers, days, legal sense, glossary terms (review/ta_glossary.json) and placeholders.
- Entries changed: 6.
- Automatic check after the edit (`python3 build/i18n/check_translations.py ta`): 0 problems.

## Changes

| Section | Key | Before | After | Reason |
|---|---|---|---|---|
| ui | coo_third | அனுமதிக்கப்படும். பெட்டி 7-ல் மூன்றாம் தரப்பு இன்வாய்சிங் (third-party invoicing) என்றும், இன்வாய்ஸ் வழங்கும் நிறுவனத்தின் விவரங்களையும் எழுதவும். | அனுமதிக்கப்படும். பெட்டி 7-ல் "third-party invoicing" (மூன்றாம் தரப்பு இன்வாய்சிங்) என்று ஆங்கிலத்தில் எழுதி, இன்வாய்ஸ் வழங்கும் நிறுவனத்தின் விவரங்களையும் குறிப்பிடவும். | L1 question 4: the certificate is filled in English, so the reader must see that the exact English words "third-party invoicing" go in box 7; Tamil gloss in brackets. |
| ui | coo_keep | பிறப்பிட ஆவணங்களை (செலவுக் கணக்குகள், bill of materials, இன்வாய்ஸ்கள்) குறைந்தது 5 ஆண்டுகள் பாதுகாக்கவும். | பிறப்பிட ஆவணங்களை (செலவுக் கணக்குகள், பில் ஆஃப் மெட்டீரியல்ஸ், இன்வாய்ஸ்கள்) குறைந்தது 5 ஆண்டுகள் பாதுகாக்கவும். | "bill of materials" was left in Latin letters; brief prefers the loanword in Tamil script. |
| ui | coo_check | சான்றிதழைச் சரிபார்க்குமாறு சுங்கத்துறை வழங்கும் அமைப்பிடம் கேட்கலாம்: உண்மைத்தன்மை குறித்து 15 நாட்களுக்குள், ஆவண நகல்களுக்கு 30 நாட்களுக்குள், பிறப்பிடம் குறித்த சந்தேகங்களுக்கு 90 நாட்களுக்குள் பதில் அளிக்க வேண்டும். | சான்றிதழைச் சரிபார்க்குமாறு, அதை வழங்கிய அமைப்பிடம் சுங்கத்துறை கேட்கலாம்: உண்மைத்தன்மை குறித்து 15 நாட்களுக்குள், ஆவண நகல்களுக்கு 30 நாட்களுக்குள், பிறப்பிடம் குறித்த சந்தேகங்களுக்கு 90 நாட்களுக்குள் பதில் அளிக்க வேண்டும். | "சுங்கத்துறை வழங்கும் அமைப்பிடம்" could be read as "the body that customs issues/provides"; now clearly "the body that issued it", and customs is the one asking. |
| ui | sh_5 | லைசென்ஸ் வழங்குதல் நியாயமாகவும், பாரபட்சமின்றியும், முறையாகவும் இருக்க வேண்டும். ஒருவர் மற்றவரின் பட்டங்கள், அனுபவம் மற்றும் லைசென்ஸ்களை அங்கீகரிப்பது குறித்து இரு நாடுகளும் பரிசீலிக்கும். | லைசென்ஸ் வழங்குதல் நேர்மையாகவும், பாரபட்சமின்றியும், நியாயமாகவும் இருக்க வேண்டும். ஒருவர் மற்றவரின் பட்டங்கள், அனுபவம் மற்றும் லைசென்ஸ்களை அங்கீகரிப்பது குறித்து இரு நாடுகளும் பரிசீலிக்கும். | "reasonable" was rendered "முறையாக" (properly); now fair = நேர்மையாக, objective = பாரபட்சமின்றி, reasonable = நியாயமாக. |
| ui | about_sources_text | ஓமன் சுங்க டேரிஃப் 2026; CEPA Chapters 3 மற்றும் 8, Annexes 2A, 2B, 3B, 8A, 8B மற்றும் 8C; இந்தியாவின் முதல் 100 ஏற்றுமதி புள்ளிவிவரங்கள்; Notification No. 48/2026-Customs (N.T.); பத்திரிகை தகவல் அலுவலகம் (PIB) மற்றும் வர்த்தக மற்றும் தொழில் அமைச்சக வெளியீடுகள். | ஓமன் சுங்க டேரிஃப் 2026; CEPA அத்தியாயங்கள் 3 மற்றும் 8, Annexes 2A, 2B, 3B, 8A, 8B மற்றும் 8C; இந்தியாவின் முதல் 100 ஏற்றுமதிப் பொருட்களின் புள்ளிவிவரங்கள்; Notification No. 48/2026-Customs (N.T.); பத்திரிகை தகவல் அலுவலகம் (PIB) மற்றும் வர்த்தக மற்றும் தொழில் அமைச்சக வெளியீடுகள். | "முதல் 100 ஏற்றுமதி புள்ளிவிவரங்கள்" read as "the first 100 export statistics"; now "statistics of India's top 100 export products". "Chapters" put in Tamil (அத்தியாயங்கள்) for plain reading; Annex numbers kept. |
| svc | Both sources exclude bananas from CEPA (Oman Customs X; Anne… | இரண்டு ஆதாரங்களும் வாழைப்பழத்தை CEPA-விலிருந்து விலக்குகின்றன (ஓமன் சுங்கத்துறை X; Annex 2B விலக்கப்பட்டது): CEPA சலுகை இல்லை, ஓமனின் சாதாரண டியூட்டி பொருந்தும். | இரண்டு ஆதாரங்களும் வாழைப்பழத்தை CEPA-விலிருந்து விலக்குகின்றன (ஓமன் சுங்கத்துறை X; Annex 2B விலக்கப்பட்டது): CEPA சலுகை இல்லை, ஓமனின் பழைய ரேட் (CEPA-க்கு முன்) பொருந்தும். | "normal duty" here means the pre-CEPA duty; now uses the screen term பழைய ரேட் (CEPA-க்கு முன்), written exactly as in normal_duty (L1 question 8). |

## Old Rate / New Rate consistency
"பழைய ரேட் (CEPA-க்கு முன்)" and "புதிய ரேட் (CEPA-க்குப் பின்)" are written identically, with no case suffix inside the phrase, in
normal_duty, new_rate, new_rate_on, glide, roo_lead, roo_s3, cat_X, about_rates_text, about_limits_text and (after this review)
the svc banana note. about_rates "பழைய மற்றும் புதிய ரேட்டுகள்" is a plural heading and matches.

## L1 open questions: decisions
1. "ரேட்" vs "விகிதம்": keep "ரேட்" in all new entries; it is the everyday trade word and matches the screen labels. The older
   entries that use "விகிதம்" (about_phase, footer, a_est) are outside this delta and were not changed; suggest aligning them in
   the next full review.
2. No ui delta entry uses "சாதாரண டியூட்டி" now. Outside the delta, ui mod_EXC still reads "சாதாரண (MFN) டியூட்டி"; not in
   scope, left unchanged; flag for the next full review.
3. sh_4_t: plain wording "உள்ளூர் நிறுவனங்களுக்குச் சமமான நடத்துமுறை" accepted; the English avoids the legal term on purpose and
   it uses the glossary word நடத்துமுறை.
4. coo_third: changed (see table) so the English words to write in box 7 are explicit.
5. "Melt and pour (உருக்கி வார்த்தல்)" accepted: it is a rule-code label; pr_melt in Tamil is correct.
6. "தலைப்பு (heading) / துணைத் தலைப்பு (sub-heading)" accepted: matches f8 and the bracketed English covers brokers who say "ஹெடிங்".
7. "சான்றிதழ் வழங்கும் அமைப்பு", "பதிவேடுகள்", "பேலன்ஸ் ஆஃப் பேமென்ட்ஸ் (balance-of-payments) நெருக்கடி", "வ. எண்": all accepted.
8. svc banana note: changed to the Old Rate term (see table).

## Checked, no change needed (notable points)
- Numbers and periods verified: 5 working days, 12 months (late issue and validity), 5 years, 15/30/90 days, 10% (FOB/weight),
  127 sub-sectors, 100%, 50% (from 20%), 2 + 2 years (from 90 days), 5 points (35% vs 40%), Chapter 71, 1 June 2026, 1803 to 1806.
- Conditions kept: transit only under customs control with only unloading/reloading/preservation; self-declaration only once both
  countries agree; textiles "under 10%" vs general "no more than 10%"; import approval before CEPA 0% for fishing nets; only
  shopping and waste bags prohibited.
- None = "வரம்பு இல்லை" / Unbound = "உறுதிமொழி இல்லை" used consistently (sv_yes, sv_no, sv_tech, sh_2, sh_3).
- sv_see_below quotes "யார் பயணிக்கலாம்", which matches the a_people heading.
- Short labels (clear_btn, th_*, mob_*, sv_a, va_ok, va_no, duty_on) remain short.
