"""Every language file must have every screen word and pass the automatic translation checks."""
import json, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]
I18N = R / "build" / "i18n"
LANGS = ["ar", "hi", "te", "ta", "ml", "kn"]

def test_all_languages_complete():
    en = json.loads((I18N / "en.json").read_text(encoding="utf-8"))
    for lang in LANGS:
        t = json.loads((I18N / f"{lang}.json").read_text(encoding="utf-8"))
        assert set(en["ui"]) <= set(t["ui"]), lang
        assert set(en["chapters"]) <= set(t["chapters"]), lang

def test_translation_checks_pass():
    sys.path.insert(0, str(I18N))
    import check_translations
    for lang in LANGS:
        assert check_translations.check(lang) == [], lang

def test_page_carries_all_languages():
    html = (R / "index.html").read_text(encoding="utf-8")
    for code in ["en"] + LANGS:
        assert f'<option value="{code}"' in html  # one entry per language in the language drop-down
