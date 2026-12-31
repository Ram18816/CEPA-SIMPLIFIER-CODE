"""
India-Oman CEPA Tariff Assistant - Flask web app.

Run:   python app.py            (opens http://localhost:5000)
Prod:  waitress-serve --port=5000 app:app   |   docker build -t cepa . && docker run -p 5000:5000 cepa
Optional LLM answers: set ANTHROPIC_API_KEY (and optionally CEPA_LLM_MODEL).
"""
import datetime as dt
import os
import threading
import webbrowser

from pathlib import Path

from flask import Flask, jsonify, request, send_from_directory

from engine import DATA, CepaEngine

app = Flask(__name__)
engine = CepaEngine()


def _date():
    try:
        return dt.date.fromisoformat(request.args.get("date") or request.json.get("date"))  # type: ignore[union-attr]
    except Exception:
        return dt.date.today()


DOCS = Path(__file__).resolve().parent / "docs"


@app.get("/")
def index():
    # The same one-file app used on GitHub Pages; it calls /api/ask when Claude mode is on.
    return send_from_directory(DOCS, "index.html")


def _limit(default: int, most: int) -> int:
    """Read ?limit= safely: a missing or bad value gives the default instead of an error."""
    try:
        return max(1, min(int(request.args.get("limit", default)), most))
    except (TypeError, ValueError):
        return default


@app.get("/api/services")
def api_services():
    return jsonify(engine.search_services(request.args.get("q", ""), request.args.get("market", "oman"),
                                          _limit(20, 100)))


@app.get("/api/mobility")
def api_mobility():
    return jsonify(engine.sv["mobility"])


@app.get("/api/search")
def api_search():
    q = request.args.get("q", "")
    direction = request.args.get("direction", "oman")
    limit = _limit(50, 500)
    return jsonify(engine.search(q, direction, _date(), limit))


@app.post("/api/ask")
def api_ask():
    q = (request.json or {}).get("question", "").strip()
    if not q:
        return jsonify({"error": "empty question"}), 400
    return jsonify(engine.ask(q[:500]))


@app.get("/api/detail/<hs>")
def api_detail(hs):
    digits = "".join(c for c in hs if c.isdigit())
    if len(digits) < 4:
        return jsonify({"error": "give an HS code of at least 4 digits"}), 400
    return jsonify(engine.detail(digits, _date()))


@app.get("/api/top100")
def api_top100():
    return jsonify(engine.top100)


@app.get("/api/review")
def api_review():
    return jsonify(engine.review_items())


@app.get("/api/psr")
def api_psr():
    return jsonify(engine.psr)


@app.get("/api/stats")
def api_stats():
    return jsonify(engine.stats())


@app.get("/download/master")
def download_master():
    return send_from_directory(DATA, "CEPA_Master.xlsx", as_attachment=True)


@app.get("/health")
def health():
    return {"ok": True}


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    # On your own PC the tool listens only to this computer. Hosting platforms set PORT and need 0.0.0.0.
    host = os.environ.get("HOST") or ("0.0.0.0" if os.environ.get("PORT") else "127.0.0.1")
    if not os.environ.get("NO_BROWSER"):
        threading.Timer(1.2, lambda: webbrowser.open(f"http://localhost:{port}")).start()
    import socket, urllib.request
    with socket.socket() as s:                       # port in use: is it this tool, or another program?
        if s.connect_ex(("127.0.0.1", port)) == 0:
            try:
                ours = b'"ok"' in urllib.request.urlopen(f"http://127.0.0.1:{port}/health", timeout=2).read()
            except Exception:
                ours = False
            print(f"The tool is already running: open http://localhost:{port} in your browser." if ours else
                  f"Port {port} is used by another program (on a Mac this is often AirPlay Receiver). "
                  f"Start the tool on another port, for example:  PORT=5050 (Mac/Linux) or set PORT=5050 (Windows).")
            raise SystemExit(0)
    try:
        from waitress import serve
        print(f"CEPA Tariff Assistant running on http://localhost:{port}  (Ctrl+C to stop)")
        serve(app, host=host, port=port)
    except ImportError:
        app.run(host=host, port=port)
