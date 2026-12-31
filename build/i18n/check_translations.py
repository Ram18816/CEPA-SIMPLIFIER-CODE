"""Automatic translation checks (review level 0, run after every draft and every review).
Usage: python build/i18n/check_translations.py [lang ...]   -> prints problems; writes review/<lang>_auto.json"""
import json, re, sys
from pathlib import Path
D = Path(__file__).parent
SRC = json.loads((D / "_source_for_translators.json").read_text(encoding="utf-8"))
SCRIPT = {"ar": r"[\u0600-\u06FF]", "hi": r"[\u0900-\u097F]", "te": r"[\u0C00-\u0C7F]", "ta": r"[\u0B80-\u0BFF]", "ml": r"[\u0D00-\u0D7F]", "kn": r"[\u0C80-\u0CFF]"}
KEEP = ["CEPA", "HS", "MFN", "FOB", "CPC", "GCC", "PSR", "QR", "WO", "CTH", "CTSH", "TRQ", "CBIC", "US$", "trade.gov.in"]
BAD_DIGITS = r"[\u0660-\u0669\u06F0-\u06F9\u0966-\u096F\u0BE6-\u0BEF\u0C66-\u0C6F\u0CE6-\u0CEF\u0D66-\u0D6F]"
def check(lang):
    T = json.loads((D / f"{lang}.json").read_text(encoding="utf-8")); probs = []
    for sec in ["ui", "roo_kb", "chapters", "svc"]:
        for k, en in (SRC[sec].items() if sec != "svc" else ((k, k) for k in SRC[sec])):
            if sec == "roo_kb": en = SRC["roo_kb"][k]
            tr = T.get(sec, {}).get(k)
            if not isinstance(tr, str) or not tr.strip(): probs.append([sec, k, "missing"]); continue
            if set(re.findall(r"\{\w+\}", en)) != set(re.findall(r"\{\w+\}", tr)): probs.append([sec, k, "placeholder"])
            for n in re.findall(r"\d+(?:\.\d+)?", en):
                if n not in tr: probs.append([sec, k, f"number {n} missing"])
            for w in KEEP:
                if re.search(rf"(?<![A-Za-z]){re.escape(w)}(?![A-Za-z])", en) and w not in tr: probs.append([sec, k, f"term {w} missing"])
            if re.search(BAD_DIGITS, tr): probs.append([sec, k, "non-Western digits"])
            letters = re.sub(r"[^\w]|\d|_", "", en)
            if len(letters) > 6 and not re.search(SCRIPT[lang], tr): probs.append([sec, k, "not in target script"])
            if len(en) > 20 and not (0.35 < len(tr) / len(en) < 3.5): probs.append([sec, k, f"length ratio {len(tr)/len(en):.2f}"])
    for k in SRC["products"]:
        v = T.get("products", {}).get(k, "")
        if not v or not re.search(SCRIPT[lang], v): probs.append(["products", k, "missing or not in script"])
    (D / "review" / f"{lang}_auto.json").write_text(json.dumps(probs, ensure_ascii=False, indent=1), encoding="utf-8")
    return probs
if __name__ == "__main__":
    for lang in sys.argv[1:] or ["ar", "hi", "te", "ta", "ml", "kn"]:
        if (D / f"{lang}.json").exists():
            p = check(lang); print(lang, len(p), "problems"); [print("  ", x) for x in p[:15]]
