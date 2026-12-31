# Malayalam (ml) review level 3: business wording and consistency

Entries checked: 678 (ui 189, roo_kb 9, chapters 97, svc 281, products 102).
Entries changed: 42.

Main consistency fix: 'excluded' and duty 'eliminated' were both translated ഒഴിവാക്കിയത്/ഒഴിവാക്കി, so an Excluded (X) line could be read as 'duty waived'. Excluded is now CEPA-ക്ക് പുറത്ത് (outside CEPA); eliminated stays ഒഴിവാക്കി. Tariff 'preference' is now ഇളവ് (മുൻഗണന reads as 'priority'). Category is കാറ്റഗറി throughout; 'section' (horizontal section) stays വിഭാഗം.

## Glossary (also in review/ml_glossary.json)

| English | Malayalam |
|---|---|
| duty | ഡ്യൂട്ടി |
| customs duty | കസ്റ്റംസ് ഡ്യൂട്ടി |
| tariff | താരിഫ് |
| tariff line | താരിഫ് ലൈൻ |
| HS code | HS കോഡ് |
| category | കാറ്റഗറി |
| phased out | ഘട്ടംഘട്ടമായി ഒഴിവാക്കുന്നു |
| eliminated | ഒഴിവാക്കി (ഡ്യൂട്ടി ഒഴിവാക്കൽ) |
| excluded | CEPA-ക്ക് പുറത്ത് (scope notes in services: ഉൾപ്പെടുന്നില്ല) |
| preference (tariff) | ഇളവ് (CEPA ഇളവ്) |
| rule of origin | റൂൾ ഓഫ് ഒറിജിൻ (plural: റൂൾസ് ഓഫ് ഒറിജിൻ) |
| product-specific rule | ഉൽപ്പന്ന-നിർദ്ദിഷ്ട നിയമം (PSR) |
| certificate of origin | സർട്ടിഫിക്കറ്റ് ഓഫ് ഒറിജിൻ |
| originating / non-originating | ഒറിജിനേറ്റിംഗ് / ഒറിജിനേറ്റിംഗ് അല്ലാത്ത |
| wholly obtained | പൂർണ്ണമായും ലഭിച്ചത് |
| value addition | മൂല്യവർദ്ധന (വാല്യൂ അഡീഷൻ) |
| import declaration | ഇംപോർട്ട് ഡിക്ലറേഷൻ |
| market access | മാർക്കറ്റ് ആക്സസ് |
| national treatment | നാഷണൽ ട്രീറ്റ്മെന്റ് |
| None | പരിമിതിയില്ല |
| Unbound | പ്രതിബദ്ധതയില്ല |
| mode of supply | മോഡ് (മോഡ് 1-4) |
| commercial presence | കൊമേഴ്സ്യൽ സാന്നിധ്യം |
| foreign equity | വിദേശ ഓഹരി പങ്കാളിത്തം |
| foreign investment | വിദേശ നിക്ഷേപം |
| business visitor | ബിസിനസ് സന്ദർശകർ |
| intra-corporate transferee | ഇൻട്രാ-കോർപ്പറേറ്റ് ട്രാൻസ്ഫറി |
| contractual service supplier | കോൺട്രാക്ച്വൽ സർവീസ് സപ്ലയർ |
| independent professional | ഇൻഡിപെൻഡന്റ് പ്രൊഫഷണൽ |
| horizontal commitments | ഹൊറിസോണ്ടൽ പ്രതിബദ്ധതകൾ (ഹൊറിസോണ്ടൽ വിഭാഗം) |
| service supplier | സേവന ദാതാവ് |
| exporter | കയറ്റുമതിക്കാരൻ (കയറ്റുമതി = export) |
| importer | ഇറക്കുമതിക്കാരൻ (ഇറക്കുമതി = import) |
| estimate | ഏകദേശ കണക്ക് (suffix: ഏകദേശം) |

## Changes

| Section | Key / English | Before | After | Reason |
|---|---|---|---|---|
| ui | tab_top | മികച്ച 100 കയറ്റുമതികൾ | പ്രധാന 100 കയറ്റുമതികൾ | 'മികച്ച' (best) is literal for 'top'; trade usage is 'പ്രധാന' (leading) |
| ui | top_title | ഒമാനിലേക്കുള്ള ഇന്ത്യയുടെ മികച്ച 100 കയറ്റുമതികൾ | ഒമാനിലേക്കുള്ള ഇന്ത്യയുടെ പ്രധാന 100 കയറ്റുമതികൾ | Same: top = leading, not best |
| ui | about_sources_text | ഒമാൻ കസ്റ്റംസ് താരിഫ് 2026; CEPA Annexes 2A, 2B, 3B, 8A, 8B, 8C; Chapters 3, 8; ഇന്ത്യയ… | ഒമാൻ കസ്റ്റംസ് താരിഫ് 2026; CEPA Annexes 2A, 2B, 3B, 8A, 8B, 8C; Chapters 3, 8; ഇന്ത്യയ… | Top = leading; plainer wording for statistics |
| ui | ask_btn | ഉത്തരം നേടുക | ഉത്തരം കാണുക | 'ഉത്തരം നേടുക' is word-for-word; button wording is 'see answer' |
| ui | st_none | മുൻഗണനയില്ല | CEPA ഇളവില്ല | 'മുൻഗണനയില്ല' reads as 'no priority'; traders say 'ഇളവ്' (concession) for tariff preference |
| ui | a_nopref | CEPA മുൻഗണനയില്ല | CEPA ഇളവില്ല | Preference = ഇളവ് (glossary) |
| ui | sfx_nopref | (CEPA മുൻഗണനയില്ല) | (CEPA ഇളവില്ല) | Preference = ഇളവ് (glossary) |
| ui | cat_E | E: ഒമാനിൽ നിരോധിതമോ നിയന്ത്രിതമോ ആയ ഇറക്കുമതി (മുൻഗണനയില്ല) | E: ഒമാനിൽ നിരോധിതമോ നിയന്ത്രിതമോ ആയ ഇറക്കുമതി (CEPA ഇളവില്ല) | Preference = ഇളവ് (glossary) |
| ui | st_excl | ഒഴിവാക്കിയത് | CEPA-ക്ക് പുറത്ത് | 'ഒഴിവാക്കിയത്' was also used for duty 'eliminated' and can be read as 'duty waived'; excluded = outside CEPA |
| ui | in_EXC | ഒഴിവാക്കിയത് | CEPA-ക്ക് പുറത്ത് | Excluded = outside CEPA, not duty waived (glossary) |
| ui | cat_X | X: CEPA-യിൽ നിന്ന് ഒഴിവാക്കിയത് (സാധാരണ ഡ്യൂട്ടി ബാധകം) | X: CEPA-ക്ക് പുറത്ത് (സാധാരണ ഡ്യൂട്ടി ബാധകം) | Excluded = outside CEPA (glossary) |
| ui | mod_EXC | ഒഴിവാക്കിയത്: സാധാരണ (MFN) ഡ്യൂട്ടി ബാധകം | CEPA-ക്ക് പുറത്ത്: സാധാരണ (MFN) ഡ്യൂട്ടി ബാധകം | Excluded = outside CEPA (glossary) |
| ui | sfx_excl | (ഒഴിവാക്കിയത്: MFN) | (CEPA-ക്ക് പുറത്ത്: MFN) | Excluded = outside CEPA (glossary) |
| ui | about_none | ഒഴിവാക്കിയത് അല്ലെങ്കിൽ നിയന്ത്രിതം. | CEPA-ക്ക് പുറത്ത് അല്ലെങ്കിൽ നിയന്ത്രിതം. | Excluded = outside CEPA (glossary) |
| ui | d_treatment | CEPA പരിഗണന | CEPA പ്രകാരമുള്ള നില | 'പരിഗണന' (consideration) is a literal rendering of 'treatment' |
| ui | other_india | HS {code}-ൽ ഒമാനി ചരക്കുകൾക്ക് ഇന്ത്യയുടെ പരിഗണന | HS {code}: ഒമാനി ചരക്കുകൾക്ക് ഇന്ത്യയിലെ CEPA നില | Treatment = status under CEPA; literal പരിഗണന removed |
| ui | other_oman | HS {code}-ൽ ഇന്ത്യൻ ചരക്കുകൾക്ക് ഒമാന്റെ പരിഗണന | HS {code}: ഇന്ത്യൻ ചരക്കുകൾക്ക് ഒമാനിലെ CEPA നില | Treatment = status under CEPA; literal പരിഗണന removed |
| ui | d_annex2b | Annex 2B വിഭാഗം | Annex 2B കാറ്റഗറി | Category = കാറ്റഗറി everywhere (cat_A..C already used it) |
| ui | th_cat | ഒമാൻ വിഭാഗം | ഒമാൻ കാറ്റഗറി | Category = കാറ്റഗറി (glossary) |
| ui | a_mixed | HS {code}-ന് കീഴിലുള്ള ലൈനുകൾക്ക് വ്യത്യസ്ത വിഭാഗങ്ങളാണ്; കൃത്യമായ 12 അക്ക കോഡ് പരിശോധി… | HS {code}-ന് കീഴിലുള്ള ലൈനുകൾക്ക് വ്യത്യസ്ത കാറ്റഗറികളാണ്; കൃത്യമായ 12 അക്ക കോഡ് പരിശോധ… | Category = കാറ്റഗറി (glossary) |
| ui | cc_blank | കസ്റ്റംസ് താരിഫിൽ ഇന്ത്യ വിഭാഗം വ്യക്തമാക്കിയിട്ടില്ല | കസ്റ്റംസ് താരിഫിൽ ഇന്ത്യയുടെ കാറ്റഗറി വ്യക്തമാക്കിയിട്ടില്ല | Category = കാറ്റഗറി; fixed ungrammatical ഇന്ത്യ വിഭാഗം |
| ui | cc_match_hsn | 8 അക്കത്തിൽ യോജിക്കുന്നു (ദേശീയ വിഭജനം) | 8 അക്കത്തിൽ യോജിക്കുന്നു (ദേശീയ ഉപവിഭജനം) | 'ദേശീയ വിഭജനം' suggests partition; national tariff split = national sub-division |
| ui | f7 | ഇംഗ്ലീഷിൽ, പേപ്പർ അല്ലെങ്കിൽ QR കോഡുള്ള ഇലക്ട്രോണിക്; 12 മാസം സാധുത; ഒരു ഇംപോർട്ട് ഡിക്… | ഇംഗ്ലീഷിൽ, പേപ്പർ അല്ലെങ്കിൽ QR കോഡുള്ള ഇലക്ട്രോണിക്; 12 മാസം സാധുത; ഒരു ഇംപോർട്ട് ഡിക്… | 'ഒരു ഇംപോർട്ട് ഡിക്ലറേഷന് ഒന്ന്' was unclear; = usable for one import declaration only |
| ui | psr_title | ഉൽപ്പന്ന-നിർദ്ദിഷ്ട നിയമങ്ങൾ (Annex 3B) | ഉൽപ്പന്ന-നിർദ്ദിഷ്ട നിയമങ്ങൾ (PSR, Annex 3B) | Add PSR so the term matches roo_kb and the rule codes |
| roo_kb | Origin criteria (Art. 3.3) | പൂർണ്ണമായും ഇന്ത്യ/ഒമാനിൽ ലഭിച്ചതാണെങ്കിൽ (Art. 3.4), അല്ലെങ്കിൽ അവയുടെ HS കോഡിന് Annex… | പൂർണ്ണമായും ഇന്ത്യയിലോ ഒമാനിലോ ലഭിച്ചതാണെങ്കിൽ (Art. 3.4), അല്ലെങ്കിൽ അവയുടെ HS കോഡിന് … | PSR term unified with UI; 'ഇന്ത്യ/ഒമാനിൽ' made grammatical |
| roo_kb | Minimal operations (Art. 3.6) | സംരക്ഷണം (പ്രിസർവേഷൻ), റീപാക്കിംഗ്, ക്ലീനിംഗ്, ലളിതമായ കൂട്ടിച്ചേർക്കൽ, ലേബലിംഗ്, നീളത്… | സംരക്ഷണം (പ്രിസർവേഷൻ), റീപാക്കിംഗ്, ക്ലീനിംഗ്, ലളിതമായ കൂട്ടിച്ചേർക്കൽ, ലേബലിംഗ്, നീളത്… | Emphatic 'do NOT give origin' was weakened; now 'these steps alone will not confer origin' |
| roo_kb | Certificate of Origin (Art. 3.13-3.14) | ഇംഗ്ലീഷിലുള്ള CEPA സർട്ടിഫിക്കറ്റ് ഓഫ് ഒറിജിൻ (പേപ്പർ അല്ലെങ്കിൽ QR കോഡുള്ള ഇലക്ട്രോണിക… | ഇംഗ്ലീഷിലുള്ള CEPA സർട്ടിഫിക്കറ്റ് ഓഫ് ഒറിജിൻ (പേപ്പർ അല്ലെങ്കിൽ QR കോഡുള്ള ഇലക്ട്രോണിക… | Preference = ഇളവ്: request for preferential treatment now reads CEPA ഇളവിനുള്ള അപേക്ഷ |
| chapters | 87 | വാഹനങ്ങളും പാർട്സുകളും | വാഹനങ്ങളും പാർട്സും | 'പാർട്സുകൾ' is a double plural |
| chapters | 88 | വിമാനങ്ങളും പാർട്സുകളും | വിമാനങ്ങളും പാർട്സും | 'പാർട്സുകൾ' is a double plural |
| svc | No commitment for setting up in India (Mode 3 unbound) | ഇന്ത്യയിൽ സ്ഥാപനം തുടങ്ങുന്നതിന് പ്രതിബദ്ധതയില്ല (മോഡ് 3 അൺബൗണ്ട്) | ഇന്ത്യയിൽ സ്ഥാപനം തുടങ്ങുന്നതിന് പ്രതിബദ്ധതയില്ല (മോഡ് 3: പ്രതിബദ്ധതയില്ല) | Unbound = പ്രതിബദ്ധതയില്ല everywhere, not the loanword അൺബൗണ്ട് |
| svc | Auditing is excluded. | ഓഡിറ്റിംഗ് ഒഴിവാക്കിയിരിക്കുന്നു. | ഓഡിറ്റിംഗ് ഉൾപ്പെടുന്നില്ല. | Scope exclusion = ഉൾപ്പെടുന്നില്ല (not covered), consistent with other scope notes |
| svc | Excludes atomic energy and accessing Indian biological resources for R&D. | ആണവോർജ്ജവും, R&D-ക്കായി ഇന്ത്യൻ ജൈവ വിഭവങ്ങൾ ഉപയോഗിക്കുന്നതും ഒഴിവാക്കിയിരിക്കുന്നു. | ആണവോർജ്ജവും, R&D-ക്കായി ഇന്ത്യൻ ജൈവ വിഭവങ്ങൾ ഉപയോഗിക്കുന്നതും ഉൾപ്പെടുന്നില്ല. | Scope exclusion = ഉൾപ്പെടുന്നില്ല |
| svc | Excludes broadcasting. | ബ്രോഡ്കാസ്റ്റിംഗ് ഒഴിവാക്കിയിരിക്കുന്നു. | ബ്രോഡ്കാസ്റ്റിംഗ് ഉൾപ്പെടുന്നില്ല. | Scope exclusion = ഉൾപ്പെടുന്നില്ല |
| svc | Excludes petroleum products, natural gas, tobacco and liquor. | പെട്രോളിയം ഉൽപ്പന്നങ്ങൾ, പ്രകൃതിവാതകം, പുകയില, മദ്യം എന്നിവ ഒഴിവാക്കിയിരിക്കുന്നു. | പെട്രോളിയം ഉൽപ്പന്നങ്ങൾ, പ്രകൃതിവാതകം, പുകയില, മദ്യം എന്നിവ ഉൾപ്പെടുന്നില്ല. | Scope exclusion = ഉൾപ്പെടുന്നില്ല |
| svc | Excludes services by public utilities and government. | പൊതു യൂട്ടിലിറ്റികളും സർക്കാരും നൽകുന്ന സേവനങ്ങൾ ഒഴിവാക്കിയിരിക്കുന്നു. | പൊതു യൂട്ടിലിറ്റികളും സർക്കാരും നൽകുന്ന സേവനങ്ങൾ ഉൾപ്പെടുന്നില്ല. | Scope exclusion = ഉൾപ്പെടുന്നില്ല |
| svc | Cabotage (India coastal shipping) is excluded. | കാബൊട്ടാഷ് (ഇന്ത്യയിലെ തീരദേശ ഷിപ്പിംഗ്) ഒഴിവാക്കിയിരിക്കുന്നു. | കാബൊട്ടാഷ് (ഇന്ത്യയിലെ തീരദേശ ഷിപ്പിംഗ്) ഉൾപ്പെടുന്നില്ല. | Scope exclusion = ഉൾപ്പെടുന്നില്ല |
| svc | Excludes line maintenance. | ലൈൻ മെയിന്റനൻസ് ഒഴിവാക്കിയിരിക്കുന്നു. | ലൈൻ മെയിന്റനൻസ് ഉൾപ്പെടുന്നില്ല. | Scope exclusion = ഉൾപ്പെടുന്നില്ല |
| svc | No contractual service supplier or independent professional category in India's schedule. | ഇന്ത്യയുടെ ഷെഡ്യൂളിൽ കോൺട്രാക്ച്വൽ സർവീസ് സപ്ലയർ അല്ലെങ്കിൽ ഇൻഡിപെൻഡന്റ് പ്രൊഫഷണൽ വിഭാഗ… | ഇന്ത്യയുടെ ഷെഡ്യൂളിൽ കോൺട്രാക്ച്വൽ സർവീസ് സപ്ലയർ അല്ലെങ്കിൽ ഇൻഡിപെൻഡന്റ് പ്രൊഫഷണൽ കാറ്റ… | Category = കാറ്റഗറി (glossary) |
| svc | Each country must publish its visa and work-permit categories, documents and procedures… | ഓരോ രാജ്യവും അതിന്റെ വിസ, വർക്ക് പെർമിറ്റ് വിഭാഗങ്ങൾ, രേഖകൾ, നടപടിക്രമങ്ങൾ എന്നിവ പ്രസി… | ഓരോ രാജ്യവും അതിന്റെ വിസ, വർക്ക് പെർമിറ്റ് കാറ്റഗറികൾ, രേഖകൾ, നടപടിക്രമങ്ങൾ എന്നിവ പ്രസ… | Category = കാറ്റഗറി (glossary) |
| products | perfume | പെർഫ്യൂം, സുഗന്ധം, അത്തർ, സ്പ്രേ | പെർഫ്യൂം, സെന്റ്, അത്തർ, സുഗന്ധം | 'സ്പ്രേ' too generic; Malayalis commonly type 'സെന്റ്' for perfume |
| products | diesel | ഡീസൽ | ഡീസൽ, ഡീസൽ ഓയിൽ, ഗ്യാസ് ഓയിൽ | Only one term; added common variant and the Gulf tariff name (gas oil) |
| products | motorcycles | ബൈക്ക്, മോട്ടോർ സൈക്കിൾ, ഇരുചക്ര വാഹനം | ബൈക്ക്, മോട്ടോർ സൈക്കിൾ, സ്കൂട്ടർ, ഇരുചക്ര വാഹനം | Added സ്കൂട്ടർ (same HS heading 8711), an everyday search word |

Automatic check after edits: `python3 build/i18n/check_translations.py ml` -> 0 problems.

Sign-off: all 678 entries checked at level 3 (consistency, register, search words, meaning); 42 changed; check script clean.
