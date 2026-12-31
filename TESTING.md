# How the tool was tested before release (27 December 2026)

Two independent teams checked the tool in three rounds. They did not write the code and did not change any file;
they reported problems with evidence, the problems were fixed, and the next round checked the fixes and looked for
anything that had got worse.

| Round | Testing team (data, screens, languages) | Deployment team (package, GitHub Pages, guides) |
|---|---|---|
| 1 | 21 problems (1 high: India's dates line showed "See PDF") | 16 problems (live site still the 24 Dec version; DEPLOY.md did not match the real repository) |
| 2 | 16 fixed, 5 partly; 10 new (1 high regression, fixed the same day) | 11 fixed, 3 partly; 8 new, all low or medium |
| 3 | 8 of 10 fixed, the rest acceptable or low; nothing got worse | All fixed; release approved for upload |

## What was checked
- **Data against the official PDFs:** every corrected India line (69) and random samples of 25 India and 40 Oman
  lines per round, read again from Annex 2A and the Oman Customs Tariff. All 26,866 lines compared with the database.
- **Headline figures:** 98.08% of Oman's lines get zero duty for India (immediately or phased; 97.97% immediately)
  and 77.79% of India's 12,556 lines are liberalised: both reproduced from the data in every round.
- **Screens:** 7 languages × 6 tabs × 2 trade directions × computer and phone sizes (464 checks per round), plus
  574 detail windows in round 3: no errors, no text running off the screen, Arabic right-to-left.
- **Ask:** about 125 questions (duty, years, direction words, services, visas, rules of origin, nonsense, very long
  text, script injection): no crashes; answers checked by hand.
- **Two engines agree:** the website engine (JavaScript) and the server engine (Python) give the same rate on all
  107,464 checks (every line on four dates).
- **Translations:** every new text back-translated into English in all six languages.
- **Package:** the zip matches the saved code exactly, the three copies of the page are identical, no passwords or
  keys, rebuilding gives a byte-identical page, the automatic tests pass in a clean setup, the page loads with no
  outside requests and works offline, and the GitHub upload steps were rehearsed on a copy of the real repository.

## Known small limits left
- "mobile phones" and "cars" in the goods list rank parts and special vehicles first; type "smartphone" or the HS code.
- The Hindi title keeps "India–Oman" in English letters (it is the product name).
- On a phone, the goods list covers the Search button while it is open: pick an item or press Go/Enter.
- Translations were reviewed with AI in three levels; a native-speaker sign-off is still recommended.

Detailed corrections, with PDF page numbers: `pipeline/corrections_dec27.json` and `DATA_QUALITY.md`.
