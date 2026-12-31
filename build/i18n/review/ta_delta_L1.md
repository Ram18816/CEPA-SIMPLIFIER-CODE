# Tamil (ta): 24 December delta, Level 1 draft

Source: build/i18n/_delta_dec24.json. Merged into build/i18n/ta.json; no other entry changed.

- Entries translated: 143 (139 "ui": 128 new and 11 changed, plus 4 "svc").
- Automatic check (`python3 build/i18n/check_translations.py ta`): 0 problems on the full file. Before the merge it
  reported 139: 128 new ui keys missing, 4 svc missing, 7 old values of the changed keys.

## Agreed phrases used
- Old Rate (Pre-CEPA) = "பழைய ரேட் (CEPA-க்கு முன்)"; New Rate (Post-CEPA) = "புதிய ரேட் (CEPA-க்குப் பின்)". Each is
  written exactly the same way in every entry, with no case suffix attached: normal_duty, new_rate, new_rate_on, glide,
  roo_lead, roo_s3, cat_X, about_rates_text, about_limits_text. In cat_X and about_limits_text the English says only
  "Old Rate", but the full phrase is used there too so it reads the same everywhere.
- The glossary terms are used throughout: HS குறியீடு, டேரிஃப் லைன், முழுமையாகப் பெறப்பட்டது, பிறப்பிடத் தகுதி இல்லாத,
  மதிப்புக் கூட்டல், பிறப்பிடச் சான்றிதழ், இறக்குமதி அறிவிப்பு (பில் ஆஃப் என்ட்ரி), வரம்பு இல்லை (None),
  உறுதிமொழி இல்லை (Unbound), நிறுவனத்துக்குள் இடமாற்றம் பெறுவோர், ஒப்பந்த சேவை வழங்குநர், வெளிநாட்டுப் பங்கு,
  தோராயமானவை, ஓமன் சுங்கத்துறை, ஆன்டி-டம்பிங் டியூட்டி, அட்டவணை, வகை, சலுகை.

## Terms I was unsure of (for review)
1. "Rate" = "ரேட்" (the loanword used in everyday trade talk, already used in in_TRQ "டேரிஃப் ரேட் கோட்டா"). The
   older entries use the formal "விகிதம்" (about_phase, footer, a_est), so there is a small mix in the file. I did not
   change those older entries because the instructions do not allow it.
2. After the merge, no ui entry uses "சாதாரண டியூட்டி" (normal duty) any more. The only place left is the svc banana
   note (see item 8).
3. sh_4_t "Same treatment as local firms": I used the plain wording "உள்ளூர் நிறுவனங்களுக்குச் சமமான நடத்துமுறை"
   rather than the glossary's legal term "தேசிய நடத்துமுறை (national treatment)", because the English avoids the
   legal term on purpose.
4. coo_third: "மூன்றாம் தரப்பு இன்வாய்சிங் (third-party invoicing)". The certificate itself is in English, so the
   exporter writes the English words in box 7. A reviewer should check that this is clear.
5. "Melt and pour" (roo_codes_text) is kept in English with "(உருக்கி வார்த்தல்)", because it is the label of a
   rule code. pr_melt uses "உருக்கி வார்க்கப்பட வேண்டும்".
6. "heading / sub-heading" = "தலைப்பு (heading) / துணைத் தலைப்பு (sub-heading)", matching f8. Brokers may simply say
   "ஹெடிங்".
7. "Issuing authority" = "சான்றிதழ் வழங்கும் அமைப்பு"; "Records" = "பதிவேடுகள்"; "balance-of-payments crisis" =
   "பேலன்ஸ் ஆஃப் பேமென்ட்ஸ் (balance-of-payments) நெருக்கடி"; "S. No." = "வ. எண்".
8. In the svc banana note, "Oman's normal duty" is kept as "சாதாரண டியூட்டி" to match the English and the other
   svc texts. Under the new wording this is the Old Rate.
