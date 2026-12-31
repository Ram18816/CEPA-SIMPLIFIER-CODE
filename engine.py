"""
CEPA engine: search + offline AI assistant (+ optional Claude LLM).

Data: data/cepa.db (built from Oman Customs Tariff 2026, CEPA Annex 2A/2B,
Chapter 3 Rules of Origin and Annex 3B Product Specific Rules).
"""
from __future__ import annotations

import datetime as dt
import json
import math
import os
import re
import sqlite3
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"
DB_PATH = DATA / "cepa.db"
EIF = dt.date(2026, 6, 1)  # entry into force

IND_TEXT = {
    "A": "Category A - duty eliminated from 1 June 2026",
    "B": "Category B - duty phased out, 0% from 1 June 2030",
    "C": "Category C - duty phased out, 0% from 1 June 2035",
    "X": "X - excluded from CEPA (old rate continues)",
    "E": "E - prohibited / restricted import in Oman (no preference)",
    "": "Not stated in the Oman Customs tariff - confirm with Oman Customs",
}

SYNONYMS = {"date": "dates fruit fresh dried", "jewelery": "jewellery", "phones": "smartphones telephones cellular", 
    "ghee": "butter fat oil milk", "butter": "butter fat milk", "tile": "ceramic flags paving tiles",
    "tiles": "ceramic flags paving tiles", "diesel": "gas oil diesel fuel", "petrol": "motor gasoline spirit light oils",
    "gasoline": "motor gasoline spirit light oils", "mobile": "smartphones telephones cellular", "phone": "smartphones telephones cellular",
    "laptop": "automatic data processing machines portable", "computer": "automatic data processing machines",
    "medicine": "medicaments medical human use", "medicines": "medicaments medical human use", "drug": "medicaments", "tablet": "medicaments",
    "fertiliser": "fertilizers fertilisers", "fertilizer": "fertilizers fertilisers", "car": "motor cars spark ignition passenger vehicles",
    "cars": "motor cars spark ignition passenger vehicles", "truck": "motor vehicles transport goods", "tyre": "tyres pneumatic rubber",
    "tire": "tyres pneumatic rubber", "pipe": "tubes pipes", "pipes": "tubes pipes", "frankincense": "olibanum gum resins",
    "chicken": "fowls gallus domesticus", "egg": "eggs birds", "beef": "bovine animals meat", "mutton": "sheep meat",
    "goat": "goats meat", "prawn": "shrimps prawns", "shrimp": "shrimps prawns", "tv": "television reception",
    "fridge": "refrigerators", "ac": "air conditioning machines", "steel": "iron steel", "jewelry": "jewellery",
    "gold": "gold jewellery", "cloth": "woven fabrics", "garment": "apparel clothing", "shirt": "shirts",
    "sugar": "cane beet sugar", "tea": "tea", "coffee": "coffee", "spice": "spices", "chilli": "capsicum pimenta",
    "onion": "onions", "potato": "potatoes", "cement": "portland cement", "marble": "marble travertine",
    "plastic": "plastics polymers", "pvc": "polymers vinyl chloride", "urea": "urea", "dates": "dates",
}
STOP = set("""a an the of for to in into from on at by with and or is are be what which how much duty duties tariff
tariffs rate rates cepa india indian oman omani export exports exporting exported exporter exporters import imports importing imported importer importers selling sell sold buying buy bought my our goods product
products item items hs code codes please tell me about can i does do will it under applicable applicability
customs agreement preferential preference eligible get pay year years percent percentage than less more
rule rules origin originating certificate certificates valid validity long how when where who why need needed
value addition added minimis de cumulation transit consignment proof document documents psr apply applies
explain mean means meaning kind type there any shipment ship shipping send sending will would should""".split())


def _tok(s: str) -> list[str]:
    out = []
    for w in re.findall(r"[a-z0-9]+", (s or "").lower()):
        if len(w) > 3 and w.endswith("ies"):
            w = w[:-3] + "y"
        elif len(w) > 3 and w.endswith("es") and not w.endswith("ses"):
            w = w[:-2]
        elif len(w) > 3 and w.endswith("s") and not w.endswith("ss"):
            w = w[:-1]
        out.append(w)
    return out


class BM25:
    def __init__(self, docs: list[str], k1=1.4, b=0.6):
        self.docs = [_tok(d) for d in docs]
        self.k1, self.b = k1, b
        self.avg = sum(map(len, self.docs)) / max(1, len(self.docs))
        self.inv: dict[str, list[tuple[int, int]]] = defaultdict(list)
        for i, d in enumerate(self.docs):
            for w, c in Counter(d).items():
                self.inv[w].append((i, c))
        n = len(self.docs)
        self.idf = {w: math.log(1 + (n - len(p) + 0.5) / (len(p) + 0.5)) for w, p in self.inv.items()}
        self.vocab = list(self.inv)

    def fix_typo(self, w: str) -> str | None:
        if w in self.inv:
            return w
        try:
            from rapidfuzz import process, fuzz
            m = process.extractOne(w, self.vocab, scorer=fuzz.ratio, score_cutoff=82)
            return m[0] if m else None
        except ImportError:
            return None

    def search(self, query: str, k=50) -> list[tuple[int, float]]:
        terms = [t for t in (self.fix_typo(w) for w in _tok(query)) if t]
        sc: dict[int, float] = defaultdict(float)
        hits: dict[int, int] = defaultdict(int)
        for t in set(terms):
            for i, c in self.inv.get(t, []):
                dl = len(self.docs[i])
                sc[i] += self.idf[t] * c * (self.k1 + 1) / (c + self.k1 * (1 - self.b + self.b * dl / self.avg))
                hits[i] += 1
        uniq = max(1, len(set(terms)))
        ranked = sorted(sc.items(), key=lambda kv: -(kv[1] * (0.5 + hits[kv[0]] / uniq)))
        return ranked[:k]


def years_since_eif(on: dt.date) -> int:
    return on.year - 2026 - (1 if (on.month, on.day) < (6, 1) else 0)


def _num(s) -> float | None:
    m = re.match(r"^\s*(\d+(?:\.\d+)?)\s*%?\s*$", str(s or ""))
    return float(m.group(1)) if m else None


def _dedupe_path(d: str) -> str:
    """'Rice > Semi-milled rice, whether or > Semi-milled rice, whether or not…' -> drop parts repeated by a later part."""
    parts = [p.strip() for p in (d or "").split(" > ") if p.strip()]
    keep = [p for i, p in enumerate(parts) if not any(q.lower().startswith(p.lower()) for q in parts[i + 1:])]
    return " > ".join(keep)


def _pct(v: float) -> str:
    """Print a rate like the website does: at most 2 decimals (halves rounded up, as JavaScript does), no trailing zeros."""
    from decimal import Decimal, ROUND_HALF_UP
    return f"{float(Decimal(v).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)):g}%"


def oman_cepa_duty(cat: str, general: str, on: dt.date, b2: str = "") -> str:
    """Duty Oman charges on Indian goods. Blank (or E only because restricted) lines where Annex 2B says A get 0% with a note."""
    base, b2a = _num(general), bool(re.fullmatch(r"A( \(HS6\))?", b2 or ""))
    if on < EIF:
        return f"{general} (CEPA starts 1 Jun 2026)"
    if cat == "A":
        return "0%"
    if cat == "" and b2a:
        return "0% (Annex 2B; check with Oman Customs)"
    if cat == "E" and b2a and (general or "").startswith("Restricted"):
        return "0% (after import approval)"
    if cat in ("B", "C") and base is not None:
        n = 5 if cat == "B" else 10
        return _pct(max(0.0, base * (n - 1 - years_since_eif(on)) / n)) + " (est.)"
    if cat in ("X", "E", ""):
        return f"{general or 'n/a'} (no CEPA preference)"
    return general or "n/a"


def india_cepa_duty(mod: str, mfn: str, on: dt.date) -> str:
    """Duty India charges on Omani goods, read from the Annex 2A modality text (same rules as engine.js)."""
    base, mod = _num(mfn), mod or ""
    if on < EIF:
        return f"{mfn} (CEPA starts 1 Jun 2026)"
    y = years_since_eif(on)
    q = " (within quota)" if "TRQ" in mod else ""
    wait = 5 if "moratorium" in mod else 0
    if mod.startswith("TEI"):
        return "0%" + q
    if mod.startswith("EXC"):
        return f"{mfn if base is None else _pct(base)} (excluded - MFN)"
    if base is None:
        return f"{mfn} - see schedule ({mod or 'n/a'})"
    m = re.match(r"TEP over (\d+) years", mod)
    if m:
        n = int(m.group(1))
        v = (base if y < wait else max(0.0, base * (n - 1 - y) / (n - wait))) if wait else max(0.0, base * (n - 1 - y) / n)
        return _pct(v) + " (est.)" + q
    m = re.match(r"TR of (\d+)% over (\d+) years", mod)
    if m:
        cut, n = int(m.group(1)) / 100, int(m.group(2))
        step = min(max(y + 1 - wait, 0), n - wait)
        return _pct(base * (1 - cut * step / (n - wait))) + " (est.)" + q
    m = re.match(r"TR to (\d+(?:\.\d+)?) ?% (?:over|in) (\d+) years", mod)
    if m:
        to, n = float(m.group(1)), int(m.group(2))
        if base <= to:
            return _pct(base) + q
        return _pct(max(to, base - (base - to) * min(y + 1, n) / n)) + " (est.)" + q
    m = re.match(r"TR to (\d+(?:\.\d+)?) ?%", mod) or re.match(r"TRI upto (\d+(?:\.\d+)?)%", mod)
    if m:
        return _pct(min(base, float(m.group(1)))) + q
    m = re.match(r"TRI of (\d+)%", mod)
    if m:
        return _pct(base * (1 - int(m.group(1)) / 100)) + q
    return f"{_pct(base)} MFN - {mod} (see schedule)"


RULEW = re.compile(r"^(certificat\w*|issu\w*|export\w*|import\w*|qualif\w*|product\w*|good|goods|cepa|origin\w*|valid\w*|long|after|before|minimis|rule\w*|need\w*|get|use|used|document\w*|proof|my|our|can|does|do|transit|ship\w*|direct|value|addition|add|cumulat\w*|packing|repack\w*|label\w*|retrospect\w*|day|days|month|months|india|oman|indian|omani|mean|means|meaning|stand\w*|via|through|route|dubai|uae|third|country|countries|transship\w*|tranship\w*|method|calculat\w*|ctsh|cth|cc|wo|va|percent\w*|minimum|ingredient\w*|material\w*|input\w*|declaration|exporter\w*|importer\w*|customs|verification|verify|record\w*|keep|kept|explain\w*|build\w*|down|up|work\w*|how)$")

ROO_KB = [
    ("origin|originat|qualif|eligible", "Origin criteria (Art. 3.3)",
     "Goods qualify if wholly obtained in India/Oman (Art. 3.4) or if they meet the Product Specific Rule (PSR) in Annex 3B for their HS code."),
    ("value add|value-add|va |build|calculat", "Value addition (Art. 3.3)",
     "Build-down: (FOB - value of non-originating materials) / FOB x 100. Build-up: (originating materials + direct labour + direct overhead) / FOB x 100. Final manufacture must take place in the exporting country."),
    ("de minimis|minimis|small amount", "De minimis (Art. 3.5)",
     "Non-originating materials that fail the tariff-shift rule are allowed if they are <= 10% of FOB/Ex-Works value (textiles Ch. 50-63: < 10% by weight or value)."),
    ("minimal|insufficient|packing|repack|labell", "Minimal operations (Art. 3.6)",
     "Preservation, repacking, cleaning, simple combining, labelling, cutting to length etc. do NOT give origin."),
    ("cumulat", "Bilateral cumulation (Art. 3.7)", "Materials originating in the other Party count as originating."),
    ("transit|direct consign|via|transship|tranship", "Direct consignment (Art. 3.12)",
     "Ship directly, or through third countries only under customs control with no operations other than unloading/reloading/preservation."),
    ("certificate|coo|proof|document|valid|retrospect|after export|issued after", "Certificate of Origin (Art. 3.13-3.14)",
     "CEPA Certificate of Origin in English (paper or electronic with QR code), valid 12 months from issue, one import declaration per certificate; issued before or within 5 working days of export, or retrospectively within 12 months. India issues e-COOs via trade.gov.in ('India Oman CEPA'). Oman Customs also asks for the commercial invoice, bill of lading and a request for preferential treatment."),
    ("psr|wo\\b|cth|ctsh|\\bcc\\b|tariff shift|change in tariff", "PSR codes (Annex 3B)",
     "WO = wholly obtained; CC = change of chapter (2-digit); CTH = change of heading (4-digit); CTSH = change of sub-heading (6-digit); VA x% = minimum value addition; 'Melt and pour' for iron & steel 7206-7229."),
    ("anti-dumping|anti dumping|dumping", "Anti-dumping",
     "CEPA does not remove GCC anti-dumping duties. Oman's tariff lists producer-specific anti-dumping rates for ceramic tiles (HS 6907), including Indian producers."),
]


MODES = {"oman": {"1": "Serving clients in Oman from India", "2": "Clients from Oman coming to India", "3": "Setting up in Oman", "4": "Sending staff from India to Oman"},
         "india": {"1": "Serving clients in India from Oman", "2": "Clients from India coming to Oman", "3": "Setting up in India", "4": "Sending staff from Oman to India"}}
ABBR = {"ca": "accounting chartered accountant", "cpa": "accounting", "it": "computer software", "hr": "personnel recruitment",
        "ai": "computer software", "bpo": "call centre", "epc": "engineering construction", "mro": "repair maintenance"}
SSTOP = set("""owned own fully full wholly can could firm firms set setting open opening company office branch subsidiary ownership
equity fdi foreign investment invest investor licence license practice practise visa work permit stay
transferee transferees professional professionals employee employees staff hire mode market access national treatment sector supplier
suppliers business businesses allowed allow percent maximum limit cap send move relocate deploy people engineers indian omani long
india oman""".split())
SERV_RE = re.compile(r"\b(services?|insurance|insurers?|banking|banks?|accounting|accountancy|auditing|consultancy|consulting|set ?up|setting up|open(ing)? an? |company|firm|office|branch|subsidiary|own(ership)?|equity|fdi|foreign investment|invest(ment|or)?|licen[cs]e|practi[cs]e|consult\w*|visa|work permit|stay|transferee|professionals?|employees?|staff|hire|mode [1-4]|market access|national treatment|sector|outsourc\w*|freelanc\w*)\b")
MOB_RE = re.compile(r"\b(visa|work permit|how long can|stay|business visitors?|transferees?|ict|mobility|relocat\w*|deploy\w*|contractual service|send (my )?(staff|employees|engineers|people)|move (staff|people|employees)|work (in|at) (oman|india)|working (in|at) (oman|india)|jobs? in (oman|india)|nurses?|doctors?|engineers?|workers?|labou?rers?|technicians?|accountants?|teachers?)\b")
GOODS_RE = re.compile(r"\b(duty|duties|tariff|hs ?code|import duty|anti-dumping|rule of origin|certificate of origin|export(ing)? (of )?goods)\b")


class CepaEngine:
    def __init__(self, db_path: Path = DB_PATH):
        self.con = sqlite3.connect(db_path, check_same_thread=False)
        self.con.row_factory = sqlite3.Row
        self.oman = [dict(r) for r in self.con.execute("SELECT * FROM oman")]
        self.india = [dict(r) for r in self.con.execute("SELECT * FROM india")]
        self.psr = [dict(r) for r in self.con.execute("SELECT * FROM psr")]
        self.top100 = [dict(r) for r in self.con.execute("SELECT * FROM top100 ORDER BY sno")]
        self.bm_oman = BM25([r["search_text"] for r in self.oman])
        self.sv = json.loads((DATA / "services.json").read_text(encoding="utf-8"))
        self.bm_sv = {}
        for m in ("india", "oman"):
            lst = [x for x in self.sv["sectors"] if x["market"] == m]
            self.bm_sv[m] = (lst, BM25([" ".join([x["sector"], x["sector"], x["section"], x["cpc"], x["keywords"], x["keywords"], " ".join(x["conditions"])]) for x in lst]))
        self.bm_india = BM25([r["search_text"] for r in self.india])

    # ------------------------------------------------------------- formatting
    def _oman_row(self, r: dict, on: dt.date) -> dict:
        h = r["hs12"]
        b2 = r["cat_2b"] or (r["cat_2b_hs6"] and f"{r['cat_2b_hs6']} (HS6)") or ""
        via = bool(re.fullmatch(r"A( \(HS6\))?", b2)) and (r["ind"] == "" or (r["ind"] == "E" and (r["general_duty"] or "").startswith("Restricted")))
        cat = "A" if via else r["ind"]
        return {
            "direction": "oman", "hs": f"{h[:4]}.{h[4:6]}.{h[6:8]}.{h[8:10]}.{h[10:]}", "hs_raw": h,
            "description": _dedupe_path(r["description"]), "category": cat or "-", "category_meaning": IND_TEXT.get(cat, cat),
            "normal_duty": r["general_duty"] or "-", "cepa_duty": oman_cepa_duty(r["ind"], r["general_duty"], on, b2),
            "cepa_applies": cat in ("A", "B", "C"), "via_annex_2b": via, "annex_2b": b2 or "-",
            "cross_check": r["cross_check"], "additional_duty": r["additional_duty"], "psr": r["psr_rule"],
            "psr_ref": r["psr_code"], "source": f"Oman Customs Tariff 2026, p.{r['page']}",
        }

    def _india_row(self, r: dict, on: dt.date) -> dict:
        h = r["hs8"]
        desc = r["description"] or ""
        if r["context"] and (len(desc) < 25 or desc.lower().startswith("other")):
            desc = f"{r['context']} > {desc}"
        return {
            "direction": "india", "hs": f"{h[:4]}.{h[4:6]}.{h[6:]}", "hs_raw": h, "description": desc,
            "category": r["modality"] or "see PDF", "category_meaning": r["cepa_type"],
            "normal_duty": (r["mfn"] + "%") if _num(r["mfn"]) is not None and "%" not in r["mfn"] else r["mfn"],
            "cepa_duty": india_cepa_duty(r["modality"], r["mfn"], on),
            "cepa_applies": r["cepa_type"] not in ("Excluded", "See PDF"), "annex_2b": "", "cross_check": "",
            "additional_duty": "", "psr": r["psr_rule"], "psr_ref": r["psr_code"],
            "source": f"CEPA Annex 2A (India), p.{r['page']}",
        }

    # ------------------------------------------------------------------ search
    def search(self, query: str, direction: str = "oman", on: dt.date | None = None, limit: int = 50) -> list[dict]:
        on = on or dt.date.today()
        q = (query or "").strip()
        rows, bm, fmt, key = (self.oman, self.bm_oman, self._oman_row, "hs12") if direction == "oman" else \
                             (self.india, self.bm_india, self._india_row, "hs8")
        digits = re.sub(r"[\s.\-]", "", q)
        if digits.isdigit() and len(digits) >= 2:
            res = [r for r in rows if r[key].startswith(digits)]
            k = len(digits)
            while not res and k > 4:
                k -= 2
                res = [r for r in rows if r[key].startswith(digits[:k])]
            return [fmt(r, on) for r in res[:limit]]
        words = [w for w in re.findall(r"[a-z0-9]+", q.lower())]
        expanded = " ".join(words + [SYNONYMS[w] for w in words if w in SYNONYMS])
        return [fmt(rows[i], on) for i, _ in bm.search(expanded, limit)]

    def search_within(self, hs: str, terms: str, direction: str, on: dt.date, limit: int = 8) -> list[dict]:
        base = self.search(hs, direction, on, 400)
        if not base:
            return self.search(terms, direction, on, limit)
        want = set(_tok(" ".join([terms] + [SYNONYMS.get(w, "") for w in terms.split()])))
        base.sort(key=lambda r: -len(want & set(_tok(r["description"]))))
        return base[:limit]

    def detail(self, hs: str, on: dt.date | None = None) -> dict:
        on = on or dt.date.today()
        hs = re.sub(r"\D", "", hs)
        om = [self._oman_row(r, on) for r in self.oman if r["hs12"].startswith(hs[:8])]
        ind = [self._india_row(r, on) for r in self.india if r["hs8"].startswith(hs[:6])]
        return {"oman": om[:40], "india": ind[:40]}

    # -------------------------------------------------------------- services
    def search_services(self, q: str, market: str = "oman", limit: int = 20) -> list[dict]:
        lst, bm = self.bm_sv[market]
        q = (q or "").strip()
        if not q:
            return lst[:limit]
        q = re.sub(r"\binsurance (company|companies|firm|business|insurer)\b|\binsurers?\b", "life non-life reinsurance insurance", q, flags=re.I)
        words = " ".join(ABBR.get(w, w) for w in re.findall(r"[a-z0-9]+", q.lower())).split()
        words = [w for w in words if w not in SSTOP or w == "accountant"]
        exp = " ".join(words + [SYNONYMS[w] for w in words if w in SYNONYMS])
        return [lst[i] for i, _ in bm.search(exp, limit)]

    def ask_services(self, question: str) -> dict:
        ql = question.lower()
        m = re.search(r"\b(?:in|into|to|enter(?:ing)?|within)\s+(india|oman)\b", ql)
        mk = m.group(1) if m else ("india" if re.search(r"omani (company|firm|supplier|bank|investor|professional|business)", ql)
                                   else "oman" if re.search(r"indian (company|firm|supplier|bank|investor|professional|business|ca|engineer|doctor)", ql)
                                   else "india" if re.search(r"\bindia\b", ql) and not re.search(r"\boman\b", ql)
                                   else "oman" if re.search(r"\boman\b", ql) and not re.search(r"\bindia\b", ql) else None)
        market = mk or "oman"
        mob = bool(MOB_RE.search(ql))
        qi = re.sub(r"\binsurance (company|companies|firm|business|insurer)\b|\binsurers?\b", "life non-life reinsurance insurance", ql)
        terms = " ".join(w for w in (ABBR.get(x, x) for x in re.findall(r"[a-z]+", qi)) if w not in STOP and w not in SSTOP and len(w) > 2)
        res = self.search_services(terms, market, 6) if terms else []
        who = "Indian service suppliers in Oman" if market == "oman" else "Omani service suppliers in India"
        L, M = [], self.sv["mobility"][market]
        if res:
            t = res[0]
            MODE, place = MODES[market], ("Oman" if market == "oman" else "India")
            L += [f"**{who} - best match: {t['sector']}** ({t['cpc']})", f"Ownership / setting up in {place}: **{t['ownership']}**.",
                  "  \n".join(f"{MODE[k]}: {t['ma'][k]}" for k in "1234")]
            nt = [k for k in "1234" if t["nt"].get(k) not in (None, "None", t["ma"][k]) and not t["nt"][k].startswith("Unbound except as in the horizontal")]
            if nt:
                L.append("Treatment conditions: " + "; ".join(f"{MODE[k]}: {t['nt'][k]}" for k in nt))
            if t["conditions"]:
                L.append("Also note: " + " ".join(t["conditions"]))
            L.append(f"Source: Annex {'8B (Oman)' if market == 'oman' else '8A (India)'}, page {t['page']}.")
        if mob or not res:
            L.append(f"**{M['title']}:**  \n" + "  \n".join(f"- {c['name']}: {c['stay']}. {c['who']}" for c in M["categories"]))
            if mob:
                L.append("Procedure (Annex 8C): " + " ".join(self.sv["mobility"]["procedure"]))
        else:
            L.append("People: " + "; ".join(f"{c['name']} ({c['stay']})" for c in M["categories"]) + ".")
        if not mk:
            L.append("_Showing Indian suppliers in Oman. Ask 'in India' for Omani suppliers in India._")
        L.append("_Services commitments set the minimum openness; licensing and local laws still apply. Not legal advice._")
        return {"answer": "\n\n".join(L), "engine": "offline", "kind": "services", "market": market, "services": res,
                "results": [], "direction": market, "date": dt.date.today().isoformat(), "mobility": M}

    # ------------------------------------------------------------------ AI
    def _intent(self, q: str) -> dict:
        ql = q.lower()
        to_india = bool(re.search(r"into india|to india|india import|import(ing)? (in|into|to) india|from oman|omani (good|product|export)|india'?s duty|duty in india|indian customs|indian (importers?|buyers?)|india (duty|tariff|charge)|indian (duty|tariff)|omani (?!customs|duty|tariff|rate)[a-z]+", ql))
        to_oman = bool(re.search(r"to oman|into oman|in oman|oman import|export(ing)? to oman|from india|oman'?s duty|oman customs|oman (duty|tariff|charge)|indian (?!customs|duty|tariff|rate|import|buyer)[a-z]+", ql))
        direction = "india" if to_india and not to_oman else "oman"
        year = re.search(r"\b(20[2-4]\d)\b", ql)
        on = dt.date(int(year.group(1)), 6, 2) if year else dt.date.today()
        code = re.search(r"\b(\d{4}(?:[.\s]?\d{2}){0,4})\b", q)
        hs = re.sub(r"\D", "", code.group(1)) if code and not (year and code.group(1) == year.group(1)) else ""
        roo = [(t, a) for pat, t, a in ROO_KB if re.search(pat, ql)]
        if len(roo) > 1:
            roo = [(t, a) for t, a in roo if not t.startswith("Origin criteria")]
        terms = [w for w in re.findall(r"[a-z]+", ql) if w not in STOP and len(w) > 2]
        # a rules question with no product in it gets only the rules text (same word list as engine.js)
        if roo and not hs and all(RULEW.match(w) for w in terms):
            terms = []
        return {"direction": direction, "on": on, "hs": hs, "roo": roo, "terms": " ".join(terms),
                "both": not to_india and not to_oman}

    def ask(self, question: str) -> dict:
        ql = question.lower()
        if (SERV_RE.search(ql) or MOB_RE.search(ql)) and not GOODS_RE.search(ql) and not re.search(r"\b\d{4}", ql):
            out = self.ask_services(question)
            if os.environ.get("ANTHROPIC_API_KEY"):
                llm = self._llm(question, {"on": dt.date.today(), "direction": out["market"], "roo": []},
                                [{"services_sector": x} for x in out["services"][:4]] + [{"mobility": out["mobility"]}])
                if llm:
                    out.update(answer=llm, engine="claude")
            return out
        it = self._intent(question)
        if it["hs"] and it["terms"]:
            results = self.search_within(it["hs"], it["terms"], it["direction"], it["on"], 8)
        elif it["hs"] or it["terms"]:
            results = self.search(it["hs"] or it["terms"], it["direction"], it["on"], 8)
        else:
            results = []
        answer = self._compose(question, it, results)
        llm = self._llm(question, it, results) if os.environ.get("ANTHROPIC_API_KEY") else None
        return {"answer": llm or answer, "engine": "claude" if llm else "offline",
                "results": results, "direction": it["direction"], "date": it["on"].isoformat(),
                "rules": [{"topic": t, "text": a} for t, a in it["roo"]]}

    def _compose(self, question: str, it: dict, res: list[dict]) -> str:
        on = it["on"].strftime("%d %b %Y")
        lines = []
        if res:
            top = res[0]
            same = [r for r in res if r["hs_raw"][:6] == top["hs_raw"][:6]]
            if it["direction"] == "oman":
                cats = sorted({r["category"] for r in same})
                lines.append(f"**Indian goods into Oman - best match: HS {top['hs']}**  \n{top['description']}")
                head = (f"Yes, CEPA applies: {top['category_meaning']}." if top["cepa_applies"]
                        else f"No CEPA benefit: {top['category_meaning']}.")
                lines.append(f"{head}  \nOld Rate (Pre-CEPA): {top['normal_duty']}  \n"
                             f"New Rate (Post-CEPA) on {on}: **{top['cepa_duty']}**")
                if len(cats) > 1:
                    lines.append(f"Note: lines under HS {top['hs'][:7]} have different categories ({', '.join(cats)}) - check the exact 12-digit code.")
                if top["additional_duty"]:
                    lines.append(f"Warning: {top['additional_duty']}. CEPA does not remove anti-dumping duties.")
                if top["cross_check"] and not top["cross_check"].startswith(("Match", "Oman prohibits")):
                    lines.append(f"Cross-check flag: {top['cross_check']} - confirm with Oman Customs.")
            else:
                lines.append(f"**Omani goods into India - best match: HS {top['hs']}**  \n{top['description']}")
                lines.append(f"India's treatment: {top['category']} ({top['category_meaning']}).  \n"
                             f"Old Rate (Pre-CEPA, MFN): {top['normal_duty']}  \nNew Rate (Post-CEPA) on {on}: **{top['cepa_duty']}**")
            ref = f" ({top['psr_ref']})" if top["psr_ref"] else ""
            lines.append(f"Rule of origin{ref}: **{top['psr']}** - plus a CEPA certificate of origin.")
            if len(res) > 1:
                lines.append("Other matches below.")
            if it["both"]:
                lines.append("_Showing India -> Oman exports. Ask 'import into India' for India's duty on Omani goods._")
        elif not it["roo"]:
            lines.append("I couldn't find that product. Try an HS code (e.g. 1006.30) or a simpler product name.")
        for t, a in it["roo"]:
            lines.append(f"**{t}:** {a}")
        if res and "(est.)" in res[0]["cepa_duty"]:
            lines.append("_Phased rates are estimates._")
        return "\n\n".join(lines)

    def _llm(self, question: str, it: dict, res: list[dict]) -> str | None:
        """Optional: Claude writes the answer from retrieved records only."""
        ctx = {"date": it["on"].isoformat(), "direction": it["direction"], "records": res[:8],
               "rules_of_origin": [{"topic": t, "text": a} for t, a in it["roo"]]}
        body = {
            "model": os.environ.get("CEPA_LLM_MODEL", "claude-sonnet-5-5"), "max_tokens": 700,
            "system": ("You are a trade assistant for the India-Oman CEPA (goods tariffs, rules of origin, services and mobility). Answer ONLY from the JSON records provided. "
                       "Quote HS codes, categories and duty rates exactly as given; say when a rate is an estimate; "
                       "mention anti-dumping or cross-check warnings if present; if records don't answer, say so. "
                       "Be concise and practical. Not legal advice."),
            "messages": [{"role": "user", "content": f"Question: {question}\n\nRecords:\n{json.dumps(ctx)[:12000]}"}],
        }
        try:
            req = urllib.request.Request("https://api.anthropic.com/v1/messages", data=json.dumps(body).encode(),
                                         headers={"x-api-key": os.environ["ANTHROPIC_API_KEY"],
                                                  "anthropic-version": "2023-06-01", "content-type": "application/json"})
            with urllib.request.urlopen(req, timeout=40) as r:
                data = json.loads(r.read())
            return "".join(b.get("text", "") for b in data.get("content", [])) or None
        except Exception:
            return None  # fall back to offline answer

    def stats(self) -> dict:
        c = Counter(r["ind"] for r in self.oman)
        return {"oman_lines": len(self.oman), "india_lines": len(self.india), "oman_categories": dict(c),
                "review_items": sum(1 for r in self.oman if not r["cross_check"].startswith(("Match", "Oman prohibits"))),
                "anti_dumping_lines": sum(1 for r in self.oman if r["additional_duty"]),
                "llm": bool(os.environ.get("ANTHROPIC_API_KEY"))}

    def review_items(self) -> list[dict]:
        on = dt.date.today()
        return [self._oman_row(r, on) for r in self.oman if not r["cross_check"].startswith(("Match", "Oman prohibits"))]
