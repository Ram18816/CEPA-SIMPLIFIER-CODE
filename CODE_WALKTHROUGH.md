# Code walkthrough: index.html

The live site, https://ram18816.github.io/CEPA-SIMPLIFIER/, is one file: `index.html` (1.4 MB).
Most of that file is a compressed data block (the tariff data and seven language files), so it is hard to read
directly. Read these instead:

| Read this | What it is |
|---|---|
| `index_readable.html` | Exactly `index.html` with the data block replaced by a one-line note, so you can scroll the code (1093 lines). It does not run. |
| `build/engine.js` | The engine on its own, with comments (372 lines). |
| `build/template.html` | The page on its own, with comments, and two placeholders where the build inserts the engine and the data. |
| `build/make_static.py` | The build script that produces `index.html`. |
| `build/i18n/` | The seven language files, the translation checks and the review logs. |

Line numbers below refer to `index_readable.html`.

## The file in four parts

| Lines | Part | Language | What it does |
|---|---|---|---|
| 8–36, plus a `<style>` block beside each part | Styling | CSS | Colour tokens set once in `:root` (light) and again for dark mode; Arabic font and right-to-left support; each part of the page keeps its own styles next to its HTML |
| 37–313 | Page structure | HTML | Header with the language drop-down (top right) and six tabs, the India ⇄ Oman direction bar, one `<section>` per tab, the detail dialog |
| 314–317 | The data | gzip + base64 inside `<script type="text/plain">` | The whole CEPA dataset and the language files; the browser stores it but never runs it |
| 318–692 | The engine | JavaScript | Search, typo correction, duty maths, services search, the AI assistant |
| 694–1091 | Screen logic, languages and start-up | JavaScript | Translates every label, connects buttons to the engine, unpacks the data when the page opens |

## 1. Page structure (HTML, lines 37–313)

Each tab is a `<section class="panel">`: `p-ask`, `p-goods`, `p-svc` (services & people), `p-roo` (rules of origin),
`p-top` and `p-about`. Clicking a tab gives the chosen panel the class `on` and writes its name after `#` in the
address, so a tab can be bookmarked or shared. The teal bar is the direction switch (India ➜ Oman or Oman ➜ India)
that every tab uses. The language drop-down sits in the top-right corner. Words on screen are not typed into the HTML for
good: an element with `data-i="key"` gets its text from the chosen language file, and `data-i-ph="key"` its
placeholder.

## 2. The data block (lines 314–317)

The data is JSON: 14,310 Oman tariff lines, 12,556 India lines, 175 rules of origin, 79 services sectors, mobility
rules, the top-100 exports and the seven language files (`L`). It is compressed with gzip and encoded as base64 text,
because an HTML file can only carry text. `type="text/plain"` tells the browser to store it, not run it.

Each tariff line is stored as a short list instead of named fields, to save space. An Oman row is
`[hs12, description, general duty, IND category, Annex 2B category, cross-check, anti-dumping note, rule index, rule ref index, page]`.

## 3. The engine (JavaScript, lines 318–692)

The engine is wrapped in one function, `const CEPA = (() => { … })()`, so its internals stay private. The page can
only call what it returns: `init`, `search`, `ask`, `stats`, `review`, `searchServices`, `services`, `psr`, `top`.

| Section | Lines | Key names | In plain words |
|---|---|---|---|
| 1. Reference tables | 330–371 | `EIF`, `IND_TEXT`, `SYN`, `STOP`, `ROO_KB` | Entry-into-force date, meaning of A/B/C/X/E, everyday words mapped to tariff words ("ghee" → "butter fat oil milk"), words to ignore, rules-of-origin answers |
| 2. Text helpers | 372–388 | `tok`, `lev` | Split text into words, strip plurals; count letter edits between two words |
| 3. Search engine | 389–429 | `class BM25`, `fix`, `search` | Builds an index (word → lines that contain it) and ranks lines by the BM25 formula; `fix` corrects typos by finding the nearest real word |
| 4. Duty calculations | 430–479 | `omanDuty`, `indiaDuty` | Duty on any date from the category (Oman) or modality text (India) |
| 5. Services & mobility | 480–550 | `searchServices`, `askServices`, `SERV_RE`, `MOB_RE` | Sector search, and the assistant's answer for services and visa questions |
| 6. Data loading | 551–583 | `init`, `oRow`, `iRow` | Builds all search indexes once; turns a compact row into a readable result |
| 7. Goods search | 584–625 | `search`, `searchWithin` | Digits = HS code (prefix match); words = product name (synonyms + BM25) |
| 8. The AI assistant | 626–691 | `intent`, `ask`, `compose` | Understand the question → retrieve records → write the answer |

### How the duty is calculated (lines 443–452)

```js
function omanDuty(cat, gen, on) {
  const base = num(gen);                                    // normal duty, e.g. "5%" -> 5
  if (on < EIF) return `${gen} (CEPA starts 1 Jun 2026)`;   // before CEPA: normal duty
  if (cat === "A") return "0%";                             // A: zero from day one
  if ((cat === "B" || cat === "C") && base !== null) {      // B: 5 yearly cuts, C: 10
    const n = cat === "B" ? 5 : 10;
    return fmt(Math.max(0, base * (n - 1 - yrs(on)) / n)) + " (est.)";
  }
  if (["X", "E", ""].includes(cat)) return `${gen || "n/a"} (no CEPA preference)`;
  return gen || "n/a";
}
```

Example: ghee is category C with a 5% normal duty. In June 2029, three full CEPA years have passed, so
5 × (10 − 1 − 3) / 10 = 3%. It is marked "est." because the schedule does not publish the yearly steps.

### How the AI assistant answers (lines 626–692)

1. **`intent(q)` understands the question** with pattern rules. It finds the direction ("into India",
   "from Oman" → India's side), a year ("in 2029"), an HS code (4–12 digits), rules-of-origin topics
   ("certificate", "de minimis") and the remaining product words.
2. **`ask(question)` routes it.** Words such as "set up", "ownership" or "visa", with no duty words, send it
   to `askServices`. Otherwise it retrieves matching tariff lines with `search` or `searchWithin`.
3. **`compose(it, res)` writes the English answer** from the top record. The page's `localAnswer` writes the same
   facts in the chosen language from the same records.

Every number in an answer comes from a retrieved official record. This "retrieve first, then answer" design is the
pattern large AI systems call retrieval-augmented generation.

## 4. Screen logic, languages and start-up (lines 694–1091)

- `$` finds an element; `esc` makes any text safe to display by turning `< > & "` into harmless codes (and, in
  Arabic, keeps percentages reading left to right). Every value shown on screen passes through `esc`.
- **Languages:** `t(key)` returns a screen word in the chosen language (English if missing); `ts(text)` translates a
  services or visa text; `tch(code)` gives the product group of an HS code; `tduty`, `tcat`, `tmod`, `tcc`, `tad`
  translate duty wording, category meanings, India's schedule codes, cross-checks and anti-dumping notes.
  `toQuery` finds words typed in Arabic or an Indian language and adds the English search word. `setLang` switches
  the language (right-to-left for Arabic), remembers the choice on the device and redraws.
- `showTab` and `setDir` switch tabs and the trade direction.
- `ask`, `showAnswer`, `localAnswer`, `goods`, `svcSearch` connect the buttons to `CEPA.ask`, `CEPA.search` and
  `CEPA.searchServices`.
- `lineHTML` draws one tariff line with a word-and-colour status, so colour is never the only signal.
- `openLine` opens the detail window: it calls `CEPA.search` once for each year 2026–2035 and draws the duty bars,
  then shows the other country's treatment of the same 6-digit product.
- `svcCard`, `renderSvc`, `renderRoo`, `renderTop` draw services cards and visas, rules of origin and the top-100 table.

Start-up (lines 1075–1089) runs once when the page opens:

```js
const b64 = document.getElementById('cepa-data').textContent.trim();         // 1. read the data block
const bytes = Uint8Array.from(atob(b64), c => c.charCodeAt(0));              // 2. base64 -> bytes
const txt = await new Response(new Blob([bytes]).stream()
              .pipeThrough(new DecompressionStream('gzip'))).text();          // 3. unzip (built into browsers)
const data = JSON.parse(txt); TR = data.L; CEPA.init(data);                  // 4. languages + search indexes
```

It then picks the language (from `?lang=` in the address or the saved choice) and opens the tab named in the address
(or Ask). On GitHub Pages it also asks for `api/stats`; that only succeeds when the optional Python server is running.

## 5. How index.html is produced

```
python build/make_static.py
```

The script reads `data/cepa.db`, `data/services.json` and the language files in `build/i18n/`, compresses them, and
puts the data and `build/engine.js` into `build/template.html` at the placeholders `%%DATA%%` and `%%ENGINE%%`. It
writes `index.html`, `docs/index.html`, `CEPA_Tariff_Assistant.html` and `index_readable.html`.

The data itself was made once from the official PDFs by the scripts in `pipeline/` (see `pipeline/README.md`).

## 6. Safety in the code

- No outside resources: the file contains no external URL, so it loads no CDN, font or library.
- No cookies, analytics or `eval`. `localStorage` holds only the chosen language.
- All displayed text is escaped with `esc`.
- No keys or passwords. The optional Claude key lives only on the server version, in an environment variable.
