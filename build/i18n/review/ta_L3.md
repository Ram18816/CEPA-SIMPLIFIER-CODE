# Tamil (ta) review level 3: business wording and consistency

Entries checked: 678 (ui 189, roo_kb 9, chapters 97, svc 281, products 102).
Entries changed: 56.

## Glossary (also in review/ta_glossary.json)

| English | Tamil |
|---|---|
| duty | டியூட்டி |
| customs duty | கஸ்டம்ஸ் டியூட்டி (சுங்க வரி) |
| tariff | டேரிஃப் |
| tariff line | டேரிஃப் லைன் |
| HS code | HS குறியீடு |
| category | வகை |
| phased out | படிப்படியாக நீக்கம் |
| eliminated | நீக்கப்பட்டது (டியூட்டி நீக்கம்) |
| excluded | விலக்கப்பட்டது |
| rule of origin | பிறப்பிட விதி |
| certificate of origin | பிறப்பிடச் சான்றிதழ் (Certificate of Origin) |
| originating / non-originating | பிறப்பிடத் தகுதியுள்ள / பிறப்பிடத் தகுதி இல்லாத |
| wholly obtained | முழுமையாகப் பெறப்பட்டது |
| import declaration | இறக்குமதி அறிவிப்பு (பில் ஆஃப் என்ட்ரி) |
| value addition | மதிப்புக் கூட்டல் |
| market access | சந்தை அணுகல் |
| national treatment | தேசிய நடத்துமுறை (national treatment) |
| None | வரம்பு இல்லை |
| Unbound | உறுதிமொழி இல்லை |
| mode of supply | சேவை வழங்கல் முறை (Mode 1-4) |
| commercial presence | வணிக இருப்பு (commercial presence) |
| foreign equity | வெளிநாட்டுப் பங்கு |
| foreign investment | வெளிநாட்டு முதலீடு |
| business visitor | வணிகப் பயணி (business visitor) |
| intra-corporate transferee | நிறுவனத்துக்குள் இடமாற்றம் பெறுவோர் |
| contractual service supplier | ஒப்பந்த சேவை வழங்குநர் |
| independent professional | சுயாதீன நிபுணர் (independent professional) |
| horizontal commitments | பொதுப் பிரிவு (horizontal section) உறுதிமொழிகள் |
| exporter | ஏற்றுமதியாளர் |
| importer | இறக்குமதியாளர் |
| estimate | தோராயம் (தோராயமானவை) |
| Oman Customs | ஓமன் சுங்கத்துறை |
| anti-dumping duty | ஆன்டி-டம்பிங் டியூட்டி |
| schedule | அட்டவணை |
| preference | சலுகை |

Notes: HS குறியீடு kept rather than "HS கோடு" because the accusative "கோடை" also reads as "summer". "Treatment" on goods screens is rendered டியூட்டி முறை (duty treatment); தேசிய நடத்துமுறை is kept only for national treatment in services. "Excludes …" notes in services (scope exclusions) keep அடங்காது / விலக்கப்பட்டுள்ளன, which is a different sense from tariff category X.

## Changes

| Section | Key / English | Before | After | Reason |
|---|---|---|---|---|
| ui | tab_goods | பொருட்கள் வரி | பொருட்கள் டேரிஃப் | tariff = டேரிஃப் (glossary); "வரி" reads as tax |
| ui | chip_ghee | நெய் சேர்க்கப்பட்டுள்ளதா, 2029-ல் டியூட்டி எவ்வளவு? | நெய்க்கு CEPA சலுகை உண்டா, 2029-ல் டியூட்டி எவ்வளவு? | "சேர்க்கப்பட்டுள்ளதா" reads as "is ghee added (as ingredient)?"; meaning is "is ghee covered" |
| ui | matching_lines | பொருந்தும் டேரிஃப் வரிசைகள் | பொருந்தும் டேரிஃப் லைன்கள் | Tariff line: customs usage is "டேரிஃப் லைன்"; "வரிசை" alone just means a row |
| ui | goods_title_oman | ஓமனுக்குள் இந்தியப் பொருட்கள் | ஓமனுக்குச் செல்லும் இந்தியப் பொருட்கள் | "ஓமனுக்குள் இந்தியப் பொருட்கள்" is word-for-word; natural phrasing |
| ui | goods_title_india | இந்தியாவுக்குள் ஓமன் பொருட்கள் | இந்தியாவுக்கு வரும் ஓமன் பொருட்கள் | Natural phrasing (was word-for-word "into India") |
| ui | st_reduced | குறைப்பு / படிப்படியாக | படிப்படியாகக் குறைப்பு | "குறைப்பு / படிப்படியாக" was a fragment; short badge meaning reduced in stages |
| ui | d_treatment | CEPA நடத்துமுறை | CEPA டியூட்டி முறை | Goods panel: "treatment" here is the duty treatment; நடத்துமுறை is unnatural for traders (kept for national treatment in services) |
| ui | d_crosscheck | குறுக்குச் சரிபார்ப்பு | கிராஸ்-செக் | Brokers say "கிராஸ்-செக்"; "குறுக்குச் சரிபார்ப்பு" is a literal coinage |
| ui | glide_na | இந்த வரிசையின் டியூட்டி ஒரே சதவீதமாக இல்லை; அட்டவணையைப் பார்க்கவும். | இந்த டேரிஃப் லைனின் டியூட்டி ஒரே சதவீதமாக இல்லை; அட்டவணையைப் பார்க்கவும். | Tariff line: customs usage is "டேரிஃப் லைன்"; "வரிசை" alone just means a row |
| ui | other_india | HS {code}-ல் ஓமன் பொருட்களுக்கு இந்தியாவின் நடத்துமுறை | HS {code}: ஓமன் பொருட்களுக்கு இந்தியாவின் டியூட்டி முறை | Goods panel: "treatment" here is the duty treatment; நடத்துமுறை is unnatural for traders (kept for national treatment in services) |
| ui | other_oman | HS {code}-ல் இந்தியப் பொருட்களுக்கு ஓமனின் நடத்துமுறை | HS {code}: இந்தியப் பொருட்களுக்கு ஓமனின் டியூட்டி முறை | Goods panel: "treatment" here is the duty treatment; நடத்துமுறை is unnatural for traders (kept for national treatment in services) |
| ui | f2 | Build-down முறை: (FOB − பிறப்பிடம் அல்லாத மூலப்பொருட்கள்) ÷ FOB × 100. Build-up … | Build-down முறை: (FOB − பிறப்பிடத் தகுதி இல்லாத மூலப்பொருட்கள்) ÷ FOB × 100. Bui… | originating / non-originating = பிறப்பிடத் தகுதியுள்ள / தகுதி இல்லாத (clearer than literal "பிறப்பிடம் அல்லாத"); accountants say "ஓவர்ஹெட்" and "உழைப்புச் செலவு" (labour cost) |
| ui | f3 | டேரிஃப்-மாற்ற விதியைப் பூர்த்தி செய்யாத பிறப்பிடம் அல்லாத உள்ளீடுகள் FOB மதிப்பி… | டேரிஃப்-மாற்ற விதியைப் பூர்த்தி செய்யாத பிறப்பிடத் தகுதி இல்லாத உள்ளீடுகள் FOB ம… | originating / non-originating = பிறப்பிடத் தகுதியுள்ள / தகுதி இல்லாத (clearer than literal "பிறப்பிடம் அல்லாத") |
| ui | f4_t | தனியாகப் போதாதவை | இவை மட்டும் போதாது | "தனியாகப் போதாதவை" is stilted; natural short heading |
| ui | f5 | மற்ற நாட்டில் பிறப்பிடம் கொண்ட உள்ளீடுகள் பிறப்பிடப் பொருளாகவே கணக்கிடப்படும். | மற்ற நாட்டின் பிறப்பிடத் தகுதியுள்ள உள்ளீடுகளும் பிறப்பிடத் தகுதியுள்ளவையாகவே கண… | originating / non-originating = பிறப்பிடத் தகுதியுள்ள / தகுதி இல்லாத (clearer than literal "பிறப்பிடம் அல்லாத") |
| ui | f6_t | கப்பல் போக்குவரத்து | ஷிப்பிங் | Heading is about consignment, not "shipping transport"; trade word ஷிப்பிங் |
| ui | f6 | நேரடி அனுப்புதல்; மூன்றாம் நாடு வழியாகச் செல்வது சுங்கக் கட்டுப்பாட்டின் கீழ் மட… | நேரடி ஷிப்மென்ட் (direct consignment); மூன்றாம் நாடு வழியாக டிரான்சிட் சுங்கக் க… | "நேரடி அனுப்புதல்" literal; trade words ஷிப்மென்ட், டிரான்சிட் |
| ui | f7 | ஆங்கிலத்தில், காகிதம் அல்லது QR குறியீட்டுடன் மின்னணு வடிவில்; 12 மாதங்கள் செல்ல… | ஆங்கிலத்தில், காகிதம் அல்லது QR குறியீட்டுடன் மின்னணு வடிவில்; 12 மாதங்கள் செல்ல… | Import declaration = Bill of Entry in broker usage; added for clarity |
| ui | review | மறுபரிசீலனை | சரிபார்க்கவும் | Status means "needs review"; "மறுபரிசீலனை" reads as reconsideration (of a decision) |
| ui | ad_some | சில வரிசைகளுக்கு ஆன்டி-டம்பிங் டியூட்டி பொருந்தும் | சில டேரிஃப் லைன்களுக்கு ஆன்டி-டம்பிங் டியூட்டி பொருந்தும் | Tariff line: customs usage is "டேரிஃப் லைன்"; "வரிசை" alone just means a row |
| ui | about_phase | 2030-க்குள் (வகை B) அல்லது 2035-க்குள் (வகை C) 0%-ஆகக் குறையும்; இடைப்பட்ட ஆண்டு… | 2030-க்குள் (வகை B) அல்லது 2035-க்குள் (வகை C) 0%-ஆகக் குறையும்; இடைப்பட்ட ஆண்டு… | "மதிப்பீடு" also means customs assessment/valuation; estimate = தோராயம் |
| ui | xls | முழு Excel கோப்பைப் பதிவிறக்கு | முழு Excel பதிவிறக்கம் | Shorter for a button |
| ui | a_mixed | HS {code}-ன் கீழ் உள்ள வரிசைகள் வெவ்வேறு வகைகளில் உள்ளன; சரியான 12-இலக்கக் குறிய… | HS {code}-ன் கீழ் உள்ள டேரிஃப் லைன்கள் வெவ்வேறு வகைகளில் உள்ளன; சரியான 12-இலக்கக… | Tariff line: customs usage is "டேரிஃப் லைன்"; "வரிசை" alone just means a row |
| ui | a_est | படிப்படியான விகிதங்கள் மதிப்பீடுகள். | படிப்படியான விகிதங்கள் தோராயமானவை. | "மதிப்பீடு" also means customs assessment/valuation; estimate = தோராயம் |
| ui | a_svc_note | சேவை உறுதிமொழிகள் குறைந்தபட்சத் திறப்பை நிர்ணயிக்கின்றன; உரிமம் மற்றும் உள்ளூர் … | சேவை உறுதிமொழிகள் குறைந்தபட்ச சந்தை அணுகலை உறுதிசெய்கின்றன; லைசென்ஸ் மற்றும் உள்… | "குறைந்தபட்சத் திறப்பு" literal; professionals say "லைசென்ஸ்" |
| ui | in_TRQ | டேரிஃப் விகித ஒதுக்கீடு (TRQ) | டேரிஃப் ரேட் கோட்டா (TRQ) | Trade usage is "கோட்டா"; "விகித ஒதுக்கீடு" is a literal coinage |
| ui | mod_TEP | {n} ஆண்டுகளில் டியூட்டி படிப்படியாக 0% | {n} ஆண்டுகளில் டியூட்டி படிப்படியாக 0%-ஆகக் குறையும் | Sentence lacked a verb |
| ui | mod_TEPM | {m} ஆண்டு காத்திருப்புக்குப் பின், {n} ஆண்டுகளில் டியூட்டி படிப்படியாக 0% | {m} ஆண்டு காத்திருப்புக்குப் பின், {n} ஆண்டுகளில் டியூட்டி படிப்படியாக 0%-ஆகக் க… | Sentence lacked a verb |
| ui | sfx_est | (மதிப்பீடு) | (தோராயம்) | "மதிப்பீடு" also means customs assessment/valuation; estimate = தோராயம் |
| roo_kb | Value addition (Art. 3.3) | Build-down முறை: (FOB − பிறப்பிடம் அல்லாத மூலப்பொருட்களின் மதிப்பு) ÷ FOB × 100.… | Build-down முறை: (FOB − பிறப்பிடத் தகுதி இல்லாத மூலப்பொருட்களின் மதிப்பு) ÷ FOB … | originating / non-originating = பிறப்பிடத் தகுதியுள்ள / தகுதி இல்லாத (clearer than literal "பிறப்பிடம் அல்லாத"); ஓவர்ஹெட் / உழைப்புச் செலவு |
| roo_kb | De minimis (Art. 3.5) | டேரிஃப்-மாற்ற விதியைப் பூர்த்தி செய்யாத பிறப்பிடம் அல்லாத மூலப்பொருட்கள் FOB/Ex-… | டேரிஃப்-மாற்ற விதியைப் பூர்த்தி செய்யாத பிறப்பிடத் தகுதி இல்லாத மூலப்பொருட்கள் F… | originating / non-originating = பிறப்பிடத் தகுதியுள்ள / தகுதி இல்லாத (clearer than literal "பிறப்பிடம் அல்லாத") |
| roo_kb | Bilateral cumulation (Art. 3.7) | மற்ற நாட்டில் (Party) பிறப்பிடம் கொண்ட மூலப்பொருட்கள் பிறப்பிடப் பொருளாகவே கணக்க… | மற்ற நாட்டின் (Party) பிறப்பிடத் தகுதியுள்ள மூலப்பொருட்களும் பிறப்பிடத் தகுதியுள… | originating / non-originating = பிறப்பிடத் தகுதியுள்ள / தகுதி இல்லாத (clearer than literal "பிறப்பிடம் அல்லாத") |
| roo_kb | Certificate of Origin (Art. 3.13-3.14) | CEPA பிறப்பிடச் சான்றிதழ் (Certificate of Origin) ஆங்கிலத்தில் (காகிதம் அல்லது Q… | CEPA பிறப்பிடச் சான்றிதழ் (Certificate of Origin) ஆங்கிலத்தில் (காகிதம் அல்லது Q… | Broker usage: பில் ஆஃப் என்ட்ரி, கமர்ஷியல் இன்வாய்ஸ்; duty = டியூட்டி (glossary) |
| roo_kb | Anti-dumping | CEPA, GCC ஆன்டி-டம்பிங் டியூட்டிகளை நீக்காது. செராமிக் டைல்ஸ் (HS 6907) க்கு இந்… | CEPA, GCC ஆன்டி-டம்பிங் டியூட்டிகளை நீக்காது. செராமிக் டைல்ஸ் (HS 6907)-க்கு இந்… | Case suffix spacing |
| products | rice | அரிசி, அரிசி வகை, நெல் | அரிசி, நெல், ரைஸ், புழுங்கல் அரிசி | "அரிசி வகை" is not a search word; added ரைஸ் and புழுங்கல் அரிசி (parboiled, a major export) |
| products | import | இறக்குமதி, இம்போர்ட், இறக்குமதி வரி | இறக்குமதி, இம்போர்ட், இறக்குமதி வரி, இறக்குமதியாளர் | Added importer (glossary term), matching export entry |
| products | auditing | தணிக்கை, ஆடிட், ஆடிட்டிங் | தணிக்கை, ஆடிட், ஆடிட்டிங், ஆடிட்டர் | Added ஆடிட்டர், the everyday word for a CA/auditor |
| products | milk | பால், பால் பவுடர் | பால், பால் பவுடர், பால் பொருட்கள் | Added dairy products search term |
| svc | Unbound except as in the horizontal section (business visito… | கிடைமட்டப் பிரிவில் (horizontal section) உள்ளதைத் தவிர உறுதிமொழி இல்லை (வணிகப் ப… | பொதுப் பிரிவில் (horizontal section) உள்ளதைத் தவிர உறுதிமொழி இல்லை (வணிகப் பயணிக… | horizontal section: "கிடைமட்டம்" is a geometric literal; schedule term = பொதுப் பிரிவு (all-sector rules), matching UI horiz_* labels; business visitors: "பார்வையாளர்" means spectator/viewer; business visitor = வணிகப் பயணி |
| svc | Unbound except as in the horizontal section (business visito… | கிடைமட்டப் பிரிவில் உள்ளதைத் தவிர உறுதிமொழி இல்லை (வணிகப் பார்வையாளர்கள் / நிறுவ… | பொதுப் பிரிவில் உள்ளதைத் தவிர உறுதிமொழி இல்லை (வணிகப் பயணிகள் / நிறுவனத்துக்குள்… | horizontal section: "கிடைமட்டம்" is a geometric literal; schedule term = பொதுப் பிரிவு (all-sector rules), matching UI horiz_* labels; business visitors: "பார்வையாளர்" means spectator/viewer; business visitor = வணிகப் பயணி |
| svc | Unbound except as in the horizontal section (business visito… | கிடைமட்டப் பிரிவில் உள்ளதைத் தவிர உறுதிமொழி இல்லை (வணிகப் பார்வையாளர்கள் / நிறுவ… | பொதுப் பிரிவில் உள்ளதைத் தவிர உறுதிமொழி இல்லை (வணிகப் பயணிகள் / நிறுவனத்துக்குள்… | horizontal section: "கிடைமட்டம்" is a geometric literal; schedule term = பொதுப் பிரிவு (all-sector rules), matching UI horiz_* labels; business visitors: "பார்வையாளர்" means spectator/viewer; business visitor = வணிகப் பயணி |
| svc | Horizontal section; none for charitable purposes | கிடைமட்டப் பிரிவின்படி; தொண்டு நோக்கங்களுக்கு வரம்பு இல்லை | பொதுப் பிரிவின்படி; தொண்டு நோக்கங்களுக்கு வரம்பு இல்லை | horizontal section: "கிடைமட்டம்" is a geometric literal; schedule term = பொதுப் பிரிவு (all-sector rules), matching UI horiz_* labels |
| svc | Ceiling of 500 guides; others as horizontal section | 500 வழிகாட்டிகள் உச்சவரம்பு; மற்றவை கிடைமட்டப் பிரிவின்படி | 500 வழிகாட்டிகள் உச்சவரம்பு; மற்றவை பொதுப் பிரிவின்படி | horizontal section: "கிடைமட்டம்" is a geometric literal; schedule term = பொதுப் பிரிவு (all-sector rules), matching UI horiz_* labels |
| svc | Professionals in this sector qualify for 180-day stays (hori… | இந்தத் துறையின் நிபுணர்கள் 180 நாள் தங்குதலுக்குத் தகுதி பெறுவர் (கிடைமட்டப் பிர… | இந்தத் துறையின் நிபுணர்கள் 180 நாள் தங்குதலுக்குத் தகுதி பெறுவர் (பொதுப் பிரிவு)… | horizontal section: "கிடைமட்டம்" is a geometric literal; schedule term = பொதுப் பிரிவு (all-sector rules), matching UI horiz_* labels |
| svc | Foreigners may own real estate only in designated tourist ar… | வெளிநாட்டினர் குறிப்பிட்ட சுற்றுலாப் பகுதிகளில் மட்டுமே ரியல் எஸ்டேட் சொந்தமாக வ… | வெளிநாட்டினர் குறிப்பிட்ட சுற்றுலாப் பகுதிகளில் மட்டுமே ரியல் எஸ்டேட் சொந்தமாக வ… | horizontal section: "கிடைமட்டம்" is a geometric literal; schedule term = பொதுப் பிரிவு (all-sector rules), matching UI horiz_* labels |
| svc | Omani people entering India (Annex 8A, horizontal section) | இந்தியாவுக்குள் நுழையும் ஓமன் மக்கள் (Annex 8A, கிடைமட்டப் பிரிவு) | இந்தியாவுக்குள் நுழையும் ஓமன் மக்கள் (Annex 8A, பொதுப் பிரிவு) | horizontal section: "கிடைமட்டம்" is a geometric literal; schedule term = பொதுப் பிரிவு (all-sector rules), matching UI horiz_* labels |
| svc | Indian people entering Oman (Annex 8B, horizontal section) | ஓமனுக்குள் நுழையும் இந்திய மக்கள் (Annex 8B, கிடைமட்டப் பிரிவு) | ஓமனுக்குள் நுழையும் இந்திய மக்கள் (Annex 8B, பொதுப் பிரிவு) | horizontal section: "கிடைமட்டம்" is a geometric literal; schedule term = பொதுப் பிரிவு (all-sector rules), matching UI horiz_* labels |
| svc | Business visitors | வணிகப் பார்வையாளர்கள் | வணிகப் பயணிகள் (business visitors) | business visitors: "பார்வையாளர்" means spectator/viewer; business visitor = வணிகப் பயணி |
| svc | No limit for presence; cross-border not committed | இருப்புக்கு (presence) வரம்பு இல்லை; எல்லை தாண்டிய சேவைக்கு உறுதிமொழி இல்லை | வணிக இருப்புக்கு (commercial presence) வரம்பு இல்லை; எல்லை தாண்டிய சேவைக்கு உறுத… | "இருப்பு" alone is vague; consistent with commercial presence = வணிக இருப்பு |
| svc | Translation and interpretation | மொழிபெயர்ப்பு மற்றும் உரைபெயர்ப்பு | மொழிபெயர்ப்பு மற்றும் வாய்மொழி மொழிபெயர்ப்பு (இன்டர்பிரட்டேஷன்) | "உரைபெயர்ப்பு" is rare; interpretation = oral translation |
| svc | Unbound (technical feasibility) | உறுதிமொழி இல்லை (தொழில்நுட்ப சாத்தியம்) | உறுதிமொழி இல்லை (தொழில்நுட்ப ரீதியாகச் சாத்தியமில்லாததால்) | GATS note means "unbound because not technically feasible"; literal "(technical feasibility)" was unclear |
| svc | None, but import of titles limited to 100 per year | வரம்பு இல்லை, ஆனால் தலைப்புகளின் இறக்குமதி ஆண்டுக்கு 100 என வரம்பிடப்பட்டுள்ளது | வரம்பு இல்லை, ஆனால் திரைப்பட இறக்குமதி ஆண்டுக்கு 100 தலைப்புகள் (titles) மட்டும் | "தலைப்புகளின் இறக்குமதி" read as importing headings; titles = films |
| svc | None, but fees may be fixed by an appropriate authority (no … | வரம்பு இல்லை, ஆனால் கட்டணங்களை உரிய அதிகார அமைப்பு நிர்ணயிக்கலாம் (கேபிடேஷன் கட்… | வரம்பு இல்லை, ஆனால் கட்டணங்களை உரிய அதிகார அமைப்பு நிர்ணயிக்கலாம் (கேபிடேஷன் கட்… | "லாபவெறி" (greed for profit) is literary; everyday term for profiteering is கொள்ளை லாபம் |
| svc | Negotiating service contracts or sale of goods (no direct sa… | சேவை ஒப்பந்தங்கள் அல்லது பொருட்கள் விற்பனைக்கான பேச்சுவார்த்தை (பொதுமக்களுக்கு ந… | சேவை ஒப்பந்தங்கள் அல்லது பொருட்கள் விற்பனைக்கான பேச்சுவார்த்தை (பொதுமக்களுக்கு ந… | "இந்திய ஆதாரம்" reads as "Indian evidence"; source of pay = மூலம் |
| svc | No contractual service supplier or independent professional … | இந்தியாவின் அட்டவணையில் ஒப்பந்த சேவை வழங்குநர் அல்லது சுயாதீன நிபுணர் பிரிவு இல்… | இந்தியாவின் அட்டவணையில் ஒப்பந்த சேவை வழங்குநர் அல்லது சுயாதீன நிபுணர் (independe… | category = வகை (glossary); English term added for the rare word சுயாதீன நிபுணர் |
| svc | Employees of an Indian company with no presence in Oman that… | ஓமனில் இருப்பு இல்லாத, ஓமனில் உள்ள ஒரு வணிகத்துடன் சேவை ஒப்பந்தம் வைத்துள்ள இந்த… | ஓமனில் அலுவலகம் (presence) இல்லாத, ஓமனில் உள்ள ஒரு வணிகத்துடன் சேவை ஒப்பந்தம் வை… | "இருப்பு இல்லாத" is vague; natural wording, matches "ஓமன் அலுவலகம்" in the ICT entry |

Chapters: all 97 read; no change needed. Products: all 102 read; 4 extended with everyday search words.

check_translations.py ta: 0 problems after review.

Sign-off: all 678 entries checked for consistency, register, search words and meaning; 56 changed; automatic check clean.
