# Tamil (ta): 27 December delta (services wording with country names), Level 1 draft

Source: build/i18n/_delta_dec27.json. Merged into build/i18n/ta.json; no other entry changed. The "_old_svc_hint"
key has been deleted.

- Entries translated: 33 (21 "ui": 14 new _oman/_india keys and 7 rewritten sh_ entries, plus 12 "svc").
- Automatic check (`python3 build/i18n/check_translations.py ta`): 0 problems. Before the merge it reported 26
  (14 ui keys and 12 svc texts missing).

## How the countries are written
- Tamil case forms used: ஓமனில் / இந்தியாவில் (in), ஓமனிலிருந்து / இந்தியாவிலிருந்து (from), ஓமனுக்கு / இந்தியாவுக்கு
  (to), ஓமனின் / இந்தியாவின் (Oman's / India's), இந்தியாவுக்கும் ஓமனுக்கும் இடையே (between India and Oman),
  இந்தியாவும் ஓமனும் (India and Oman, as subject). Omani = ஓமன் (adjective), as in the existing svc_title_india.
- Direction checked against the English: _oman = Indian businesses/staff going to Oman, _india = Omani
  businesses/staff going to India; sq_visit_oman = "ஓமனிலிருந்து வாடிக்கையாளர்கள் சேவைக்காக இந்தியாவுக்கு வருதல்".
- No "there", "that country", "home country" or "your country" is left in these entries. In sh_1/sh_2/sh_3 the
  English "the country you are going to" is kept as "நீங்கள் செல்லும் நாடு", with "(ஓமன் அல்லது இந்தியா)" where
  the English has it; the old "அந்த நாடு" and "உள்ளூர் சட்டம்" are gone ("அதன் சொந்த இன்றைய சட்டம்").
- sv_see_below_* quote who_travel_oman / who_travel_india exactly ("யார் ஓமனுக்குப் பயணிக்கலாம்",
  "யார் இந்தியாவுக்குப் பயணிக்கலாம்").
- sv_no_*: "Not promised" = "உறுதிமொழி இல்லை", the same as sv_tech and sh_3_t.
- sq_* headers are kept short, as verbal nouns (…அமைத்தல், …வருதல், …அனுப்புதல்).
- The terms from the old reviewed translations are reused: வணிகப் பேச்சுவார்த்தைகள், ஆயத்தப் பணி, நேரடி விற்பனை இல்லை,
  ஓமன் தொழிலாளர் சட்டங்கள், கிளை / துணை நிறுவனம் / இணை நிறுவனம், இடமாற்றம் செய்யப்படும், தொழில்முறை இழப்பீட்டுக்
  காப்பீடு, பிரதிநிதி அலுவலகம், 50 ஆண்டு புதுப்பிக்கத்தக்க குத்தகை, ஆயுள் அல்லாதது, சரக்குக் காப்பீடு, உறுதிமொழி இல்லை.

## Terms I was unsure of (for review)
1. "contract workers" (svc, India's list…): written as "ஒப்பந்தப் பணியாளர்கள் (ஒப்பந்த சேவை வழங்குநர்)". This keeps
   the glossary term for contractual service supplier next to the plain word.
2. "property" (svc, Oman property rule): written as "சொத்து (ரியல் எஸ்டேட்)", keeping the old loanword in brackets.
3. "the Oman unit's staff" (svc, managers moved to Oman): written as "ஓமன் அலுவலகத்தின் பணியாளர்கள்". This follows
   the old translation's "ஓமன் அலுவலகம", but "unit" here also covers a company, not only an office.
4. "Sectors where India lets Omani companies set up in India": written as "…இந்தியாவில் நிறுவனம் அமைக்க…". "Mode 3
   (வணிக இருப்பு)" is dropped because the new English drops it.
5. "the country you are going to" (sh_1–sh_3): written as "நீங்கள் செல்லும் நாடு". This is a direct rendering, not
   "அந்த நாடு", but a reviewer should confirm it does not read as the banned "that country".
