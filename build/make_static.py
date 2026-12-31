"""Rebuild the one-file browser app (docs/index.html) from data/cepa.db.
Run after updating the database:  python build/make_static.py
"""
import base64, gzip, json, sqlite3
from pathlib import Path
R = Path(__file__).resolve().parents[1]
c = sqlite3.connect(R / "data/cepa.db"); c.row_factory = sqlite3.Row
q = lambda s: [dict(r) for r in c.execute(s)]
rules = sorted({r["psr_rule"] for r in q("select psr_rule from oman union select psr_rule from india")})
refs = sorted({r["psr_code"] for r in q("select psr_code from oman union select psr_code from india")})
ri, fi = {r: i for i, r in enumerate(rules)}, {r: i for i, r in enumerate(refs)}
import sys; sys.path.insert(0, str(R / "build"))
from descriptions import HS, oman_detail, india_detail          # clean, readable descriptions (see descriptions.py)
B2T = {r["hs8"]: r["desc"] for r in q("select hs8, desc from annex_2b")} if c.execute("select name from sqlite_master where name='annex_2b'").fetchone() else {}
oman_rows = q("select * from oman"); per8 = {}
for r in oman_rows: per8[r["hs8"]] = per8.get(r["hs8"], 0) + 1
# Oman row = [hs12, official text, old rate, IND category, Annex 2B category, cross-check, anti-dumping, rule, rule ref, page, detail]
O = [[r["hs12"], r["description"], r["general_duty"], r["ind"], r["cat_2b"] or (r["cat_2b_hs6"] and r["cat_2b_hs6"] + " (HS6)") or "",
      r["cross_check"], r["additional_duty"], ri[r["psr_rule"]], fi[r["psr_code"]], r["page"],
      oman_detail(r["description"].split(" > ")[-1], B2T.get(r["hs8"], ""), per8[r["hs8"]] > 1)] for r in oman_rows]
# India row = [hs8, description, context, old rate (MFN), modality, type, rule, rule ref, page, detail]
I = [[r["hs8"], r["description"] or "", r["context"] or "", r["mfn"], r["modality"] or "", r["cepa_type"], ri[r["psr_rule"]], fi[r["psr_code"]], r["page"],
      india_detail(r["description"])] for r in q("select * from india")]
# Standard HS 2022 descriptions for every chapter, heading and sub-heading that occurs in the data.
used = {r[0][:k] for r in O + I for k in (2, 4, 6)}
H = {k: v for k, v in HS.items() if k in used}
top = q("select * from top100 order by sno")
B8 = {r["hs8"]: r["desc"].strip(" -") for r in q("select hs8, desc from annex_2b")} if c.execute("select name from sqlite_master where name='annex_2b'").fetchone() else {}
data = {"O": O, "I": I, "rules": rules, "refs": refs, "psr": q("select * from psr"), "top": top, "B8": B8, "H": H,
        "S": json.loads((R / "data/services.json").read_text(encoding="utf-8"))}
# Language files: English plus every reviewed translation in build/i18n (ar, hi, te, ta, ml, kn).
L = {}
for code in ["en", "ar", "te", "ta", "ml", "kn", "hi"]:
    f = R / "build/i18n" / f"{code}.json"
    if f.exists():
        L[code] = json.loads(f.read_text(encoding="utf-8"))
        if code == "en": L[code].pop("svc", None)   # English services text is already in the data
data["L"] = L
b64 = base64.b64encode(gzip.compress(json.dumps(data, separators=(",", ":"), ensure_ascii=False).encode(), 9, mtime=0)).decode()
engine = (R / "build/engine.js").read_text(encoding="utf-8").replace('if (typeof module !== "undefined") module.exports = CEPA;', "")
page = (R / "build/template.html").read_text(encoding="utf-8").replace("%%DATA%%", b64).replace("%%ENGINE%%", engine)
for p in (R / "docs/index.html", R / "CEPA_Tariff_Assistant.html", R / "index.html"):
    p.write_text(page, encoding="utf-8")
# A copy for reading the code: identical except the data block is replaced by a note (this copy does not run).
note = f"[ {len(b64) // 1000} KB of gzip-compressed, base64-encoded CEPA data removed here so the code is easy to read. The working file is index.html. ]"
(R / "index_readable.html").write_text(page.replace(b64, note), encoding="utf-8")
print("rebuilt", len(page) // 1024, "KB")
