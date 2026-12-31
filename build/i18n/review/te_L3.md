# Telugu (te) review level 3: business wording and consistency

Entries checked: 678 (ui 189, roo_kb 9, chapters 97, svc 281, products 102).
Entries changed: 46.

check_translations.py te: 0 problems after edits.

## Glossary (also in review/te_glossary.json)

| English | Telugu |
|---|---|
| duty | డ్యూటీ |
| customs duty | కస్టమ్స్ డ్యూటీ |
| tariff | టారిఫ్ |
| tariff line | టారిఫ్ లైన్ |
| HS code | HS కోడ్ |
| category | కేటగిరీ |
| phased out | దశలవారీగా తొలగింపు |
| eliminated | తొలగింపు (డ్యూటీ తొలగించబడింది) |
| excluded | CEPA పరిధిలో లేదు / ఇందులో చేర్చబడలేదు (not మినహాయింపు, which reads as 'exempt') |
| preference (tariff) | CEPA రాయితీ |
| rule of origin | రూల్ ఆఫ్ ఒరిజిన్ (plural రూల్స్ ఆఫ్ ఒరిజిన్) |
| certificate of origin | సర్టిఫికేట్ ఆఫ్ ఒరిజిన్ |
| originating / non-originating | ఒరిజినేటింగ్ / నాన్-ఒరిజినేటింగ్ |
| wholly obtained | పూర్తిగా ఉత్పత్తి అయినవి |
| value addition | వాల్యూ అడిషన్ |
| market access | మార్కెట్ యాక్సెస్ |
| national treatment | నేషనల్ ట్రీట్‌మెంట్ |
| None | ఎలాంటి పరిమితి లేదు (short form in lists: పరిమితి లేదు) |
| Unbound | ఎలాంటి కమిట్‌మెంట్ లేదు (short form in lists: కమిట్‌మెంట్ లేదు) |
| mode of supply | మోడ్ (మోడ్ 1-4) |
| commercial presence | కమర్షియల్ ప్రెజెన్స్ |
| foreign equity | విదేశీ ఈక్విటీ |
| service supplier | సర్వీస్ సప్లయర్ |
| business visitor | బిజినెస్ విజిటర్ |
| intra-corporate transferee | ఇంట్రా-కార్పొరేట్ ట్రాన్స్‌ఫరీ |
| contractual service supplier | కాంట్రాక్చువల్ సర్వీస్ సప్లయర్ |
| independent professional | ఇండిపెండెంట్ ప్రొఫెషనల్ |
| horizontal commitments | హారిజాంటల్ సెక్షన్ / అన్ని రంగాలకు వర్తించే నియమాలు (UI heading) |
| exporter | ఎగుమతిదారు |
| importer | దిగుమతిదారు |
| estimate | అంచనా |

Notes: "exporter" and "importer" do not occur in the source text (glossary entries set for future strings); estimate is already consistent (అంచనా in about_phase, a_est, sfx_est). Products entries were all reviewed; each already has the everyday spoken word plus loanword (e.g. నెయ్యి/ఘీ, మిర్చి, దవాఖాన, సాంబ్రాణి/లోబాన్), so none was changed.

## Changes

| Section | Key / English (shortened) | Before | After | Reason |
|---|---|---|---|---|
| ui | st_none | ప్రాధాన్యత లేదు | CEPA రాయితీ లేదు | "ప్రాధాన్యత" means priority; tariff preference = concession (రాయితీ), as brokers say |
| ui | a_nopref | CEPA ప్రాధాన్యత లేదు | CEPA రాయితీ లేదు | Glossary: preference = రాయితీ |
| ui | sfx_nopref | (CEPA ప్రాధాన్యత లేదు) | (CEPA రాయితీ లేదు) | Glossary: preference = రాయితీ |
| ui | cat_E | E: ఒమన్‌లో దిగుమతి నిషేధం లేదా పరిమితి (ప్రాధాన్యత లేదు) | E: ఒమన్‌లో దిగుమతి నిషేధం లేదా పరిమితి (CEPA రాయితీ లేదు) | Glossary: preference = రాయితీ |
| ui | st_excl | మినహాయించబడింది | CEPA పరిధిలో లేదు | "మినహాయించబడింది" reads as "exempted" (tax-exemption sense), the opposite of excluded from concessions |
| ui | in_EXC | మినహాయించబడింది | CEPA పరిధిలో లేదు | Same: avoid exempt/excluded confusion |
| ui | about_none | మినహాయించబడింది లేదా పరిమితం. | CEPA పరిధిలో లేనివి లేదా పరిమితమైనవి. | Same; also smoother phrasing |
| ui | cat_X | X: CEPA నుండి మినహాయించబడింది (సాధారణ డ్యూటీ వర్తిస్తుంది) | X: CEPA పరిధిలో లేదు (సాధారణ డ్యూటీ వర్తిస్తుంది) | Glossary: excluded |
| ui | mod_EXC | మినహాయించబడింది: సాధారణ (MFN) డ్యూటీ వర్తిస్తుంది | CEPA పరిధిలో లేదు: సాధారణ (MFN) డ్యూటీ వర్తిస్తుంది | Glossary: excluded |
| ui | sfx_excl | (మినహాయించబడింది: MFN) | (CEPA పరిధిలో లేదు: MFN) | Glossary: excluded |
| ui | svc_title_oman | ఒమన్‌లో భారతీయ సర్వీస్ ప్రొవైడర్లు | ఒమన్‌లో భారతీయ సర్వీస్ సప్లయర్లు | "provider" vs "supplier" mixed; services section uses సప్లయర్ throughout |
| ui | svc_title_india | భారత్‌లో ఒమన్ సర్వీస్ ప్రొవైడర్లు | భారత్‌లో ఒమన్ సర్వీస్ సప్లయర్లు | Same |
| ui | a_svc_both | ఒమన్‌లో భారతీయ ప్రొవైడర్లను చూపిస్తున్నాం. భారత్‌లో ఒమన్ ప్రొవైడర్ల… | ఒమన్‌లో భారతీయ సప్లయర్లను చూపిస్తున్నాం. భారత్‌లో ఒమన్ సప్లయర్ల కోస… | Same |
| ui | about_free | ఇప్పుడే 0%. | ఇప్పుడు 0%. | "ఇప్పుడే" = "just now"; intended "0% now" |
| ui | mod_TEPM | {m} సంవత్సరాల వేచి ఉన్న తర్వాత, {n} సంవత్సరాల్లో డ్యూటీ దశలవారీగా 0… | మొదటి {m} సంవత్సరాలు మార్పు లేదు, తర్వాత {n} సంవత్సరాల్లో డ్యూటీ దశ… | "{m} సంవత్సరాల వేచి ఉన్న తర్వాత" was ungrammatical word-for-word |
| ui | a_svc_note | సర్వీసెస్ కమిట్‌మెంట్లు కనీస స్థాయి అనుమతిని నిర్ణయిస్తాయి; లైసెన్స… | సర్వీసెస్ కమిట్‌మెంట్లు కనీసం ఎంతవరకు అనుమతిస్తారో చెబుతాయి; లైసెన్… | "కనీస స్థాయి అనుమతిని నిర్ణయిస్తాయి" was literal and unclear |
| ui | cc_match_hsn | 8 అంకెల వద్ద సరిపోలింది (జాతీయ విభజన) | 8 అంకెల వద్ద సరిపోలింది (జాతీయ టారిఫ్ లైన్) | "జాతీయ విభజన" (national division) unclear; meaning is national 8-digit line |
| ui | f2_t | విలువ జోడింపు | వాల్యూ అడిషన్ | Glossary: value addition = వాల్యూ అడిషన్ (term exporters/CAs use; matches బిల్డ్-డౌన్/బిల్డ్-అప్ register) |
| ui | f8 | WO = పూర్తిగా ఉత్పత్తి అయినవి; CC = చాప్టర్ మార్పు; CTH = హెడింగ్ మ… | WO = పూర్తిగా ఉత్పత్తి అయినవి; CC = చాప్టర్ మార్పు; CTH = హెడింగ్ మ… | Glossary: value addition |
| roo_kb | PSR codes (Annex 3B) | WO = పూర్తిగా ఉత్పత్తి అయినవి; CC = చాప్టర్ మార్పు (2-అంకెలు); CTH … | WO = పూర్తిగా ఉత్పత్తి అయినవి; CC = చాప్టర్ మార్పు (2-అంకెలు); CTH … | Glossary: value addition |
| roo_kb | Bilateral cumulation (Art. 3.7) | మరో పార్టీ (దేశం) లో ఒరిజినేట్ అయిన మెటీరియల్స్‌ను ఒరిజినేటింగ్‌గాన… | మరో దేశంలో ఒరిజినేట్ అయిన మెటీరియల్స్‌ను ఒరిజినేటింగ్‌గానే లెక్కిస్… | "పార్టీ" reads as political party; match ui f5 wording |
| chapters | 54 | మానవ నిర్మిత ఫిలమెంట్లు | మ్యాన్-మేడ్ (సింథటిక్) ఫిలమెంట్లు | Textile trade says man-made/synthetic, not "మానవ నిర్మిత" |
| chapters | 55 | మానవ నిర్మిత స్టేపుల్ ఫైబర్లు | మ్యాన్-మేడ్ (సింథటిక్) స్టేపుల్ ఫైబర్లు | Same |
| chapters | 60 | నిట్టెడ్ బట్టలు | అల్లిన బట్టలు (నిట్టెడ్) | Pair native + loanword like ch. 62 (నేసిన ... (వోవెన్)) |
| chapters | 61 | నిట్టెడ్ దుస్తులు | అల్లిన దుస్తులు (నిట్టెడ్) | Same |
| chapters | 82 | పనిముట్లు మరియు కత్తులు | పనిముట్లు మరియు కట్లరీ | "కత్తులు" = knives only; cutlery also covers spoons/forks |
| svc | Auditing is excluded. | ఆడిటింగ్ మినహాయించబడింది. | ఆడిటింగ్ ఇందులో చేర్చబడలేదు. | Avoid "మినహాయించబడింది" (reads as exempted); glossary: excluded |
| svc | Excludes atomic energy and accessing Indian biological resources fo… | అణుశక్తి మరియు R&D కోసం భారతీయ జీవ వనరుల వినియోగం మినహాయించబడ్డాయి. | అణుశక్తి మరియు R&D కోసం భారతీయ జీవ వనరుల వినియోగం ఇందులో చేర్చబడలేదు. | Glossary: excluded |
| svc | Excludes broadcasting. | బ్రాడ్‌కాస్టింగ్ మినహాయించబడింది. | బ్రాడ్‌కాస్టింగ్ ఇందులో చేర్చబడలేదు. | Glossary: excluded |
| svc | Excludes petroleum products, natural gas, tobacco and liquor. | పెట్రోలియం ఉత్పత్తులు, సహజ వాయువు, పొగాకు మరియు మద్యం మినహాయించబడ్డ… | పెట్రోలియం ఉత్పత్తులు, సహజ వాయువు, పొగాకు మరియు మద్యం ఇందులో చేర్చబ… | Glossary: excluded |
| svc | Excludes services by public utilities and government. | పబ్లిక్ యుటిలిటీలు మరియు ప్రభుత్వం అందించే సేవలు మినహాయించబడ్డాయి. | పబ్లిక్ యుటిలిటీలు మరియు ప్రభుత్వం అందించే సేవలు ఇందులో చేర్చబడలేదు. | Glossary: excluded |
| svc | Cabotage (India coastal shipping) is excluded. | కాబోటేజ్ (భారత తీరప్రాంత షిప్పింగ్) మినహాయించబడింది. | కాబోటేజ్ (భారత తీరప్రాంత షిప్పింగ్) ఇందులో చేర్చబడలేదు. | Glossary: excluded |
| svc | Excludes line maintenance. | లైన్ మెయింటెనెన్స్ మినహాయించబడింది. | లైన్ మెయింటెనెన్స్ ఇందులో చేర్చబడలేదు. | Glossary: excluded |
| svc | Using the title 'Chartered Accountant' or 'Cost Accountant' needs r… | 'Chartered Accountant' లేదా 'Cost Accountant' బిరుదు ఉపయోగించాలంటే … | 'Chartered Accountant' లేదా 'Cost Accountant' టైటిల్ ఉపయోగించాలంటే … | "బిరుదు" = honorific; professional title = టైటిల్ |
| svc | Use of the title 'Architect' requires registration with the Indian … | 'Architect' బిరుదు ఉపయోగించాలంటే రెసిప్రాసిటీ కింద భారతీయ ప్రొఫెషనల… | 'Architect' టైటిల్ ఉపయోగించాలంటే రెసిప్రాసిటీ కింద భారతీయ ప్రొఫెషనల… | Same |
| svc | Use of the title 'Architect' requires registration under reciprocity. | 'Architect' బిరుదు ఉపయోగించాలంటే రెసిప్రాసిటీ కింద రిజిస్ట్రేషన్ అవ… | 'Architect' టైటిల్ ఉపయోగించాలంటే రెసిప్రాసిటీ కింద రిజిస్ట్రేషన్ అవ… | Same |
| svc | No limit for presence; cross-border not committed | ప్రెజెన్స్‌కు పరిమితి లేదు; క్రాస్-బార్డర్‌కు కమిట్‌మెంట్ లేదు | కమర్షియల్ ప్రెజెన్స్‌కు పరిమితి లేదు; క్రాస్-బార్డర్‌కు కమిట్‌మెంట్… | "ప్రెజెన్స్" alone unclear; same term as other entries |
| svc | Allowed with RBI/Government approval | RBI/ప్రభుత్వ అనుమతితో అనుమతి | RBI/ప్రభుత్వ ఆమోదంతో అనుమతి ఉంది | "అనుమతితో అనుమతి" (permission-with-permission) read as machine output |
| svc | Refuse disposal and sanitation | చెత్త నిర్మూలన మరియు పారిశుధ్యం | చెత్త తొలగింపు (వేస్ట్ డిస్పోజల్) మరియు పారిశుధ్యం | "నిర్మూలన" = eradication |
| svc | Omani law practice not covered. | ఒమన్ చట్టాల ప్రాక్టీస్ వర్తించదు. | ఒమన్ చట్టాలపై ప్రాక్టీస్ దీని పరిధిలోకి రాదు. | "వర్తించదు" (does not apply) misstates "not covered" |
| svc | Employees of the company's Oman presence; limited to 50% of its per… | ఒమన్‌లోని కంపెనీ ప్రెజెన్స్‌లో ఉద్యోగులు; దాని సిబ్బందిలో 50% కి పర… | ఒమన్‌లో ఉన్న కంపెనీ యూనిట్ (కమర్షియల్ ప్రెజెన్స్) ఉద్యోగులు; అక్కడి… | Literal "కంపెనీ ప్రెజెన్స్‌లో ఉద్యోగులు" unclear |
| svc | Employees of an Indian company with no presence in Oman that has a … | ఒమన్‌లో ప్రెజెన్స్ లేని, ఒమన్‌లోని వ్యాపారంతో సర్వీస్ కాంట్రాక్ట్ ఉ… | ఒమన్‌లో ప్రెజెన్స్ లేని, కానీ ఒమన్‌లోని వ్యాపార సంస్థతో సర్వీస్ కాం… | Dangling participle from word-for-word order |
| svc | Public services (social security, public education, health, utiliti… | ప్రజా సేవలు (సామాజిక భద్రత, ప్రభుత్వ విద్య, ఆరోగ్యం, యుటిలిటీలు, ప్… | ప్రజా సేవలు (సామాజిక భద్రత, ప్రభుత్వ విద్య, ఆరోగ్యం, యుటిలిటీలు, ప్… | "వర్తించవు" (do not apply) misstates "not covered" |
| svc | Only listed sectors are covered (Art. 8.7) | జాబితాలోని రంగాలు మాత్రమే వర్తిస్తాయి (Art. 8.7) | జాబితాలోని రంగాలు మాత్రమే CEPA పరిధిలో ఉంటాయి (Art. 8.7) | Same: covered = పరిధిలో |
| svc | Each country's commitments apply only to the sectors in its schedul… | ప్రతి దేశం కమిట్‌మెంట్లు దాని షెడ్యూల్‌లోని రంగాలకు మాత్రమే వర్తిస్… | ప్రతి దేశం కమిట్‌మెంట్లు దాని షెడ్యూల్‌లోని రంగాలకు మాత్రమే వర్తిస్… | Same |
| svc | Negotiating service contracts or sale of goods (no direct sales to … | సర్వీస్ కాంట్రాక్టులు లేదా వస్తువుల అమ్మకంపై చర్చలు (ప్రజలకు నేరుగా… | సర్వీస్ కాంట్రాక్టులు లేదా వస్తువుల అమ్మకంపై చర్చలు (ప్రజలకు నేరుగా… | "భారతీయ మూలం నుండి" (from Indian origin) literal; = from any source in India |

## Sign-off

Level 3 complete for te: 678 of 678 entries checked, 46 changed, automatic check 0 problems.
