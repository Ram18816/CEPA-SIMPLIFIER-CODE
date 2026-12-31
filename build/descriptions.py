"""Clean, readable descriptions for every tariff line.

The Oman Customs PDF prints long headings across several lines with Arabic text in between, so the text read from
it is sometimes a fragment ("containing added sugar or other sweetening matter > Of a fat ..."). For display we use:
  group  = the standard HS 2022 six-digit description (WCO nomenclature, from data/hs2022_descriptions.csv, UN Comtrade)
  detail = the national tariff-line wording (Annex 2B / Oman tariff / Annex 2A), only when it reads as clean text.
The original text as read from the PDF is kept and shown in the detail window as "Official text (as printed)".
"""
import csv, re
from pathlib import Path
R = Path(__file__).resolve().parents[1]
HS = {r["hscode"]: r["description"] for r in csv.DictReader(open(R / "data/hs2022_descriptions.csv", encoding="utf-8"))}
DANGLING = r"(not|nor|or|by|of|the|a|an|and|with|exceeding|containing|for|in|whether|than|other than|to|at|on|from|including|excluding|but)"

def strip(s):
    return re.sub(r"^[\s\-–:.]+", "", str(s or "")).strip(" :;,.-")

def clean(s):
    """True when the text reads as a complete, clean description."""
    s = strip(s)
    if re.fullmatch(r"(?i)others?", s):
        return True
    if re.fullmatch(r"[\d.,\s%]+", s):
        return False                     # a bare number such as "300" or "4.75"
    if len(s) < 3 or s.count("(") != s.count(")") or len(s.split()) < (1 if s[0].isupper() else 2):
        return False
    if s.count('"') % 2 or re.search(r"\)\s*\(|\(\s*\)|-{2,}|\s[)(]\s*$", s):
        return False                     # stray quotes or brackets, or two table rows run together
    if re.search(r"(\s\d+(\.\d+)?){2,}\s*$", s):
        return False                     # loose numbers at the end, e.g. "less than 20 20 10"
    if re.search(r"[\u0600-\u06FF]|%\s*\d|\d\s*%\s+[a-z]|\d+\.\d\d\s+\d\d|INN\s*\(|\)\s*INN|\s{2,}", s):
        return False
    if re.match(r"(?i)(and|of|or|but|by|with|whether|than|a|an|the|containing|exceeding|including|excluding|not|for|in|to|from|other than)\b", s) or re.search(rf"(?i)\b{DANGLING}$", s):
        return False
    return True

def group(code):
    return HS.get(code[:6]) or HS.get(code[:4]) or ""

def tidy(s):
    s = strip(s)
    return s[:1].upper() + s[1:] if s else s

def oman_detail(leaf, b2_text, national_split):
    leaf, b2_text = strip(leaf), strip(b2_text)
    if national_split and clean(leaf) and not re.fullmatch(r"(?i)others?", leaf):
        return tidy(leaf)                # several 12-digit lines share one 8-digit code: the leaf tells them apart
    if b2_text and clean(b2_text):
        return tidy(b2_text)
    return tidy(leaf) if clean(leaf) else ""

def india_detail(desc):
    d = strip(desc)
    return tidy(d) if clean(d) else ""
