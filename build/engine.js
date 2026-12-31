// CEPA engine (browser version) - mirrors engine.py: BM25 search, typo fix, duty phasing, offline assistant.
// =====================================================================
// CEPA ENGINE - the "brain" of the India-Oman CEPA Simplifier.
// Everything here runs inside the visitor's browser; nothing is sent anywhere.
// Sections:  1. Reference tables   2. Text helpers   3. Search engine (BM25)
//            4. Duty calculations  5. Services & mobility   6. Data loading
//            7. Goods search       8. The AI assistant (understand -> retrieve -> answer)
// The whole engine is wrapped in one function so its internals stay private;
// only the functions listed in the final "return" can be used by the page.
// =====================================================================
const CEPA = (() => {
  // ---- 1. REFERENCE TABLES -------------------------------------------------
  // CEPA entry into force: 1 June 2026 (months count from 0, so 5 = June).
  const EIF = new Date(Date.UTC(2026, 5, 1));
  // Plain-English meaning of each India category code used in the Oman Customs tariff.
  const IND_TEXT = {A:"Category A - duty eliminated from 1 June 2026", B:"Category B - duty phased out, 0% from 1 June 2030",
    C:"Category C - duty phased out, 0% from 1 June 2035", X:"X - excluded from CEPA (old rate continues)",
    E:"E - prohibited / restricted import in Oman (no preference)", "":"Not stated in the Oman Customs tariff - confirm with Oman Customs"};
  // Everyday words -> official tariff wording, so "ghee" also searches "butter fat oil milk".
  // Add a line here to teach the search a new word.
  const SYN = {date:"dates fruit fresh dried",jewelery:"jewellery",phones:"smartphones telephones cellular",ghee:"butter fat oil milk",butter:"butter fat milk",tile:"ceramic flags paving tiles",tiles:"ceramic flags paving tiles",
    diesel:"gas oil diesel fuel",petrol:"motor gasoline spirit light oils",gasoline:"motor gasoline spirit light oils",
    mobile:"smartphones telephones cellular",phone:"smartphones telephones cellular",laptop:"automatic data processing machines portable",
    computer:"automatic data processing machines",medicine:"medicaments medical human use",medicines:"medicaments medical human use",
    drug:"medicaments",tablet:"medicaments",fertiliser:"fertilizers fertilisers",fertilizer:"fertilizers fertilisers",
    car:"motor cars spark ignition passenger vehicles",cars:"motor cars spark ignition passenger vehicles",truck:"motor vehicles transport goods",
    tyre:"tyres pneumatic rubber",tire:"tyres pneumatic rubber",pipe:"tubes pipes",pipes:"tubes pipes",frankincense:"olibanum gum resins",
    chicken:"fowls gallus domesticus",egg:"eggs birds",beef:"bovine animals meat",mutton:"sheep meat",goat:"goats meat",
    prawn:"shrimps prawns",shrimp:"shrimps prawns",tv:"television reception",fridge:"refrigerators",ac:"air conditioning machines",
    steel:"iron steel",jewelry:"jewellery",gold:"gold jewellery precious excluding",cloth:"woven fabrics",garment:"apparel clothing",shirt:"shirts",
    sugar:"cane beet sugar",spice:"spices",chilli:"capsicum pimenta",onion:"onions",potato:"potatoes",cement:"portland cement",
    marble:"marble travertine",plastic:"plastics polymers",pvc:"polymers vinyl chloride"};
  // Words ignored when working out what product a question is about.
  const STOP = new Set(`a an the of for to in into from on at by with and or is are be what which how much duty duties tariff
tariffs rate rates cepa india indian oman omani export exports exporting exported exporter exporters import imports importing imported importer importers selling sell sold buying buy bought my our goods product
products item items hs code codes please tell me about can i does do will it under applicable applicability
customs agreement preferential preference eligible get pay year years percent percentage than less more
rule rules origin originating certificate certificates valid validity long how when where who why need needed
value addition added minimis de cumulation transit consignment proof document documents psr apply applies
explain mean means meaning kind type there any shipment ship shipping send sending will would should`.split(/\s+/));
  // Rules-of-origin knowledge base: [words that trigger it, title, answer] (from CEPA Chapter 3).
  const ROO_KB = [
    [/origin|originat|qualif|eligible/, "Origin criteria (Art. 3.3)", "Goods qualify if wholly obtained in India/Oman (Art. 3.4) or if they meet the Product Specific Rule (PSR) in Annex 3B for their HS code."],
    [/value add|value-add|va |build|calculat/, "Value addition (Art. 3.3)", "Build-down: (FOB - value of non-originating materials) / FOB x 100. Build-up: (originating materials + direct labour + direct overhead) / FOB x 100. Final manufacture must take place in the exporting country."],
    [/de minimis|minimis|small amount/, "De minimis (Art. 3.5)", "Non-originating materials that fail the tariff-shift rule are allowed if they are <= 10% of FOB/Ex-Works value (textiles Ch. 50-63: < 10% by weight or value)."],
    [/minimal|insufficient|packing|repack|labell/, "Minimal operations (Art. 3.6)", "Preservation, repacking, cleaning, simple combining, labelling, cutting to length etc. do NOT give origin."],
    [/cumulat/, "Bilateral cumulation (Art. 3.7)", "Materials originating in the other Party count as originating."],
    [/transit|direct consign|via|transship|tranship/, "Direct consignment (Art. 3.12)", "Ship directly, or through third countries only under customs control with no operations other than unloading/reloading/preservation."],
    [/certificate|coo|proof|document|valid|retrospect|after export|issued after/, "Certificate of Origin (Art. 3.13-3.14)", "CEPA Certificate of Origin in English (paper or electronic with QR code), valid 12 months from issue, one import declaration per certificate; issued before or within 5 working days of export, or retrospectively within 12 months. India issues e-COOs via trade.gov.in ('India Oman CEPA'). Oman Customs also asks for the commercial invoice, bill of lading and a request for preferential treatment."],
    [/psr|wo\b|cth|ctsh|\bcc\b|tariff shift|change in tariff/, "PSR codes (Annex 3B)", "WO = wholly obtained; CC = change of chapter (2-digit); CTH = change of heading (4-digit); CTSH = change of sub-heading (6-digit); VA x% = minimum value addition; 'Melt and pour' for iron & steel 7206-7229."],
    [/anti-dumping|anti dumping|dumping/, "Anti-dumping", "CEPA does not remove GCC anti-dumping duties. Oman's tariff lists producer-specific anti-dumping rates for ceramic tiles (HS 6907), including Indian producers."],
  ];

  // ---- 2. TEXT HELPERS -------------------------------------------------------
  // tok: split text into lower-case words and strip simple plurals ("tiles" -> "tile").
  const tok = s => (String(s || "").toLowerCase().match(/[a-z0-9]+/g) || []).map(w =>
    w.length > 3 && w.endsWith("ies") ? w.slice(0, -3) + "y" :
    w.length > 3 && w.endsWith("es") && !w.endsWith("ses") ? w.slice(0, -2) :
    w.length > 3 && w.endsWith("s") && !w.endsWith("ss") ? w.slice(0, -1) : w);

  // lev: Levenshtein distance = how many letter edits turn word a into word b (for typo correction).
  function lev(a, b) {
    const m = a.length, n = b.length; if (Math.abs(m - n) > 2) return 99;
    let prev = Array.from({length: n + 1}, (_, j) => j);
    for (let i = 1; i <= m; i++) { const cur = [i];
      for (let j = 1; j <= n; j++) cur.push(Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)));
      prev = cur; }
    return prev[n];
  }

  // ---- 3. SEARCH ENGINE (BM25) ---------------------------------------------
  // BM25 is the ranking formula used by classic search engines. A tariff line scores higher when it
  // contains more of the question's words, when those words are rare in the tariff, and when its
  // description is short. The constructor builds an "inverted index": word -> list of lines containing it.
  class BM25 {
    constructor(docs, k1 = 1.4, b = 0.6) {
      this.k1 = k1; this.b = b; this.docs = docs.map(tok); this.inv = new Map();
      let tot = 0;
      this.docs.forEach((d, i) => { tot += d.length; const c = new Map(); d.forEach(w => c.set(w, (c.get(w) || 0) + 1));
        c.forEach((n, w) => { if (!this.inv.has(w)) this.inv.set(w, []); this.inv.get(w).push([i, n]); }); });
      this.avg = tot / Math.max(1, docs.length); const N = docs.length; this.idf = new Map();
      this.inv.forEach((p, w) => this.idf.set(w, Math.log(1 + (N - p.length + 0.5) / (p.length + 0.5))));
      this.vocab = [...this.inv.keys()];
    }
    // fix: if a word is not in the tariff vocabulary, replace it with the closest real word (typo tolerance).
    fix(w) {
      if (this.inv.has(w)) return w;
      let best = null, bd = 99;
      for (const v of this.vocab) { if (v[0] !== w[0]) continue; const d = lev(w, v); if (d < bd) { bd = d; best = v; } }
      const ratio = best ? 1 - bd / Math.max(w.length, best.length) : 0;
      return ratio >= 0.8 || (bd <= 1 && w.length >= 4) ? best : null;
    }
    // complete: the most common tariff words that start with what has been typed so far ("polyp" -> "polypropylene").
    complete(prefix, n = 3) {
      if (prefix.length < 3) return [];
      return this.vocab.filter(v => v.startsWith(prefix)).sort((a, b) => this.inv.get(b).length - this.inv.get(a).length).slice(0, n);
    }
    // search: score every line that contains at least one query word; return the best k (line number, score).
    search(q, k = 50) {
      const terms = [...new Set(tok(q).map(w => this.fix(w)).filter(Boolean))];
      const sc = new Map(), hits = new Map();
      for (const t of terms) for (const [i, c] of this.inv.get(t) || []) {
        const dl = this.docs[i].length;
        sc.set(i, (sc.get(i) || 0) + this.idf.get(t) * c * (this.k1 + 1) / (c + this.k1 * (1 - this.b + this.b * dl / this.avg)));
        hits.set(i, (hits.get(i) || 0) + 1);
      }
      const u = Math.max(1, terms.length);
      return [...sc.entries()].sort((a, b) => b[1] * (0.5 + hits.get(b[0]) / u) - a[1] * (0.5 + hits.get(a[0]) / u)).slice(0, k);
    }
  }

  // ---- 4. DUTY CALCULATIONS ---------------------------------------------------
  // num: read "5%" or "5" as the number 5 (or null for text like "Prohibited").
  // fmt: print a number as a percentage.  yrs: full CEPA years completed on a date (years start each 1 June).
  // today: the user's own calendar date, as a UTC midnight (the date maths below reads UTC fields)
  const today = () => { const d = new Date(); return new Date(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate())); };
  const num = s => { const m = String(s ?? "").match(/^\s*(\d+(?:\.\d+)?)\s*%?\s*$/); return m ? parseFloat(m[1]) : null; };
  const fmt = v => `${+v.toFixed(2)}%`;
  const yrs = on => on.getUTCFullYear() - 2026 - ((on.getUTCMonth() < 5) ? 1 : 0);
  // omanDuty: duty Oman charges on Indian goods on a given date.
  //   A -> 0% from 1 June 2026.  B -> 5 equal yearly cuts, 0% from 1 June 2030.  C -> 10 cuts, 0% from 1 June 2035.
  //   X / E / blank -> no CEPA preference, normal duty applies. B and C in-between values are estimates.
  //   Where the Oman Customs tariff leaves the line blank, or marks it E only because the import is restricted,
  //   but Annex 2B (the treaty schedule) gives category A, the treaty's 0% is shown with a note.
  function omanDuty(cat, gen, on, b2) {
    const base = num(gen), b2A = /^A( \(HS6\))?$/.test(b2 || "");
    if (on < EIF) return `${gen} (CEPA starts 1 Jun 2026)`;
    if (cat === "A") return "0%";
    if (cat === "" && b2A) return "0% (Annex 2B; check with Oman Customs)";
    if (cat === "E" && b2A && /^Restricted/.test(gen || "")) return "0% (after import approval)";
    if ((cat === "B" || cat === "C") && base !== null) { const n = cat === "B" ? 5 : 10; return fmt(Math.max(0, base * (n - 1 - yrs(on)) / n)) + " (est.)"; }
    if (["X", "E", ""].includes(cat)) return `${gen || "n/a"} (no CEPA preference)`;
    return gen || "n/a";
  }
  // indiaDuty: duty India charges on Omani goods, read from the modality text in Annex 2A:
  //   TEI = immediate elimination, TEP over N years = phased to 0, TR of X% over N years = partial reduction,
  //   EXC = excluded (MFN applies). Moratorium lines keep the full rate for the first 5 years.
  function indiaDuty(mod, mfn, on) {
    const base = num(mfn); mod = mod || "";
    if (on < EIF) return `${mfn} (CEPA starts 1 Jun 2026)`;
    const y = yrs(on);
    const q = /TRQ/.test(mod) ? " (within quota)" : "";          // the CEPA rate applies only inside the quota
    const wait = mod.includes("moratorium") ? 5 : 0;                     // 5-year wait before the first cut
    if (mod.startsWith("TEI")) return "0%" + q;
    if (mod.startsWith("EXC")) return `${base === null ? mfn : fmt(base)} (excluded - MFN)`;
    if (base === null) return `${mfn} - see schedule (${mod || "n/a"})`;
    let m = mod.match(/^TEP over (\d+) years/);
    if (m) { const n = +m[1]; const v = wait ? (y < wait ? base : Math.max(0, base * (n - 1 - y) / (n - wait))) : Math.max(0, base * (n - 1 - y) / n); return fmt(v) + " (est.)" + q; }
    m = mod.match(/^TR of (\d+)% over (\d+) years/);
    if (m) { const cut = m[1] / 100, n = +m[2], step = Math.min(Math.max(y + 1 - wait, 0), n - wait); return fmt(base * (1 - cut * step / (n - wait))) + " (est.)" + q; }
    m = mod.match(/^TR to (\d+(?:\.\d+)?) ?% (?:over|in) (\d+) years/);          // cut from the MFN rate down to X% in N yearly steps
    if (m) { const to = +m[1], n = +m[2]; if (base <= to) return fmt(base) + q; return fmt(Math.max(to, base - (base - to) * Math.min(y + 1, n) / n)) + " (est.)" + q; }
    m = mod.match(/^TR to (\d+(?:\.\d+)?) ?%/);                                   // cut to X% (with minimum import price / quota)
    if (m) return fmt(Math.min(base, +m[1])) + q;
    m = mod.match(/^TRI upto (\d+(?:\.\d+)?)%/);                                  // immediate cut to at most X%
    if (m) return fmt(Math.min(base, +m[1])) + q;
    m = mod.match(/^TRI of (\d+)%/);                                              // immediate cut by X%
    if (m) return fmt(base * (1 - m[1] / 100)) + q;
    return `${fmt(base)} MFN - ${mod} (see schedule)`;
  }

  // ---- 5. SERVICES & MOBILITY --------------------------------------------------
  // D = goods data, bmO / bmI = search indexes for Oman / India tariffs, SV = services data, bmS = services indexes.
  let D, bmO, bmI, SV, bmS = {};
  // what each "mode" means, with the countries named: oman = Indian suppliers in Oman, india = Omani suppliers in India
  const MODES = {oman: {"1": "Serving clients in Oman from India", "2": "Clients from Oman coming to India", "3": "Setting up in Oman", "4": "Sending staff from India to Oman"},
                 india: {"1": "Serving clients in India from Oman", "2": "Clients from India coming to Oman", "3": "Setting up in India", "4": "Sending staff from Oman to India"}};
  // Build one services search index per market (Oman's commitments, India's commitments).
  function initServices(sv) {
    SV = sv; SV.sectors.forEach((x, i) => x.id = i);
    for (const m of ["india", "oman"]) {
      const list = SV.sectors.filter(x => x.market === m);
      bmS[m] = {list, bm: new BM25(list.map(x => [x.sector, x.sector, x.section, x.cpc, x.keywords, x.keywords, x.conditions.join(" ")].join(" ")))};
    }
  }
  // Short forms people type, expanded before searching ("CA firm" -> accounting).
  const ABBR = {ca: "accounting chartered accountant", cpa: "accounting", it: "computer software", hr: "personnel recruitment", ai: "computer software", bpo: "call centre", epc: "engineering construction", mro: "repair maintenance"};
  // searchServices: find the services sectors that best match a question, in one market.
  function searchServices(q, market = "oman", limit = 20) {
    const {list, bm} = bmS[market]; q = String(q || "").trim();
    if (!q) return list.slice(0, limit);
    q = q.replace(/\binsurance (company|companies|firm|business|insurer)\b|\binsurers?\b/gi, "life non-life reinsurance insurance"); // an insurance company is direct insurance, not the auxiliary services
    const words = (q.toLowerCase().match(/[a-z0-9]+/g) || []).map(w => ABBR[w] || w).join(" ").split(" ").filter(w => !SSTOP.has(w) || w === "accountant");
    const exp = words.concat(words.filter(w => SYN[w]).map(w => SYN[w])).join(" ");
    return bm.search(exp, limit).map(([i]) => list[i]);
  }
  // Patterns that tell the assistant a question is about SERVICES, about MOBILITY (people), or about GOODS.
  const SERV_RE = /\b(services?|insurance|insurers?|banking|banks?|accounting|accountancy|auditing|consultancy|consulting|set ?up|setting up|open(ing)? an? |company|firm|office|branch|subsidiary|own(ership)?|equity|fdi|foreign investment|invest(ment|or)?|licen[cs]e|practi[cs]e|consult\w*|visa|work permit|stay|transferee|professionals?|employees?|staff|hire|mode [1-4]|market access|national treatment|sector|outsourc\w*|freelanc\w*)\b/;
  const MOB_RE = /\b(visa|work permit|how long can|stay|business visitors?|transferees?|ict|mobility|relocat\w*|deploy\w*|contractual service|send (my )?(staff|employees|engineers|people)|move (staff|people|employees)|work (in|at) (oman|india)|working (in|at) (oman|india)|jobs? in (oman|india)|nurses?|doctors?|engineers?|workers?|labou?rers?|technicians?|accountants?|teachers?)\b/;
  const GOODS_RE = /\b(duty|duties|tariff|hs ?code|import duty|anti-dumping|rule of origin|certificate of origin|export(ing)? (of )?goods)\b/;
  // serviceMarket: work out which country's market the question is about ("in Oman" -> oman).
  function serviceMarket(ql) {
    const m = ql.match(/\b(?:in|into|to|enter(?:ing)?|within)\s+(india|oman)\b/);
    if (m) return m[1];
    if (/omani (company|firm|supplier|bank|investor|professional|business)/.test(ql)) return "india";
    if (/indian (company|firm|supplier|bank|investor|professional|business|ca|engineer|doctor)/.test(ql)) return "oman";
    const i = /\bindia\b/.test(ql), o = /\boman\b/.test(ql);   // only one country named: the question is about that market
    return i && !o ? "india" : o && !i ? "oman" : null;
  }
  // askServices: the assistant's answer for a services or mobility question:
  // best-matching sector -> ownership limit -> the four modes of supply -> conditions -> who can travel and for how long.
  function askServices(question) {
    const ql = question.toLowerCase(); const mk = serviceMarket(ql); const market = mk || "oman";
    const mob = MOB_RE.test(ql);
    const terms = (ql.replace(/\binsurance (company|companies|firm|business|insurer)\b|\binsurers?\b/g, "life non-life reinsurance insurance").match(/[a-z]+/g) || []).map(w => ABBR[w] || w).filter(w => !STOP.has(w) && !SSTOP.has(w) && w.length > 2).join(" ");
    const res = terms ? searchServices(terms, market, 6) : [];
    const who = market === "oman" ? "Indian service suppliers in Oman" : "Omani service suppliers in India";
    const L = [];
    if (res.length) {
      const t = res[0]; const MODE = MODES[market];
      L.push(`**${who} - best match: ${t.sector}** (${t.cpc})`);
      L.push(`Ownership / setting up in ${market === "oman" ? "Oman" : "India"}: **${t.ownership}**.`);
      L.push(["1","2","3","4"].map(k => `${MODE[k]}: ${t.ma[k]}`).join("  \n"));
      const nt = ["1","2","3","4"].filter(k => t.nt[k] && t.nt[k] !== "None" && t.nt[k] !== t.ma[k] && !t.nt[k].startsWith("Unbound except as in the horizontal"));
      if (nt.length) L.push("Treatment conditions: " + nt.map(k => `${MODE[k]}: ${t.nt[k]}`).join("; "));
      if (t.conditions.length) L.push("Also note: " + t.conditions.join(" "));
      L.push(`Source: Annex ${market === "oman" ? "8B (Oman)" : "8A (India)"}, page ${t.page}.`);
    }
    if (mob || !res.length) {
      const M = SV.mobility[market];
      L.push(`**${M.title}:**  \n` + M.categories.map(c => `- ${c.name}: ${c.stay}. ${c.who}`).join("  \n"));
      if (mob) L.push("Procedure (Annex 8C): " + SV.mobility.procedure.join(" "));
    } else {
      const M = SV.mobility[market];
      L.push("People: " + M.categories.map(c => `${c.name} (${c.stay})`).join("; ") + ".");
    }
    if (!mk) L.push("_Showing Indian suppliers in Oman. Ask 'in India' for Omani suppliers in India._");
    L.push("_Services commitments set the minimum openness; licensing and local laws still apply. Not legal advice._");
    return {answer: L.join("\n\n"), engine: "offline", kind: "services", market, mob, guessed: !mk, services: res, results: [], direction: market, date: today().toISOString().slice(0, 10)};
  }
  // Words that describe the question rather than the sector ("set up", "ownership"), ignored when searching sectors.
  const SSTOP = new Set("owned own fully full wholly can could firm firms set setting open opening company firm office branch subsidiary own ownership equity fdi foreign investment invest investor licence license practice practise visa work permit stay transferee transferees professional professionals employee employees staff hire mode market access national treatment sector supplier suppliers business businesses allowed allow percent maximum limit cap send move relocate deploy people engineers indian omani long india oman".split(" "));
  // ---- 6. DATA LOADING ------------------------------------------------------------
  // init: called once when the page opens, with the unpacked dataset. Builds all search indexes in memory.
  // Oman lines are searchable by their own description, the Annex 2B wording and India's wording for the same HS6.
  function init(data) {
    D = data;
    if (data.S) initServices(data.S);
    const ind6 = new Map();
    for (const r of D.I) { const k = r[0].slice(0, 6); if (r[1] && r[1].toLowerCase() !== "other") ind6.set(k, ((ind6.get(k) || "") + " " + r[1]).slice(0, 300)); }
    const H = D.H || {}, hs = c => (H[c.slice(0, 6)] || "") + " " + (H[c.slice(0, 4)] || "");   // standard HS 2022 wording
    bmO = new BM25(D.O.map(r => r[1] + " " + (D.B8[r[0].slice(0, 8)] || "") + " " + (ind6.get(r[0].slice(0, 6)) || "") + " " + hs(r[0])));
    bmI = new BM25(D.I.map(r => r[1] + " " + r[2] + " " + hs(r[0])));
  }
  // oRow / iRow: turn one compact data row into a readable result (HS code with dots, category meaning,
  // normal duty, CEPA duty on the chosen date, rule of origin, warnings and the source page).
  // Oman row = [hs12, description, general duty, IND category, Annex 2B category, cross-check, anti-dumping note, rule, rule ref, page]
  // group = standard HS 2022 six-digit description; detail = the national tariff-line wording when it reads cleanly;
  // official = the text exactly as read from the PDF (shown in the detail window).
  const grp = h => (D.H || {})[h.slice(0, 6)] || (D.H || {})[h.slice(0, 4)] || "";
  const desc = (h, detail, official) => { const g = grp(h); return g ? g + (detail ? ` - ${detail}` : "") : official; };
  const oRow = (r, on) => { const h = r[0], b2A = /^A( \(HS6\))?$/.test(r[4] || ""), viaB2 = b2A && (r[3] === "" || (r[3] === "E" && /^Restricted/.test(r[2] || ""))), cat = viaB2 ? "A" : r[3];
    return {direction: "oman", hs: `${h.slice(0,4)}.${h.slice(4,6)}.${h.slice(6,8)}.${h.slice(8,10)}.${h.slice(10)}`, hs_raw: h,
    description: desc(h, r[10], r[1]), group: grp(h), detail: r[10] || "", official: r[1], heading: (D.H || {})[h.slice(0, 4)] || "", category: cat || "-", category_meaning: IND_TEXT[cat] ?? cat, normal_duty: r[2] || "-", cepa_duty: omanDuty(r[3], r[2], on, r[4]),
    cepa_applies: ["A","B","C"].includes(cat), via_annex_2b: viaB2, annex_2b: r[4] || "-", cross_check: r[5], additional_duty: r[6], psr: D.rules[r[7]], psr_ref: D.refs[r[8]],
    source: `Oman Customs Tariff 2026, p.${r[9]}`}; };
  // India row = [hs8, description, context, MFN, modality, type, rule, rule ref, page]
  const iRow = (r, on) => { const h = r[0]; let desc = r[1];
    if (r[2] && (desc.length < 25 || desc.toLowerCase().startsWith("other"))) desc = `${r[2]} > ${desc}`;
    return {direction: "india", hs: `${h.slice(0,4)}.${h.slice(4,6)}.${h.slice(6)}`, hs_raw: h, description: (grp(h) ? grp(h) + (r[9] ? ` - ${r[9]}` : "") : desc),
      group: grp(h), detail: r[9] || "", official: desc, heading: (D.H || {})[h.slice(0, 4)] || "", category: r[4] || "see PDF",
      category_meaning: r[5], normal_duty: num(r[3]) !== null && !r[3].includes("%") ? r[3] + "%" : r[3], cepa_duty: indiaDuty(r[4], r[3], on),
      cepa_applies: !["Excluded", "See PDF"].includes(r[5]), annex_2b: "", cross_check: "", additional_duty: "", psr: D.rules[r[6]], psr_ref: D.refs[r[7]],
      source: `CEPA Annex 2A (India), p.${r[8]}`}; };

  // ---- 7. GOODS SEARCH -----------------------------------------------------------
  // search: if the query is digits it is an HS code -> return every line starting with it (shortening the code
  // if nothing matches). Otherwise it is a product name -> add synonyms and rank with BM25.
  function search(q, direction = "oman", on = today(), limit = 50) {
    const rows = direction === "oman" ? D.O : D.I, bm = direction === "oman" ? bmO : bmI, f = direction === "oman" ? oRow : iRow;
    q = String(q || "").trim(); const digits = q.replace(/[\s.\-]/g, "");
    if (/^\d{2,}$/.test(digits)) {
      let k = digits.length, res = rows.filter(r => r[0].startsWith(digits));
      while (!res.length && k > 4) { k -= 2; res = rows.filter(r => r[0].startsWith(digits.slice(0, k))); }
      return res.slice(0, limit).map(r => f(r, on));
    }
    const words = q.toLowerCase().match(/[a-z0-9]+/g) || [];
    const exp = words.concat(words.filter(w => SYN[w]).map(w => SYN[w])).join(" ");
    return bm.search(exp, limit).map(([i]) => f(rows[i], on));
  }
  // suggest: the short list under the goods search box. 3+ digits = codes that start with them, in code order;
  // 3+ letters = the best product-name matches. Each item is just the code and its description.
  function suggest(q, direction = "oman", limit = 40) {
    const rows = direction === "oman" ? D.O : D.I, f = direction === "oman" ? oRow : iRow, now = today();
    q = String(q || "").trim(); const digits = q.replace(/[\s.\-]/g, "");
    let hits = [];
    if (/^\d{3,}$/.test(digits)) hits = rows.filter(r => r[0].startsWith(digits)).slice(0, limit).map(r => f(r, now));
    else if ((q.match(/[a-z]/gi) || []).length >= 3) {
      // the last word may still be half-typed: complete it from the tariff's own words and the everyday-word list
      const bm = direction === "oman" ? bmO : bmI, words = q.toLowerCase().match(/[a-z0-9]+/g) || [], last = words.pop() || "";
      const done = bm.inv.has(last) || SYN[last];
      const extra = done ? [last] : [...Object.keys(SYN).filter(k => k.startsWith(last)).slice(0, 2), ...bm.complete(last, 3)];
      hits = extra.length ? search([...words, ...extra].join(" "), direction, now, limit) : search(q, direction, now, limit);
    }
    return hits.map(r => ({hs: r.hs, hs_raw: r.hs_raw, description: r.description}));
  }
  // chapters: how many tariff lines each 2-digit HS chapter has, for "browse by chapter".
  function chapters(direction = "oman") {
    const c = {}; for (const r of (direction === "oman" ? D.O : D.I)) { const k = r[0].slice(0, 2); c[k] = (c[k] || 0) + 1; }
    return c;
  }
  // searchWithin: an HS code AND words ("7113 gold jewellery") -> lines under that code, ordered by the words.
  function searchWithin(hs, terms, direction, on, limit = 8) {
    const base = search(hs, direction, on, 400); if (!base.length) return search(terms, direction, on, limit);
    const want = new Set(tok([terms, ...terms.split(" ").map(w => SYN[w] || "")].join(" ")));
    return base.map(r => [r, tok(r.description).filter(w => want.has(w)).length]).sort((a, b) => b[1] - a[1]).slice(0, limit).map(x => x[0]);
  }
  // ---- 8. THE AI ASSISTANT -------------------------------------------------------
  // intent = UNDERSTAND the question: direction (into India or into Oman), year, HS code, rules-of-origin topics,
  // and the remaining product words.
  function intent(q) {
    const ql = q.toLowerCase();
    const toI = /into india|to india|india import|import(ing)? (in|into|to) india|from oman|omani (good|product|export)|india'?s duty|duty in india|indian customs|indian (importers?|buyers?)|india (duty|tariff|charge)|indian (duty|tariff)|omani (?!customs|duty|tariff|rate)[a-z]+/.test(ql);
    const toO = /to oman|into oman|in oman|oman import|export(ing)? to oman|from india|oman'?s duty|oman customs|oman (duty|tariff|charge)|indian (?!customs|duty|tariff|rate|import|buyer)[a-z]+/.test(ql);
    const y = ql.match(/\b(20[2-4]\d)\b/);
    const on = y ? new Date(Date.UTC(+y[1], 5, 2)) : (ONDATE || today());
    const code = q.match(/\b(\d{4}(?:[.\s]?\d{2}){0,4})\b/);
    const hs = code && !(y && code[1] === y[1]) ? code[1].replace(/\D/g, "") : "";
    let roo = ROO_KB.filter(([p]) => p.test(ql)).map(([, t, a]) => [t, a]);
    if (roo.length > 1) roo = roo.filter(([t]) => !t.startsWith("Origin criteria")); // keep the specific topic first
    const terms = (ql.match(/[a-z]+/g) || []).filter(w => !STOP.has(w) && w.length > 2).join(" ");
    return {direction: toI && !toO ? "india" : "oman", on, hs, roo, terms, both: !toI && !toO};
  }
  // ask = the assistant's entry point. Services/mobility questions go to askServices; otherwise
  // UNDERSTAND (intent) -> RETRIEVE (search) -> ANSWER (compose). Every number comes from a retrieved record.
  // ask(question, on): on = the date chosen on screen (default: today on the user's clock)
  let ONDATE = null;
  function ask(question, on) {
    ONDATE = on || null; question = String(question || "");
    const ql = question.toLowerCase();
    if (SV && (SERV_RE.test(ql) || MOB_RE.test(ql)) && !GOODS_RE.test(ql) && !/\b\d{4}/.test(ql)) return askServices(question);
    const it = intent(question);
    // a rules question with no product in it ("can a certificate be issued after export?") gets only the rules text
    const RULEW = /^(certificat\w*|issu\w*|export\w*|import\w*|qualif\w*|product\w*|good|goods|cepa|origin\w*|valid\w*|long|after|before|minimis|rule\w*|need\w*|get|use|used|document\w*|proof|my|our|can|does|do|transit|ship\w*|direct|value|addition|add|cumulat\w*|packing|repack\w*|label\w*|retrospect\w*|day|days|month|months|india|oman|indian|omani|mean|means|meaning|stand\w*|via|through|route|dubai|uae|third|country|countries|transship\w*|tranship\w*|method|calculat\w*|ctsh|cth|cc|wo|va|percent\w*|minimum|ingredient\w*|material\w*|input\w*|declaration|exporter\w*|importer\w*|customs|verification|verify|record\w*|keep|kept|explain\w*|build\w*|down|up|work\w*|how)$/;
    if (it.roo.length && !it.hs && it.terms.split(" ").every(w => !w || RULEW.test(w))) it.terms = "";
    const res = it.hs && it.terms ? searchWithin(it.hs, it.terms, it.direction, it.on, 8)
      : (it.hs || it.terms) ? search(it.hs || it.terms, it.direction, it.on, 8) : [];
    return {answer: compose(it, res), engine: "offline", kind: "goods", results: res, direction: it.direction, date: it.on.toISOString().slice(0, 10), roo: it.roo.map(([t]) => t), both: it.both};
  }
  // compose = write the answer from the top match: CEPA applies or not, normal vs CEPA duty on the date,
  // mixed categories under one HS code, anti-dumping warning, cross-check flag, rule of origin, and caveats.
  function compose(it, res) {
    const on = it.on.toLocaleDateString("en-GB", {day: "2-digit", month: "short", year: "numeric", timeZone: "UTC"}); const L = [];
    if (res.length) { const t = res[0]; const same = res.filter(r => r.hs_raw.slice(0, 6) === t.hs_raw.slice(0, 6));
      if (it.direction === "oman") { const cats = [...new Set(same.map(r => r.category))].sort();
        L.push(`**Indian goods into Oman - best match: HS ${t.hs}**  \n${t.description}`);
        L.push((t.cepa_applies ? `Yes, CEPA applies: ${t.category_meaning}.` : `No CEPA benefit: ${t.category_meaning}.`) +
                `  \nOld Rate (Pre-CEPA): ${t.normal_duty}  \nNew Rate (Post-CEPA) on ${on}: **${t.cepa_duty}**`);
        if (cats.length > 1) L.push(`Note: lines under HS ${t.hs.slice(0, 7)} have different categories (${cats.join(", ")}) - check the exact 12-digit code.`);
        if (t.additional_duty) L.push(`Warning: ${t.additional_duty}. CEPA does not remove anti-dumping duties.`);
        if (t.cross_check && !/^(Match|Oman prohibits)/.test(t.cross_check)) L.push(`Cross-check flag: ${t.cross_check} - confirm with Oman Customs.`);
      } else {
        L.push(`**Omani goods into India - best match: HS ${t.hs}**  \n${t.description}`);
        L.push(`India's treatment: ${t.category} (${t.category_meaning}).  \nOld Rate (Pre-CEPA, MFN): ${t.normal_duty}  \nNew Rate (Post-CEPA) on ${on}: **${t.cepa_duty}**`);
      }
      L.push(`Rule of origin${t.psr_ref ? ` (${t.psr_ref})` : ""}: **${t.psr}** - plus a CEPA certificate of origin.`);
      if (res.length > 1) L.push("Other matches below.");
      if (it.both) L.push("_Showing India -> Oman exports. Ask 'import into India' for India's duty on Omani goods._");
    } else if (!it.roo.length) L.push("I couldn't find that product. Try an HS code (e.g. 1006.30) or a simpler product name.");
    for (const [t, a] of it.roo) L.push(`**${t}:** ${a}`);
    if (res.length && /\(est\.\)/.test(res[0].cepa_duty)) L.push("_Phased rates are estimates._");
    return L.join("\n\n");
  }
  // stats / review: figures for the home screen and the list of lines where two official sources disagree.
  const stats = () => { const c = {}; D.O.forEach(r => c[r[3]] = (c[r[3]] || 0) + 1);
    return {oman_lines: D.O.length, india_lines: D.I.length, cats: c,
      review: D.O.filter(r => !/^(Match|Oman prohibits)/.test(r[5])).length, ad: D.O.filter(r => r[6]).length}; };
  const review = () => D.O.filter(r => !/^(Match|Oman prohibits)/.test(r[5])).map(r => oRow(r, today()));
  // The only functions the page can call (everything else above stays private).
  return {init, search, suggest, chapters, ask, stats, review, searchServices, get services() { return SV; }, get audit() { return D.Q || []; }, get psr() { return D.psr; }, get top() { return D.top; }};
})();
if (typeof module !== "undefined") module.exports = CEPA;
