"""Run: python -m pytest -q   (or: python tests/test_app.py)"""
import datetime as dt, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from engine import CepaEngine, oman_cepa_duty, india_cepa_duty
from app import app

E = CepaEngine()
C = app.test_client()

def test_counts_match_official_figures():
    s = E.stats()
    assert s["oman_lines"] > 14000 and s["india_lines"] == 12556
    excl = sum(1 for r in E.india if r["cepa_type"] == "Excluded")
    assert round((12556 - excl) / 12556 * 100, 2) == 77.79          # Govt of India figure

def test_hs_code_search_oman():
    r = E.search("1006.30", "oman")[0]
    assert r["hs_raw"].startswith("100630") and r["category"] == "A" and r["cepa_duty"] == "0%"

def test_text_search_finds_ghee_category_c():
    r = E.search("ghee", "oman")[0]
    assert r["hs_raw"].startswith("040590") and r["category"] == "C"

def test_typo_tolerance():
    assert E.search("basmatti rise", "oman")[0]["hs_raw"].startswith("1006")

def test_phasing_estimates():
    assert oman_cepa_duty("B", "5%", dt.date(2026, 7, 1)) == "4% (est.)"
    assert oman_cepa_duty("B", "5%", dt.date(2030, 6, 1)).startswith("0%")
    assert oman_cepa_duty("C", "5%", dt.date(2035, 6, 1)).startswith("0%")
    assert oman_cepa_duty("A", "5%", dt.date(2026, 6, 1)) == "0%"
    assert india_cepa_duty("TEI", "30", dt.date(2027, 1, 1)) == "0%"
    assert india_cepa_duty("EXC", "30", dt.date(2027, 1, 1)).startswith("30%")
    assert india_cepa_duty("TR of 50% over 5 years", "10", dt.date(2031, 6, 1)) == "5% (est.)"

def test_anti_dumping_flagged_for_tiles():
    a = E.ask("ceramic floor tiles from India to Oman")
    assert "nti-dumping" in a["answer"]

def test_direction_detection_india():
    a = E.ask("Duty on Omani dates imported into India")
    assert a["direction"] == "india" and a["results"][0]["hs_raw"].startswith("0804")

def test_rules_of_origin_question():
    a = E.ask("How long is the certificate of origin valid?")
    assert "12 months" in a["answer"] and not a["results"]

def test_psr_lookup():
    assert E.search("100630", "oman")[0]["psr"] == "WO"
    assert "3.5%" in E.ask("rule of origin for HS 7113 gold jewellery")["results"][0]["psr"]

def test_services_ownership():
    assert E.search_services("accounting", "oman")[0]["ownership"].startswith("Foreign equity up to 100%")
    assert "49%" in E.search_services("life insurance", "india")[0]["ownership"]
    assert "50 beds" in E.search_services("hospital", "oman")[0]["ownership"]

def test_services_questions_route_correctly():
    a = E.ask("Can an Indian CA firm set up 100% owned in Oman?")
    assert a["kind"] == "services" and a["market"] == "oman" and "Accounting" in a["answer"]
    b = E.ask("Can an Omani bank open a branch in India?")
    assert b["market"] == "india" and "Banking" in b["answer"]
    c = E.ask("How long can my engineers stay in Oman?")
    assert "4 years" in c["answer"] and "180 days" in c["answer"]
    assert E.ask("duty on ghee in 2029").get("kind") != "services"

def test_api_endpoints():
    assert C.get("/").status_code == 200
    assert C.get("/api/search?q=040721&direction=oman").json[0]["category"] == "C"
    assert C.post("/api/ask", json={"question": "duty on urea into India"}).json["direction"] == "india"
    assert len(C.get("/api/top100").json) == 100
    assert C.get("/download/master").status_code == 200
    assert C.get("/health").json["ok"]
    assert C.get("/api/services?q=software&market=oman").json[0]["sector"].startswith("Computer")
    assert "categories" in C.get("/api/mobility").json["oman"]

if __name__ == "__main__":
    import pytest; sys.exit(pytest.main([__file__, "-q"]))
