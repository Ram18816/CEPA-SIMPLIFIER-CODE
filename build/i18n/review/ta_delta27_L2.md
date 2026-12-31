# Tamil (ta): 27 December delta (services wording with country names), Level 2 independent review

Scope: the entries in build/i18n/_delta_dec27.json (21 "ui" keys, 12 "svc" texts) as they stand in build/i18n/ta.json.

- Entries checked: 33. Each was back-translated into English and compared with the source. I checked that India and Oman
  are named, that the direction is right (_oman = Indian businesses/staff going to Oman; _india = Omani businesses/staff
  going to India; sq_visit_oman = clients from Oman come to India), the case forms of the country names, the glossary
  terms (review/ta_glossary.json), and that sv_see_below_* quote who_travel_* exactly.
- Entries changed: 5.
- No "there", "that country" (அந்த நாடு), "home country" or "your country" is left. "நீங்கள் செல்லும் நாடு" in sh_1 to sh_3
  renders "the country you are going to", and sh_2/sh_3 add "(ஓமன் அல்லது இந்தியா)" as the English does. Accepted
  (L1 question 5).
- sv_see_below_oman/india quote "யார் ஓமனுக்குப் பயணிக்கலாம்" / "யார் இந்தியாவுக்குப் பயணிக்கலாம்" exactly as
  who_travel_oman/india. Correct.
- sh_4 "குறைவாக நடத்தப்படாது" kept: the same wording was accepted in the earlier reviewed version.
- L1 questions 1, 2 and 4 accepted as written. Question 3 was fixed (see below).
- No "_old_svc_hint" key remains. Automatic check (`python3 build/i18n/check_translations.py ta`) after the edit: 0 problems.

## Changes

| Section | Key | Before | After | Reason |
|---|---|---|---|---|
| ui | sq_remote_oman | இந்தியாவிலிருந்தே ஓமன் வாடிக்கையாளர்களுக்குச் சேவை (ஆன்லைன், ஃபோன், இமெயில்) | இந்தியாவிலிருந்தே ஓமனில் உள்ள வாடிக்கையாளர்களுக்குச் சேவை (ஆன்லைன், ஃபோன், இமெயில்) | "ஓமன் வாடிக்கையாளர்கள்" means "Omani clients" (nationality). The source says "clients in Oman" (place), which is what cross-border supply is about. |
| ui | sq_remote_india | ஓமனிலிருந்தே இந்திய வாடிக்கையாளர்களுக்குச் சேவை (ஆன்லைன், ஃபோன், இமெயில்) | ஓமனிலிருந்தே இந்தியாவில் உள்ள வாடிக்கையாளர்களுக்குச் சேவை (ஆன்லைன், ஃபோன், இமெயில்) | Same as above: "clients in India", not "Indian clients". |
| svc | Indian business people, not based in Oman, visiting Oman… | ஓமனில் வசிக்காத இந்திய வணிகர்கள், வணிகப் பேச்சுவார்த்தைகளுக்காக அல்லது ஓமனில் வணிகம் அமைப்பதற்கான ஆயத்தப் பணிக்காக ஓமனுக்கு வருகை தருதல் (பொதுமக்களுக்கு நேரடி விற்பனை இல்லை). | வணிகப் பேச்சுவார்த்தைகளுக்காக அல்லது ஓமனில் வணிகம் அமைப்பதற்கான ஆயத்தப் பணிக்காக ஓமனுக்கு வருகை தரும், ஓமனில் வசிக்காத இந்திய வணிகர்கள் (பொதுமக்களுக்கு நேரடி விற்பனை இல்லை). | Grammar: the subject noun plus the verbal noun "வருகை தருதல்" did not fit together. Now it is a noun phrase like the source ("Indian business people … visiting Oman"), and matches the other category texts. |
| svc | Managers, executives and specialists moved from an Indian company… | …; ஓமன் அலுவலகத்தின் பணியாளர்களில் 50% வரை மட்டும், ஓமன் தொழிலாளர் சட்டங்களுக்கு உட்பட்டு. | …; ஓமனில் உள்ள அந்தக் கிளை அல்லது நிறுவனத்தின் பணியாளர்களில் 50% வரை மட்டும், ஓமன் தொழிலாளர் சட்டங்களுக்கு உட்பட்டு. | L1 question 3: "the Oman unit" means the branch or company in Oman, not only an office. Now it refers back to the "branch or company" in the first half. |
| svc | Unbound (non-life: freight insurance can be bought from insurers outside India…) | …ஒப்பந்தம் கூறுவதுபடி, … | …ஒப்பந்தம் கூறுவதன்படி, … | Grammar: "கூறுவதுபடி" is not correct; the correct form is "கூறுவதன்படி" ("as the contract says"). |
