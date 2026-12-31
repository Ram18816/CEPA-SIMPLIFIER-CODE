# Independent review of the 27 December services wording

You did NOT translate this text. Review only the entries in build/i18n/_delta_dec27.json ("ui" keys and "svc" texts)
as they now stand in build/i18n/<lang>.json. For each: back-translate into English and compare with the source.
Check above all that India and Oman are named and that the direction is right in every entry (who goes where, who
serves whom): _oman keys = Indian businesses/staff going to Oman; _india keys = Omani businesses/staff going to India;
sq_visit_oman = clients from Oman come to India. No "there", "home country" or "your country" may remain.
Check grammar of the country names, glossary terms (build/i18n/review/<lang>_glossary.json), and that sv_see_below_*
quotes the who_travel_* heading exactly. Keep headers short. Edit build/i18n/<lang>.json in place (Python,
ensure_ascii=False, indent=1); make sure no "_old_svc_hint" key remains; run
python3 build/i18n/check_translations.py <lang> and fix anything reported.
Write build/i18n/review/<lang>_delta27_L2.md (table: key, before, after, reason). Reply with only: entries checked,
entries changed.
